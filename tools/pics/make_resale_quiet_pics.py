"""Pictures for "New projects or resale?" (img/learn-42-*.jpg), "Winning back quiet clients" (img/learn-44-*.jpg) and
the tough calls "It's cheaper, so it's safer" (img/scene-d-cheap.jpg) and "Please stop messaging me" (img/scene-d-stop.jpg).
HTML scenes over the Gemini cast in art/ (git-ignored) and the free-licence construction photo img/photo-offplan.jpg,
rendered in headless Chrome at 1000x650. Words are drawn here, never baked into a Gemini image.
Run from the repo root: python3 tools/pics/make_resale_quiet_pics.py
"""
import subprocess, os, tempfile

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", ".."))
ART = "file://" + os.path.join(ROOT, "art").replace(" ", "%20") + "/"
IMG = "file://" + os.path.join(ROOT, "img").replace(" ", "%20") + "/"
OUT = os.path.join(ROOT, "img") + "/"
CHROME = "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome"

CSS = '''*{box-sizing:border-box}body{margin:0;width:1000px;height:650px;overflow:hidden;background:#F3F0EA;font-family:Inter,system-ui,-apple-system,sans-serif;color:#1B2430}
.full{position:absolute;inset:0;width:1000px;height:650px;object-fit:cover}
.bub{position:absolute;background:#fff;border:3px solid #9B4F28;border-radius:22px;padding:14px 26px;font-weight:700;font-size:34px;line-height:1.2;box-shadow:0 8px 20px -10px rgba(0,0,0,.35);white-space:nowrap}
.bub::after{content:"";position:absolute;bottom:-17px;width:24px;height:24px;background:#fff;border-right:3px solid;border-bottom:3px solid;border-color:inherit;transform:rotate(45deg)}
.bub.r::after{right:40px}
.panel{position:absolute;inset:40px;background:#fff;border-radius:32px;box-shadow:0 16px 40px -24px rgba(0,0,0,.4);padding:40px 50px;display:flex;flex-direction:column;justify-content:center}
h2{margin:0 0 26px;text-align:center;font-size:40px;font-weight:800}
.cards{position:absolute;inset:50px;display:grid;grid-template-columns:1fr 1fr;gap:26px}
.card{background:#fff;border-radius:28px;box-shadow:0 16px 40px -24px rgba(0,0,0,.4);overflow:hidden;display:flex;flex-direction:column;align-items:center;padding:20px 20px 0}
.ph{position:relative;width:100%;height:370px;border-radius:6px;overflow:hidden}.ph img{width:100%;height:100%;object-fit:cover}
.lab{font-size:44px;font-weight:800;margin-top:22px}.sub{font-size:28px;font-weight:600;color:#5F6670;margin-top:8px;text-align:center}
.wood{position:absolute;inset:0;background:linear-gradient(135deg,#C99B6B,#A97A4E)}
.phone{position:absolute;width:360px;height:580px;background:#1B2430;border-radius:46px;padding:16px;box-shadow:0 30px 50px -20px rgba(0,0,0,.55)}
.scr{width:100%;height:100%;background:#F2F3F5;border-radius:34px;padding:28px 18px;display:flex;flex-direction:column;gap:16px}
.in{align-self:flex-start;background:#fff;border-radius:18px;padding:14px 18px;font-size:31px;line-height:1.3;max-width:300px}
.in b{display:block;font-size:21px;color:#9B4F28}
.out{align-self:flex-end;background:#2A4A7F;color:#fff;border-radius:18px;padding:14px 18px;font-size:31px;line-height:1.3;max-width:300px}
'''

