#!/usr/bin/env python3
"""Khmer neural voice clips for Trusted Agent.

Uses Edge-TTS with Microsoft's neural Khmer voice (km-KH-PisethNeural and km-KH-SreymomNeural).
Reads TRAINING, COACH_FX, and KM translations from index.html.

STRICT RULE:
Never send English text to the Khmer voice.
Make a Khmer clip ONLY when every source string it uses has a KM entry.
If any part is missing, skip that clip and mark it as "needs translation".

Usage:
    tools/.venv/bin/python3 tools/make_km_voice.py             # audit and generate ready clips
    tools/.venv/bin/python3 tools/make_km_voice.py --lesson 0 # generate clips for lesson 0 only
"""
import argparse, asyncio, hashlib, json, os, re, subprocess, sys, tempfile, types

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
OUT = os.path.join(ROOT, "audio", "km")

import edge_tts

COACH_KM = "km-KH-PisethNeural"
CLIENT_KM = "km-KH-SreymomNeural"

PROPER_NAMES = {
    "realestate", "realestate.com.kh", "reakh", "bkk", "bkk1", "bkk2", "bkk3",
    "cgt", "spa", "phnom", "penh", "cambodia", "usd", "km", "kh", "com", "k",
    "sqm", "br", "1br", "2br", "3br", "yr", "sale", "purchase", "agreement"
}

# Common FX translations
FX_KM = {
    "r1": "វគ្គទីមួយ។ ស្តាប់ ហើយនិយាយតាមម្តងមួយឃ្លា។ គូសបញ្ជាក់ពាក្យសំខាន់ និងផ្អាកឲ្យបានត្រឹមត្រូវ។",
    "r2": "វគ្គទីពីរ។ លើកនេះ និយាយដោយចងចាំ។ ឃ្លារបស់អ្នកនឹងត្រូវលាក់ រហូតដល់អ្នកនិយាយចប់។",
    "turn": "វេនរបស់អ្នក។",
    "good": "និយាយបានល្អណាស់។ បន្តទៅមុខទៀតនៅពេលអ្នករួចរាល់។",
    "pace": "លឿនបន្តិចហើយ។ បន្ថយល្បឿន ហើយទុកចន្លោះផ្អាកឲ្យបានច្បាស់។",
    "pause": "ផ្អាកមួយចង្វាក់ពេញ។ ភាពស្ងៀមស្ងាត់បង្ហាញពីទំនុកចិត្ត។",
    "end": "ពាក្យចុងក្រោយរបស់អ្នកស្រាលពេក។ និយាយឲ្យរឹងមាំរហូតដល់ចប់។",
    "nospeech": "ខ្ញុំមិនឮអ្វីសោះ។ សូមពិនិត្យមីក្រូហ្វូន ហើយព្យាយាមម្តងទៀត។",
    "done1": "បានបញ្ចប់វគ្គទីមួយ។ បន្ទាប់មក និយាយដោយចងចាំ។",
    "done2": "បានបញ្ចប់ការសន្ទនា។ ឥឡូវនេះ សូមសរសេរឃ្លាសំខាន់ៗឡើងវិញតាមពាក្យផ្ទាល់ខ្លួនរបស់អ្នក។",
    "quiz": "តើមួយណាជាវិធីអាជីព?",
    "best": "នោះហើយជាវិធីអាជីព។",
    "risky": "ប្រថុយប្រថាន។",
    "notway": "មិនមែនជាវិធីអាជីពទេ។",
    "right": "ត្រឹមត្រូវ។",
    "wrong": "មិនទាន់ត្រឹមត្រូវទេ។",
    "say": "ស្តាប់ ហើយនិយាយតាម។",
    "ldone": "បានបញ្ចប់មេរៀន។ ធ្វើបានល្អណាស់។",
    "breathe": "ដកដង្ហើមតាមរង្វង់។ ដកចូល ៤ វិនាទី។ ដកចេញ ៦ វិនាទី។",
    "br-in": "ដកដង្ហើមចូល។",
    "br-out": "ហើយដកដង្ហើមចេញយឺតៗ។",
    "br-done": "ល្អណាស់។ ឥឡូវនេះអ្នករួចរាល់ហើយ។"
}

