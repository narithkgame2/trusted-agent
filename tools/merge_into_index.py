import json, re

with open("index.html", "r", encoding="utf-8") as f:
    html = f.read()

# Load existing KM
km_start = html.find("const KM=")
if km_start == -1:
    km_start = html.find("const KM =")
km_end = html.find("function kmText", km_start)

# Load existing and all 4 group translations
with open("/tmp/km.json", "r", encoding="utf-8") as f:
    merged = json.load(f)

for g in [1, 2, 3, 4]:
    with open(f"tools/translations/group{g}_translated.json", "r", encoding="utf-8") as f:
        t = json.load(f)
        merged.update(t)

print(f"Total merged KM dictionary entries: {len(merged)}")

# Serialize merged KM as JSON
km_json = json.dumps(merged, ensure_ascii=False)
new_km_block = f"const KM={km_json};\n"

# Replace in index.html
new_html = html[:km_start] + new_km_block + html[km_end:]

# Update kmText in index.html to be quote- and whitespace-resilient
km_text_target = """function kmText(t){ const k=t.trim(); if(!k) return null; if(KM[k]) return t.replace(k,KM[k]);
  if(k.includes(' · ')){ const parts=k.split(' · '); const out=parts.map(p=>KM[p]||p.replace(/^Step (\d+)$/,'ជំហាន $1').replace(/^Level (\d+)$/,'កម្រិត $1').replace(/^Floor (\d+)$/,'ជាន់ $1').replace(/^next: (.+)$/,(m,x)=>'បន្ទាប់៖ '+(KM[x]||x))); if(out.some((p,i)=>p!==parts[i])) return t.replace(k,out.join(' · ')); }
  const m=k.match(/^(Next|Continue) · (.+)$/); return null; }"""

km_text_replacement = """function kmText(t){ const k=t.trim(); if(!k) return null;
  if(KM[k]) return t.replace(k,KM[k]);
  const qk=k.replace(/[“”]/g,'"').replace(/[‘’]/g,"'");
  if(KM[qk]) return t.replace(k,KM[qk]);
  const sk=k.replace(/\\s+/g,' ');
  if(KM[sk]) return t.replace(k,KM[sk]);
  if(KM[qk.replace(/\\s+/g,' ')]) return t.replace(k,KM[qk.replace(/\\s+/g,' ')]);
  if(k.includes(' · ')){ const parts=k.split(' · '); const out=parts.map(p=>{ const pt=p.trim(); return KM[pt]||KM[p]||p.replace(/^Step (\\d+)$/,'ជំហាន $1').replace(/^Level (\\d+)$/,'កម្រិត $1').replace(/^Floor (\\d+)$/,'ជាន់ $1').replace(/^next: (.+)$/,(m,x)=>'បន្ទាប់៖ '+(KM[x]||x)); }); if(out.some((p,i)=>p!==parts[i])) return t.replace(k,out.join(' · ')); }
  const m=k.match(/^(Next|Continue) · (.+)$/); return null; }"""

if km_text_target in new_html:
    new_html = new_html.replace(km_text_target, km_text_replacement)
    print("Enhanced kmText with quote and whitespace resilience.")
else:
    print("Warning: kmText target string not matched exactly, checking alternative")

# Update coachText in index.html to handle c-dc and c-at keys
coach_text_target = """function coachText(k){ let m;
  if((m=k.match(/^c-fx-(\\w+)$/))) return COACH_FX[m[1]]||'';"""

coach_text_replacement = """function coachText(k){ let m;
  if((m=k.match(/^c-fx-(\\w+)$/))) return COACH_FX[m[1]]||'';
  if((m=k.match(/^c-dc(\\d+)-s(\\d+)$/))){ const l=LESSONS[+m[1]], st=l&&l.decision&&l.decision.steps[+m[2]]; return st?st.prompt:''; }
  if((m=k.match(/^c-dc(\\d+)-pr$/))){ const l=LESSONS[+m[1]]; return l&&l.decision?l.decision.principle:''; }
  if((m=k.match(/^c-at(\\d+)-intro$/))){ const l=LESSONS[+m[1]]; return l?(l.title + '. ' + (l.objectives||[]).join('. ')):''; }"""

if coach_text_target in new_html:
    new_html = new_html.replace(coach_text_target, coach_text_replacement)
    print("Enhanced coachText with c-dc and c-at fallback handling.")

with open("index.html", "w", encoding="utf-8") as f:
    f.write(new_html)

print("Successfully updated index.html with complete KM translations.")