def page(body): return f'<!DOCTYPE html><html><head><meta charset="utf-8"><style>{CSS}</style></head><body>{body}</body></html>'
def two(img1, pos1, lab1, sub1, c1, img2, pos2, lab2, sub2, c2):
    return page(f'''<div class="cards">
<div class="card"><div class="ph"><img src="{img1}" style="object-position:{pos1}"></div><div class="lab" style="color:{c1}">{lab1}</div><div class="sub">{sub1}</div></div>
<div class="card"><div class="ph"><img src="{img2}" style="object-position:{pos2}"></div><div class="lab" style="color:{c2}">{lab2}</div><div class="sub">{sub2}</div></div></div>''')
def step(n, t, col):
    return f'<div style="display:flex;flex-direction:column;align-items:center;gap:18px;width:260px"><div style="position:relative;z-index:1;width:116px;height:116px;border-radius:50%;box-shadow:0 0 0 14px #fff;background:{col};color:#fff;display:grid;place-items:center;font-size:50px;font-weight:800">{n}</div><div style="font-size:29px;font-weight:700;text-align:center;line-height:1.2">{t}</div></div>'
def steps(title, a, b, c):
    return page(f'''<div class="panel"><h2>{title}</h2>
<div style="display:flex;justify-content:space-between;align-items:flex-start;margin-top:40px;position:relative">
<div style="position:absolute;left:130px;right:130px;top:54px;border-top:8px dotted #D8D1C4;z-index:0"></div>
{step(1,a,"#2A4A7F")}{step(2,b,"#3E6DB5")}{step(3,c,"#2E8B57")}</div></div>''')

P = {}
P["learn-42-0"] = two(IMG + "photo-offplan.jpg", "50% 40%", "New project", "Pay while it's built", "#7A5418",
                      ART + "21.jpeg", "50% 50%", "Resale", "Ready now", "#1F5E40")

def cmp_row(k, a, b):
    return f'<div style="display:grid;grid-template-columns:190px 1fr 1fr;gap:14px;align-items:center"><div style="font-size:24px;font-weight:700;color:#5F6670">{k}</div><div style="background:#F6EEDF;color:#7A5418;border-radius:14px;padding:14px 18px;font-size:25px;font-weight:700">{a}</div><div style="background:#E8F2EC;color:#1F5E40;border-radius:14px;padding:14px 18px;font-size:25px;font-weight:700">{b}</div></div>'
P["learn-42-1"] = page(f'''<div class="panel" style="padding:34px 44px">
<div style="display:grid;grid-template-columns:190px 1fr 1fr;gap:14px;margin-bottom:14px"><div></div><div style="font-size:30px;font-weight:800;text-align:center">New project</div><div style="font-size:30px;font-weight:800;text-align:center">Resale</div></div>
<div style="display:grid;gap:12px">{cmp_row("You see","Plans, a show unit","The real unit")}{cmp_row("You pay","While it's built","At the transfer")}{cmp_row("The keys","When it's finished","Soon after")}{cmp_row("Main risk","Delay","Title and debts")}</div></div>''')

P["learn-42-2"] = steps("Before a deposit on a new project", "Finished buildings", "Licence and land title", "The payment plan")

def ck(t): return f'<div style="display:flex;gap:16px;align-items:center;font-size:28px;font-weight:700"><span style="flex:none;width:44px;height:44px;border-radius:11px;background:#0B6E6A;color:#fff;display:grid;place-items:center;font-size:28px;font-weight:800">✓</span>{t}</div>'
P["learn-42-3"] = page(f'''<div class="wood"></div>
<img src="{IMG}title-strata.jpg" style="position:absolute;left:40px;top:40px;width:470px;height:570px;object-fit:cover;border-radius:20px;box-shadow:0 30px 50px -20px rgba(0,0,0,.55)">
<div style="position:absolute;right:50px;top:150px;width:420px;background:#fff;border-radius:28px;padding:34px 32px;display:grid;gap:24px;box-shadow:0 20px 40px -20px rgba(0,0,0,.5)">
<div style="font-size:32px;font-weight:800">Resale checks</div>{ck("The title")}{ck("Debts and fees")}{ck("The unit itself")}</div>''')