def clean_km(t):
    t = re.sub(r"<[^>]+>", " ", t)
    t = re.sub(r"[\*↘]", "", t)
    t = re.sub(r"‧‧‧‧‧", " ", t)
    t = re.sub(r"‧‧‧", " ", t)
    t = re.sub(r"\s+", " ", t).strip()
    return t

def dot(t):
    t = (t or "").strip()
    if not t: return t
    if re.search(r'[.?!\u17d4\u17d5\"”»]$', t):
        return t
    return t + "។"

def block(src, name):
    i = src.index(name) + len(name)
    return json.JSONDecoder().raw_decode(src, i)[0]

def cap_parts_km(cap, svg):
    out, who, last = [], ("client" if svg.startswith("sig-") else "you"), 0
    def coach(x):
        x = re.sub(r"^[«»“\"\s:,;.\u2013-]+|[«»“\"\s:,;\u2013-]+$", "", x)
        if x: out.append(("coach", x))
    for m in re.finditer(r"[«“\"]([^»”\"]+)[»”\"]", cap):
        coach(cap[last:m.start()]); out.append((who, m.group(1))); last = m.end()
    coach(cap[last:]); return out

def check_strings(KM, *strs):
    return [s for s in strs if not s or s not in KM]

def is_mostly_english(text):
    clean = re.sub(r"[\u1780-\u17ff0-9\s.,;:!?\'\"«»“”/$\-%+=−~&]+", " ", text)
    raw_words = [w.strip("()[]{}.,;:!?\"'«»“”") for w in clean.split()]
    words = [w for w in raw_words if w and w.lower() not in PROPER_NAMES]
    return len(words) >= 4

