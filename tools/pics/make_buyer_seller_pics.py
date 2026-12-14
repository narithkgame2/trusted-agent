"""Pictures for "Between buyer and seller" (img/learn-40-*.jpg) and the tough call "The owner would accept less"
(img/scene-d-private.jpg). HTML scenes over the Gemini cast in art/ (git-ignored), rendered in headless Chrome at
1000x650, saved as JPEG. Words are never baked into a Gemini image: bubbles and labels are drawn here.
Run from the repo root: python3 tools/pics/make_buyer_seller_pics.py
"""
import subprocess, os, tempfile

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", ".."))
ART = "file://" + os.path.join(ROOT, "art").replace(" ", "%20") + "/"
OUT = os.path.join(ROOT, "img") + "/"
CHROME = "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome"

CSS = '''*{box-sizing:border-box}body{margin:0;width:1000px;height:650px;overflow:hidden;background:#F3F0EA;font-family:Inter,system-ui,-apple-system,sans-serif;color:#1B2430}
.full{position:absolute;inset:0;width:1000px;height:650px;object-fit:cover}
.bub{position:absolute;background:#fff;border:3px solid #9B4F28;border-radius:22px;padding:14px 26px;font-weight:700;font-size:34px;line-height:1.2;box-shadow:0 8px 20px -10px rgba(0,0,0,.35);white-space:nowrap}
.bub.ag{border-color:#2A4A7F}.bub::after{content:"";position:absolute;bottom:-17px;width:24px;height:24px;background:#fff;border-right:3px solid;border-bottom:3px solid;border-color:inherit;transform:rotate(45deg)}
.bub.l::after{left:40px}.bub.r::after{right:40px}
.panel{position:absolute;inset:40px;display:flex;flex-direction:column;justify-content:center;background:#fff;border-radius:32px;box-shadow:0 16px 40px -24px rgba(0,0,0,.4);padding:44px 56px}
h2{margin:0 0 30px;text-align:center;font-size:40px;font-weight:800}
.pt{width:190px;height:190px;border-radius:50%;background:url(ART/g02.jpeg) no-repeat;background-size:300% 300%;box-shadow:0 0 0 8px #fff,0 14px 30px -14px rgba(0,0,0,.5)}
.name{font-size:32px;font-weight:800;margin-top:22px;text-align:center}.role{font-size:24px;font-weight:600;color:#5F6670;text-align:center;margin-top:4px}
.cards{position:absolute;inset:50px;display:grid;grid-template-columns:1fr 1fr;gap:26px}
.card{background:#fff;border-radius:28px;box-shadow:0 16px 40px -24px rgba(0,0,0,.4);overflow:hidden;display:flex;flex-direction:column;align-items:center;padding:20px 20px 0}
.ph{position:relative;width:100%;height:370px;border-radius:6px;overflow:hidden}.ph img{width:100%;height:100%;object-fit:cover}
.lab{font-size:44px;font-weight:800;margin-top:22px}.sub{font-size:28px;font-weight:600;color:#5F6670;margin-top:8px;text-align:center}
'''.replace("ART/", ART)

# Portraits in art/g02.jpeg, a 3 x 3 grid: the agent (col 0, row 0), Mr. Tanaka (0, 1), David (1, 2).
POS = {"agent": "0% 0%", "tanaka": "0% 50%", "david": "50% 100%"}
def face(who, size=190): return f'<div class="pt" style="width:{size}px;height:{size}px;background-position:{POS[who]}"></div>'
def page(body): return f'<!DOCTYPE html><html><head><meta charset="utf-8"><style>{CSS}</style></head><body>{body}</body></html>'

P = {}
def person(who, name, role):
    return f'<div style="display:flex;flex-direction:column;align-items:center;width:260px">{face(who)}<div class="name">{name}</div><div class="role">{role}</div></div>'
P["learn-40-0"] = page(f'''<div class="panel"><h2>You carry both sides' words</h2>
<div style="display:flex;justify-content:space-between;align-items:flex-start;margin-top:30px;position:relative">
<div style="position:absolute;left:130px;right:130px;top:95px;border-top:8px dotted #C9A45C;z-index:0"></div>
<div style="position:relative;z-index:1">{person("david","David","The buyer")}</div>
<div style="position:relative;z-index:1">{person("agent","You","In between")}</div>
<div style="position:relative;z-index:1">{person("tanaka","Mr. Tanaka","The owner")}</div></div></div>''')