P["learn-42-4"] = two(IMG + "photo-offplan.jpg", "50% 40%", "Can wait?", "A new project may suit", "#7A5418",
                      ART + "32.jpeg", "50% 50%", "Needs it now?", "Resale may suit", "#1F5E40")

P["scene-d-cheap"] = page(f'''<img class="full" src="{ART}22.jpeg" style="object-position:50% 70%"><div class="bub r" style="right:70px;top:40px">It's cheaper, so it's safer.</div>''')

P["learn-44-0"] = page(f'''<div class="wood"></div>
<div class="phone" style="left:110px;top:35px;transform:rotate(-3deg)"><div class="scr">
<div style="font-size:18px;font-weight:700;color:#5F6670;text-align:center">Today</div>
<div class="out">Good morning, Mr. Tanaka. A managed one bedroom has just come up, close to what you described. Would you like the details?</div></div></div>
<div style="position:absolute;right:90px;top:150px;width:330px;background:#fff;border-radius:28px;overflow:hidden;box-shadow:0 20px 40px -20px rgba(0,0,0,.5);text-align:center">
<div style="background:#A23B34;color:#fff;font-size:28px;font-weight:800;padding:14px">Last reply</div>
<div style="font-size:110px;font-weight:800;line-height:1;padding:26px 0 6px">3</div><div style="font-size:32px;font-weight:700;color:#5F6670;padding-bottom:30px">months ago</div></div>''')

def row(a, b): return f'<div style="display:grid;grid-template-columns:1fr 70px 1fr;align-items:center;gap:10px"><div style="background:#F6EEDF;border-radius:18px;padding:18px 22px;font-size:28px;font-weight:700;color:#7A5418">{a}</div><div style="text-align:center;font-size:44px;color:#9AA0A8">→</div><div style="background:#E8F2EC;border-radius:18px;padding:18px 22px;font-size:28px;font-weight:700;color:#1F5E40">{b}</div></div>'
P["learn-44-1"] = page(f'''<div class="panel"><h2>Why quiet → what helps</h2><div style="display:grid;gap:18px">
{row("Busy","A short message, no pressure")}{row("Not ready yet","Something useful for later")}{row("Felt pushed","Room to say no")}</div></div>''')

P["learn-44-2"] = steps("Three steps back", "Read your notes first", "Bring one new, useful thing", "Ask one easy question")

P["learn-44-3"] = page(f'''<div class="wood"></div>
<div class="phone" style="left:320px;top:35px;transform:rotate(-2deg)"><div class="scr">
<div class="in"><b>Sophea</b>Thank you, but we've decided to wait until next year.</div>
<div class="out">Thank you for letting me know, Sophea. If anything changes, I'm happy to help.</div></div></div>''')

P["scene-d-stop"] = page(f'''<div class="wood"></div>
<div class="phone" style="left:320px;top:35px;transform:rotate(-2deg)"><div class="scr">
<div class="out" style="opacity:.75">Hi Sophea, just following up again…</div>
<div class="out" style="opacity:.75">Hi Sophea, any news?</div>
<div class="in"><b>Sophea</b>Please stop messaging me.</div></div></div>''')

tmp = tempfile.mkdtemp()
for name, html in P.items():
    f = os.path.join(tmp, name + ".html"); open(f, "w").write(html)
    png = f[:-5] + ".png"
    subprocess.run([CHROME, "--headless=new", "--disable-gpu", "--hide-scrollbars", "--allow-file-access-from-files",
                    "--window-size=1000,650", "--virtual-time-budget=3000", "--screenshot=" + png, "file://" + f],
                   stderr=subprocess.DEVNULL, stdout=subprocess.DEVNULL)
    subprocess.run(["sips", "-s", "format", "jpeg", "-s", "formatOptions", "82", png, "--out", OUT + name + ".jpg"], stdout=subprocess.DEVNULL)
    print(name, os.path.getsize(OUT + name + ".jpg"))