def collect_strict_km_jobs(lesson_filter=None):
    src = open(os.path.join(ROOT, "index.html"), encoding="utf-8").read()
    T = block(src, "const TRAINING = ")
    FX = block(src, "const COACH_FX = ")
    KM = block(src, "const KM=")

    out, skipped = [], []
    add = lambda lid, v, text: out.append((lid, v, clean_km(text)))
    skip = lambda lid, missing: skipped.append((lid, missing))

    if lesson_filter is None:
        for k in FX.keys():
            if k in FX_KM:
                add(f"c-fx-{k}", COACH_KM, FX_KM[k])
        add("test-km", COACH_KM, "រីករាយដែលបានជួបលោកអ្នក។ ខ្ញុំជាទីប្រឹក្សាអចលនទ្រព្យអាជីព។")

    for i, l in enumerate(T["lessons"]):
        if l.get("stub"): continue
        if lesson_filter is not None and i != lesson_filter: continue

        if l.get("decision"):
            d = l["decision"]
            m = check_strings(KM, l["title"], d["situation"])
            if m: skip(f"c-at{i}-intro", m)
            else: add(f"c-at{i}-intro", COACH_KM, f"{dot(KM[l['title']])} {KM[d['situation']]}")

            for k, x in enumerate(d["steps"]):
                m_st = check_strings(KM, x["prompt"], *[o["t"] for o in x["options"]])
                if m_st: skip(f"c-dc{i}-s{k}", m_st)
                else:
                    opts_km = " ឬ៖ ".join(dot(KM[o["t"]]) for o in x["options"])
                    add(f"c-dc{i}-s{k}", COACH_KM, dot(KM[x["prompt"]]) + " " + opts_km)

                for n, o in enumerate(x["options"]):
                    m_res = check_strings(KM, o["result"])
                    if m_res: skip(f"c-dc{i}-s{k}-o{n}", m_res)
                    else: add(f"c-dc{i}-s{k}-o{n}", COACH_KM, KM[o["result"]])

            m_pr = check_strings(KM, d["principle"])
            if m_pr: skip(f"c-dc{i}-pr", m_pr)
            else: add(f"c-dc{i}-pr", COACH_KM, "វិធីអាជីព៖ " + KM[d["principle"]])
            continue

        if l.get("assessment"):
            m = check_strings(KM, l["title"])
            if m: skip(f"c-at{i}-intro", m)
            else: add(f"c-at{i}-intro", COACH_KM, f"{dot(KM[l['title']])} សំណួរចំនួន ១៥ ពីគ្រប់កម្រិត។ ឆ្លើយត្រូវ ១២ ដើម្បីជាប់ និងទទួលបានវិញ្ញាបនបត្ររបស់អ្នក។")
            continue

        m_intro = check_strings(KM, l["title"], *l.get("objectives", []))
        if m_intro: skip(f"c-at{i}-intro", m_intro)
        else:
            objs = " ".join(dot(KM[o]) for o in l.get("objectives", []))
            add(f"c-at{i}-intro", COACH_KM, f"{dot(KM[l['title']])} ក្នុងមេរៀននេះ៖ {objs}")

        for k, p in enumerate(l.get("pics", [])):
            m_p = check_strings(KM, p["prompt"])
            if m_p: skip(f"c-at{i}-pq{k}", m_p)
            else: add(f"c-at{i}-pq{k}", COACH_KM, KM[p["prompt"]])

            m_w = check_strings(KM, p["why"])
            if m_w: skip(f"c-at{i}-pq{k}-why", m_w)
            else: add(f"c-at{i}-pq{k}-why", COACH_KM, KM[p["why"]])

            for n, o in enumerate(p.get("options", [])):
                m_c = check_strings(KM, o["cap"])
                if m_c:
                    skip(f"c-at{i}-pq{k}-o{n}-p0", m_c)
                else:
                    for m, (who, text) in enumerate(cap_parts_km(KM[o["cap"]], o.get("svg", ""))):
                        add(f"c-at{i}-pq{k}-o{n}-p{m}", COACH_KM if who == "coach" else CLIENT_KM, dot(text) if who == "coach" else text)

        pk = 0
        for k, x in enumerate(l.get("sections", [])):
            m_s = check_strings(KM, x["heading"], x["body"])
            if m_s: skip(f"c-at{i}-s{k}", m_s)
            else: add(f"c-at{i}-s{k}", COACH_KM, dot(KM[x["heading"]]) + " " + KM[x["body"]])

            if x.get("before") and x.get("now"):
                ask_id = f"c-lesson{i}-ask" if pk == 0 else f"c-lesson{i}-p{pk}-ask"
                m_h = check_strings(KM, x["heading"])
                if m_h: skip(ask_id, m_h)
                else: add(ask_id, COACH_KM, dot(KM[x["heading"]]) + " តើមួយណាជាវិធីអាជីព?")

                m_a = check_strings(KM, x["before"]["text"])
                if m_a: skip(f"qz{i}-a", m_a)
                else: add(f"qz{i}-a", COACH_KM, KM[x["before"]["text"]])

                m_b = check_strings(KM, x["now"]["text"])
                if m_b: skip(f"qz{i}-b", m_b)
                else: add(f"qz{i}-b", COACH_KM, KM[x["now"]["text"]])

                note_raw = x.get("pairWhy") or (x["rules"][0]["detail"] if x.get("rules") else x["body"])
                m_n = check_strings(KM, note_raw)
                if m_n: skip(f"c-lesson{i}-p{pk}-note", m_n)
                else: add(f"c-lesson{i}-p{pk}-note", COACH_KM, KM[note_raw])
                pk += 1

            for j, f in enumerate(x.get("flow", [])):
                m_f = check_strings(KM, f["title"], f["sub"])
                if m_f: skip(f"c-at{i}-s{k}-f{j}", m_f)
                else: add(f"c-at{i}-s{k}-f{j}", COACH_KM, f"ជំហានទី {j+1}៖ {dot(KM[f['title']])} {dot(KM[f['sub']])}")

                m_ft = check_strings(KM, f["title"])
                if m_ft: skip(f"c-at{i}-s{k}-f{j}t", m_ft)
                else: add(f"c-at{i}-s{k}-f{j}t", COACH_KM, f"ជំហានទី {j+1}៖ {dot(KM[f['title']])}")

            # extra units
            x_idx = 0
            if x.get("analogy"):
                m_an = check_strings(KM, x["analogy"])
                if m_an: skip(f"c-at{i}-s{k}-x{x_idx}", m_an)
                else: add(f"c-at{i}-s{k}-x{x_idx}", COACH_KM, "សូមគិតបែបនេះ៖ " + dot(KM[x["analogy"]]))
                x_idx += 1

            if x.get("box"):
                b = x["box"]
                bt = b.get("title")
                for n_l, line in enumerate(b.get("lines", [])):
                    req = ([bt] if bt else []) + [line]
                    m_b = check_strings(KM, *req)
                    if m_b: skip(f"c-at{i}-s{k}-x{x_idx}", m_b)
                    else:
                        hd_str = (dot(KM[bt].rstrip("៖:")) + " ") if (n_l == 0 and bt) else ""
                        add(f"c-at{i}-s{k}-x{x_idx}", COACH_KM, hd_str + dot(KM[line]))
                    x_idx += 1

            for t_g, d_g in x.get("grid", []):
                m_g = check_strings(KM, t_g, d_g)
                if m_g: skip(f"c-at{i}-s{k}-x{x_idx}", m_g)
                else: add(f"c-at{i}-s{k}-x{x_idx}", COACH_KM, f"{dot(KM[t_g])} {dot(KM[d_g])}")
                x_idx += 1

            if x.get("bars"):
                b = x["bars"]
                bt = b.get("title")
                for n_b, bar in enumerate(b.get("bars", [])):
                    req = ([bt] if bt else []) + [bar["label"], bar["valueLabel"]]
                    m_bar = check_strings(KM, *req)
                    if m_bar: skip(f"c-at{i}-s{k}-x{x_idx}", m_bar)
                    else:
                        hd_str = (dot(KM[bt]) + " ") if (n_b == 0 and bt) else ""
                        add(f"c-at{i}-s{k}-x{x_idx}", COACH_KM, hd_str + f"{KM[bar['label']]}៖ {KM[bar['valueLabel']]}។")
                    x_idx += 1

            if x.get("data"):
                dt = x.get("dataTitle")
                for n_d, d_val in enumerate(x["data"]):
                    req = ([dt] if dt else []) + [d_val]
                    m_d = check_strings(KM, *req)
                    if m_d: skip(f"c-at{i}-s{k}-x{x_idx}", m_d)
                    else:
                        hd_str = (dot(KM[dt]) + " ") if (n_d == 0 and dt) else ""
                        add(f"c-at{i}-s{k}-x{x_idx}", COACH_KM, hd_str + dot(KM[d_val]))
                    x_idx += 1

            if x.get("table"):
                tb = x["table"]
                hd = tb["headers"]
                for r in tb["rows"]:
                    req = list(hd) + list(r)
                    m_tb = check_strings(KM, *req)
                    if m_tb: skip(f"c-at{i}-s{k}-x{x_idx}", m_tb)
                    else:
                        row_km = [KM[c] for c in r]
                        hd_km = [KM[h] for h in hd]
                        cells = " ".join(f"{h.rstrip('.…៖:')}៖ {dot(c)}" for h, c in zip(hd_km[1:], row_km[1:]))
                        add(f"c-at{i}-s{k}-x{x_idx}", COACH_KM, dot(row_km[0]) + " " + cells)
                    x_idx += 1

            if x.get("calc"):
                ca = x["calc"]
                ct = ca.get("title")
                for n_c, r in enumerate(ca["rows"]):
                    req = ([ct] if ct else []) + [r["label"], r["value"]]
                    m_ca = check_strings(KM, *req)
                    if m_ca: skip(f"c-at{i}-s{k}-x{x_idx}", m_ca)
                    else:
                        hd_str = (dot(KM[ct]) + " ") if (n_c == 0 and ct) else ""
                        add(f"c-at{i}-s{k}-x{x_idx}", COACH_KM, hd_str + f"{KM[r['label']]}៖ {dot(KM[r['value']])}")
                    x_idx += 1

            if x.get("warning"):
                m_w = check_strings(KM, x["warning"])
                if m_w: skip(f"c-at{i}-s{k}-x{x_idx}", m_w)
                else: add(f"c-at{i}-s{k}-x{x_idx}", COACH_KM, "សំខាន់។ " + dot(KM[x["warning"]]))
                x_idx += 1

            for j, r in enumerate(x.get("rules", [])):
                req = [r["title"], r["detail"]] + ([r["action"]] if r.get("action") else [])
                m_r = check_strings(KM, *req)
                if m_r: skip(f"c-at{i}-s{k}-r{j}", m_r)
                else:
                    rt = KM[r["title"]]; rd = KM[r["detail"]]
                    ra = f" ធ្វើដូច្នេះ៖ {KM[r['action']]}" if r.get("action") else ""
                    add(f"c-at{i}-s{k}-r{j}", COACH_KM, f"{dot(rt)} {rd}{ra}")

        rp = l.get("roleplay")
        if rp:
            m_rp = check_strings(KM, rp["scenario"])
            if m_rp: skip(f"c-at{i}-rp", m_rp)
            else: add(f"c-at{i}-rp", COACH_KM, f"អនុវត្តការសន្ទនា៖ {dot(KM[rp['scenario']])} ស្តាប់ឃ្លាគំរូ រួចនិយាយតាមដោយខ្លួនឯង។")

            m_db = check_strings(KM, rp["note"], rp["debrief"])
            if m_db: skip(f"c-at{i}-db", m_db)
            else: add(f"c-at{i}-db", COACH_KM, dot(KM[rp["note"]]) + " " + KM[rp["debrief"]])

        for k, q in enumerate(l.get("quiz", [])):
            if q.get("type"):
                m_qp = check_strings(KM, q["prompt"])
                if m_qp: skip(f"c-lesson{i}-q{k}", m_qp)
                else: add(f"c-lesson{i}-q{k}", COACH_KM, KM[q["prompt"]])

                m_qw = check_strings(KM, q["why"])
                if m_qw: skip(f"c-lesson{i}-q{k}-why", m_qw)
                else: add(f"c-lesson{i}-q{k}-why", COACH_KM, KM[q["why"]])

                m_qt = check_strings(KM, q["text"])
                if m_qt: skip(f"qz{i}-{k}-t", m_qt)
                else: add(f"qz{i}-{k}-t", COACH_KM, KM[q["text"]])
            else:
                m_qp = check_strings(KM, q["q"])
                if m_qp: skip(f"c-lesson{i}-q{k}", m_qp)
                else: add(f"c-lesson{i}-q{k}", COACH_KM, KM[q["q"]])

                m_qw = check_strings(KM, q["explain"])
                if m_qw: skip(f"c-lesson{i}-q{k}-why", m_qw)
                else: add(f"c-lesson{i}-q{k}-why", COACH_KM, KM[q["explain"]])

                for n, o in enumerate(q.get("opts", [])):
                    m_qo = check_strings(KM, o)
                    if m_qo: skip(f"qz{i}-{k}-o{n}", m_qo)
                    else: add(f"qz{i}-{k}-o{n}", COACH_KM, KM[o])

        if l.get("reflection"):
            m_rf = check_strings(KM, l["reflection"])
            if m_rf: skip(f"c-at{i}-rf", m_rf)
            else: add(f"c-at{i}-rf", COACH_KM, KM[l["reflection"]])

    # Filter out any that are mostly English
    clean_out = []
    for lid, v, text in out:
        if is_mostly_english(text):
            skipped.append((lid, ["Text is mostly English"]))
        else:
            clean_out.append((lid, v, text))

    return clean_out, skipped