def step(n, t, col):
    return f'<div style="display:flex;flex-direction:column;align-items:center;gap:18px;width:250px"><div style="position:relative;z-index:1;width:120px;height:120px;border-radius:50%;box-shadow:0 0 0 14px #fff;background:{col};color:#fff;display:grid;place-items:center;font-size:52px;font-weight:800">{n}</div><div style="font-size:30px;font-weight:700;text-align:center;line-height:1.2">{t}</div></div>'
P["learn-40-1"] = page(f'''<div class="panel"><h2>The messenger, not the author</h2>
<div style="display:flex;justify-content:space-between;align-items:flex-start;margin-top:50px;position:relative">
<div style="position:absolute;left:125px;right:125px;top:56px;border-top:8px dotted #D8D1C4;z-index:0"></div>
{step(1,"Carry the real words","#2A4A7F")}{step(2,"Say whose words they are","#3E6DB5")}{step(3,"Keep private things private","#2E8B57")}</div></div>''')

def line(k, v): return f'<div style="display:grid;grid-template-columns:200px 1fr;gap:20px;align-items:center;padding:18px 0;border-bottom:2px solid #EEE8DD"><div style="font-size:26px;font-weight:700;color:#7A5418">{k}</div><div style="font-size:30px;font-weight:700">{v}</div></div>'
P["learn-40-2"] = page(f'''<div style="position:absolute;inset:0;background:linear-gradient(135deg,#C99B6B,#A97A4E)"></div>
<div style="position:absolute;left:170px;top:70px;width:660px;background:#fff;border-radius:10px;padding:40px 52px;transform:rotate(-1.5deg);box-shadow:0 30px 50px -20px rgba(0,0,0,.55)">
<div style="font-size:38px;font-weight:800;margin-bottom:14px">Written offer</div>
{line("Price","$200,000")}{line("Deposit","Within 3 days")}{line("Timing","Balance in 30 days")}{line("Conditions","The furniture stays")}
<div style="font-size:26px;font-weight:600;color:#5F6670;margin-top:26px">Buyer: David &nbsp;·&nbsp; Reply: “confirmed”</div></div>''')

P["learn-40-3"] = page(f'''<img class="full" src="{ART}29.jpeg" style="object-position:50% 70%"><div class="bub ag l" style="left:200px;top:40px">Accept, decline, or a new price?</div>''')

def col(who, name, items, fg, bg):
    li = "".join(f'<div style="background:{bg};color:{fg};border-radius:16px;padding:16px 20px;font-size:27px;font-weight:700">{x}</div>' for x in items)
    return f'<div style="display:flex;flex-direction:column;align-items:center;gap:14px">{face(who,120)}<div style="font-size:30px;font-weight:800;margin:6px 0 4px">{name} may value</div><div style="display:grid;gap:12px;width:100%">{li}</div></div>'
P["learn-40-4"] = page(f'''<div class="panel" style="padding:34px 44px"><div style="display:grid;grid-template-columns:1fr 1fr;gap:40px">
{col("david","David",["Moving in soon","The furniture included","Paying the balance later"],"#7A5418","#F6EEDF")}
{col("tanaka","Mr. Tanaka",["A quick, certain sale","Not paying to empty it","A larger deposit now"],"#1F5E40","#E8F2EC")}</div></div>''')

P["learn-40-5"] = page(f'''<div class="cards">
<div class="card"><div class="ph"><img src="{ART}10.jpeg" style="object-position:50% 60%"></div><div class="lab" style="color:#2A4A7F">Meet in person</div><div class="sub">With you there to help</div></div>
<div class="card"><div class="ph"><img src="{ART}36.jpeg" style="object-position:50% 60%"></div><div class="lab" style="color:#2E8B57">Ask your manager</div><div class="sub">When you are unsure</div></div></div>''')

P["scene-d-private"] = page(f'''<img class="full" src="{ART}29.jpeg" style="object-position:50% 70%"><div class="bub r" style="right:150px;top:60px">Between us…</div>''')

tmp = tempfile.mkdtemp()
for name, html in P.items():
    f = os.path.join(tmp, name + ".html"); open(f, "w").write(html)
    png = f[:-5] + ".png"
    subprocess.run([CHROME, "--headless=new", "--disable-gpu", "--hide-scrollbars", "--allow-file-access-from-files",
                    "--window-size=1000,650", "--virtual-time-budget=3000", "--screenshot=" + png, "file://" + f],
                   stderr=subprocess.DEVNULL, stdout=subprocess.DEVNULL)
    subprocess.run(["sips", "-s", "format", "jpeg", "-s", "formatOptions", "82", png, "--out", OUT + name + ".jpg"], stdout=subprocess.DEVNULL)
    print(name, os.path.getsize(OUT + name + ".jpg"))