def lesson_screen_strings(l):
    s = set()
    if "title" in l: s.add(l["title"])
    for o in l.get("objectives", []): s.add(o)
    for p in l.get("pics", []):
        if "prompt" in p: s.add(p["prompt"])
        if "why" in p: s.add(p["why"])
        for o in p.get("options", []):
            if "cap" in o: s.add(o["cap"])
    for sec in l.get("sections", []):
        if "heading" in sec: s.add(sec["heading"])
        if "body" in sec: s.add(sec["body"])
        if sec.get("before"): s.add(sec["before"]["text"])
        if sec.get("now"): s.add(sec["now"]["text"])
        if sec.get("pairWhy"): s.add(sec["pairWhy"])
        for f in sec.get("flow", []):
            if "title" in f: s.add(f["title"])
            if "sub" in f: s.add(f["sub"])
        if sec.get("analogy"): s.add(sec["analogy"])
        if sec.get("box"):
            if sec["box"].get("title"): s.add(sec["box"]["title"])
            for line in sec["box"].get("lines", []): s.add(line)
        for t, d in sec.get("grid", []): s.add(t); s.add(d)
        if sec.get("bars"):
            if sec["bars"].get("title"): s.add(sec["bars"]["title"])
            for b in sec["bars"].get("bars", []): s.add(b["label"]); s.add(b["valueLabel"])
        if sec.get("dataTitle"): s.add(sec["dataTitle"])
        for d in sec.get("data", []): s.add(d)
        if sec.get("table"):
            for h in sec["table"]["headers"]: s.add(h)
            for r in sec["table"]["rows"]:
                for c in r: s.add(c)
        if sec.get("calc"):
            if sec["calc"].get("title"): s.add(sec["calc"]["title"])
            for r in sec["calc"]["rows"]: s.add(r["label"]); s.add(r["value"])
        if sec.get("warning"): s.add(sec["warning"])
        for r in sec.get("rules", []):
            if "title" in r: s.add(r["title"])
            if "detail" in r: s.add(r["detail"])
            if "action" in r: s.add(r["action"])
    if l.get("roleplay"):
        rp = l["roleplay"]
        if "scenario" in rp: s.add(rp["scenario"])
        if "context" in rp: s.add(rp["context"])
        if "note" in rp: s.add(rp["note"])
        if "debrief" in rp: s.add(rp["debrief"])
    for q in l.get("quiz", []):
        if "prompt" in q: s.add(q["prompt"])
        if "q" in q: s.add(q["q"])
        if "why" in q: s.add(q["why"])
        if "explain" in q: s.add(q["explain"])
        if "text" in q: s.add(q["text"])
        for o in q.get("opts", []): s.add(o)
    if l.get("reflection"): s.add(l["reflection"])
    if l.get("decision"):
        d = l["decision"]
        if "situation" in d: s.add(d["situation"])
        if "principle" in d: s.add(d["principle"])
        for st in d.get("steps", []):
            if "prompt" in st: s.add(st["prompt"])
            for o in st.get("options", []):
                if "t" in o: s.add(o["t"])
                if "result" in o: s.add(o["result"])
    return {x for x in s if x and x.strip()}

def lesson_expected_ids():
    import importlib.util
    if "make_voice" not in sys.modules:
        sys.modules["make_voice"] = types.ModuleType("make_voice")
    spec = importlib.util.spec_from_file_location("tools_make_voice", os.path.join(HERE, "make_voice.py"))
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)

    expected = {}
    for lid, v, sp, t in mod.jobs():
        if lid.startswith("at") and re.match(r"^at\d+-t", lid):
            continue
        m = re.match(r"^(?:c-at|c-dc|c-lesson|qz)(\d+)", lid)
        if m:
            expected.setdefault(int(m.group(1)), []).append(lid)
    return expected

def compute_km_ready(manifest):
    src = open(os.path.join(ROOT, "index.html"), encoding="utf-8").read()
    T = block(src, "const TRAINING = ")
    KM = block(src, "const KM=")

    expected_ids = lesson_expected_ids()
    km_ready = []

    for i, l in enumerate(T["lessons"]):
        if l.get("stub"): continue
        if l.get("assessment"):
            # Checked in second pass below
            continue

        # 1. Check screen strings
        strings = lesson_screen_strings(l)
        missing_strings = [s for s in strings if s not in KM]
        if missing_strings:
            continue

        # 2. Check coach and quiz clips
        clips = expected_ids.get(i, [])
        if not clips:
            continue

        missing_clips = []
        for lid in clips:
            if lid not in manifest:
                missing_clips.append(lid)
            else:
                p = os.path.join(OUT, f"{lid}.m4a")
                if not (os.path.exists(p) and os.path.getsize(p) > 0):
                    missing_clips.append(lid)

        if not missing_clips:
            km_ready.append(i)

    # Second pass: Assessment lesson(s)
    # The assessment is ready only when every lesson it can draw from is ready.
    for i, l in enumerate(T["lessons"]):
        if l.get("stub") or not l.get("assessment"):
            continue
        can_draw = [j for j, ql in enumerate(T["lessons"]) if j != i and not ql.get("stub") and (ql.get("quiz") or [])]
        if all(j in km_ready for j in can_draw):
            strings = lesson_screen_strings(l)
            missing_strings = [s for s in strings if s not in KM]
            clips = expected_ids.get(i, [])
            missing_clips = [lid for lid in clips if lid not in manifest or not (os.path.exists(os.path.join(OUT, f"{lid}.m4a")) and os.path.getsize(os.path.join(OUT, f"{lid}.m4a")) > 0)]
            if not missing_strings and not missing_clips:
                km_ready.append(i)

    return sorted(km_ready)

def save_manifest(mf_path, manifest, km_ready):
    tmp = mf_path + ".tmp"
    with open(tmp, "w", encoding="utf-8") as fh:
        fh.write("// Generated by tools/make_km_voice.py. Do not edit by hand.\n")
        fh.write("window.KM_READY = " + json.dumps(km_ready) + ";\n")
        fh.write("window.AUDIO_KM = " + json.dumps(manifest, indent=2, ensure_ascii=False) + ";\n")
    os.replace(tmp, mf_path)

async def render_clip(voice, text, out_path):
    with tempfile.TemporaryDirectory() as tmp:
        mp3 = os.path.join(tmp, "clip.mp3")
        comm = edge_tts.Communicate(text, voice)
        await asyncio.wait_for(comm.save(mp3), timeout=25.0)
        subprocess.run(["afconvert", "-f", "m4af", "-d", "aac", "-b", "64000", mp3, out_path], check=True)

async def main():
    parser = argparse.ArgumentParser(description="Khmer neural voice clip builder")
    parser.add_argument("--lesson", type=int, default=None, help="Generate clips for a specific lesson index only")
    args = parser.parse_args()

    os.makedirs(OUT, exist_ok=True)
    mf = os.path.join(OUT, "manifest.js")
    manifest = {}
    if os.path.exists(mf):
        m = re.search(r"AUDIO_KM\s*=\s*(\{.*\})\s*;?\s*$", open(mf, encoding="utf-8").read(), re.S)
        if m: manifest = json.loads(m.group(1))

    # Clean up at0-t0
    if "at0-t0" in manifest:
        del manifest["at0-t0"]
    at0_t0_file = os.path.join(OUT, "at0-t0.m4a")
    if os.path.exists(at0_t0_file):
        try: os.remove(at0_t0_file)
        except Exception: pass

    # Prune entries whose file is missing or empty
    for k in list(manifest.keys()):
        p = os.path.join(OUT, f"{k}.m4a")
        if not (os.path.exists(p) and os.path.getsize(p) > 0):
            del manifest[k]

    km_ready = compute_km_ready(manifest)
    save_manifest(mf, manifest, km_ready)

    jobs, skipped = collect_strict_km_jobs(lesson_filter=args.lesson)
    print(f"Strict job collection: {len(jobs)} ready to synthesize, {len(skipped)} skipped (needs translation).")

    made, kept, failed = 0, 0, 0
    for lid, voice, text in jobs:
        clean_t = clean_km(text)
        h = hashlib.sha1(f"edge-tts|{voice}|{clean_t}".encode()).hexdigest()[:12]
        fn = f"{lid}.m4a"
        path = os.path.join(OUT, fn)

        if manifest.get(lid, {}).get("h") == h and os.path.exists(path) and os.path.getsize(path) > 0:
            kept += 1
            continue

        print(f"Generating [{lid}]: {clean_t[:50]}...")
        success = False
        for attempt in range(3):
            try:
                await render_clip(voice, clean_t, path)
                manifest[lid] = {"url": f"audio/km/{fn}", "voice": voice, "h": h}
                km_ready = compute_km_ready(manifest)
                save_manifest(mf, manifest, km_ready)
                made += 1
                success = True
                break
            except Exception as e:
                print(f"  Attempt {attempt+1} failed for {lid}: {e}")
                await asyncio.sleep(1.5)
        if not success:
            print(f"  FAILED to generate {lid}")
            failed += 1

    km_ready = compute_km_ready(manifest)
    save_manifest(mf, manifest, km_ready)

    print(f"\nDone: {made} generated, {kept} cached, {failed} failed.")
    print(f"Total manifest entries: {len(manifest)}.")
    print(f"Computed KM_READY: {km_ready}")

    # Coverage Audit Report
    src = open(os.path.join(ROOT, "index.html"), encoding="utf-8").read()
    T = block(src, "const TRAINING = ")
    KM = block(src, "const KM=")
    expected_ids = lesson_expected_ids()

    print("\n=== KHMER READINESS AUDIT REPORT ===")
    print(f"KM_READY Lessons: {km_ready}\n")
    for i, l in enumerate(T["lessons"]):
        if l.get("stub"): continue
        strings = lesson_screen_strings(l)
        missing_s = [s for s in strings if s not in KM]
        clips = expected_ids.get(i, [])
        missing_c = [c for c in clips if c not in manifest or not (os.path.exists(os.path.join(OUT, f"{c}.m4a")) and os.path.getsize(os.path.join(OUT, f"{c}.m4a")) > 0)]
        status = "READY" if i in km_ready else "NOT READY"
        print(f"Lesson {i:2d} ({l['title'][:25]:<25}) [{status}]: missing {len(missing_c):2d}/{len(clips):2d} clips, missing {len(missing_s):2d}/{len(strings):2d} strings")

if __name__ == "__main__":
    asyncio.run(main())
