"""Rule card pictures (style A, approved 2026-12-11): a cast scene from art/ (git-ignored Gemini renders) with a crisp
speech bubble (words taken from the rule itself) or an action label, rendered in headless Chrome to img/rule-<lesson>-<section>-<rule>.jpg.
Run: python3 tools/pics/make_rule_pics.py [name ...]   (no names = all). Needs art/ on this computer."""
import subprocess, os, sys, tempfile
ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
ART = 'file://' + ROOT.replace(' ', '%20') + '/art/'
OUT = os.path.join(ROOT, 'img')
CHROME = '/Applications/Google Chrome.app/Contents/MacOS/Google Chrome'
CSS = '''*{box-sizing:border-box}body{margin:0;width:1000px;height:650px;overflow:hidden;background:#F3F0EA;font-family:Inter,system-ui,-apple-system,sans-serif;color:#1B2430}
.full{position:absolute;inset:0;width:1000px;height:650px;object-fit:cover}
.bub{position:absolute;white-space:nowrap;background:#fff;border:3px solid #2A4A7F;border-radius:24px;padding:16px 28px;font-weight:700;font-size:40px;line-height:1.2;box-shadow:0 8px 20px -10px rgba(0,0,0,.35)}
.bub::after{content:"";position:absolute;bottom:-17px;width:26px;height:26px;background:#fff;border-right:3px solid;border-bottom:3px solid;border-color:inherit;transform:rotate(45deg)}
.bub.two{white-space:normal;font-size:34px;padding:12px 24px;text-wrap:balance}.bub.l::after{left:44px}.bub.r::after{right:44px}.bub.cl{border-color:#9B4F28}
.chip{position:absolute;display:flex;gap:16px;align-items:center;background:#fff;border-radius:999px;padding:14px 32px 14px 16px;font-size:40px;font-weight:800;box-shadow:0 12px 28px -12px rgba(0,0,0,.45);white-space:nowrap}
.chip i{flex:none;width:56px;height:56px;border-radius:50%;display:grid;place-items:center;color:#fff;font-style:normal;font-size:32px;background:#2E8B57}
.chip.warn i{background:#B7791F}
.calc{position:absolute;right:36px;top:36px;background:#fff;border-radius:26px;padding:24px 32px;box-shadow:0 16px 36px -16px rgba(0,0,0,.5);display:grid;gap:12px;font-size:30px;font-weight:600}
.calc b{font-size:40px;font-weight:800}.calc .dim{color:#646B75;text-decoration:line-through}.calc .hi{color:#1F6B41}
'''
def img(f, pos='50% 60%'): return f'<img class="full" src="{ART}{f}" style="object-position:{pos}">'
def bub(t, x, y, side='l', who='', w=None):
    two = f' two" data-w="{w}' if w else ''
    return f'<div class="bub {side} {who}{two}" style="{"left" if side=="l" else "right"}:{x}px;top:{y}px;{f"width:{w}px" if w else ""}">{t}</div>'
def chip(t, css, kind='', mark='✓'): return f'<div class="chip {kind}" style="{css}"><i>{mark}</i>{t}</div>'
P = {
 'rule-0-1-0': img('3.jpeg') + chip('Not a fit? Say so first.', 'left:36px;bottom:36px', 'warn', '!'),
 'rule-0-2-0': img('26.jpeg', '50% 65%') + bub('Let me confirm that for you.', 130, 34),
 'rule-0-2-1': img('33.jpeg') + chip('Slow down. Never rush.', 'left:36px;bottom:36px'),
 'rule-0-2-2': img('g07.jpeg') + chip('Every step, every time', 'right:36px;top:36px'),
 'rule-1-2-0': img('29.jpeg', '50% 70%') + '<div class="calc"><span>Sale price <span class="dim">$200,000</span></span><span>Taxed on the gain</span><b class="hi">$60,000</b></div>',
 'rule-2-1-0': img('21.jpeg') + chip('Ground floor: not in their own name', 'left:36px;bottom:36px', 'warn', '!'),
 'rule-2-1-1': img('30.jpeg') + bub('How much foreign quota is left?', 90, 30),
 'rule-2-1-2': img('19.jpeg') + chip('Check the title, every unit', 'left:36px;bottom:36px'),
 'rule-2-2-0': img('g10.jpeg') + chip('Refundable? Confirm in writing.', 'right:36px;bottom:36px'),
 'rule-2-2-1': img('24.jpeg', '50% 60%') + bub('I recommend having your own lawyer review the SPA.', 60, 22, w=500),
 'rule-2-2-2': img('18.jpeg') + chip('Know the exact payment plan', 'left:36px;bottom:36px'),
 'rule-2-2-3': img('22.jpeg') + chip('Plan early for the last payment', 'left:36px;bottom:36px'),
 'rule-2-2-4': img('32.jpeg') + chip('Go with them to the handover', 'left:36px;bottom:36px'),
 'rule-2-2-5': img('g06.jpeg') + chip('Follow up until they hold the title', 'left:36px;bottom:36px'),
 'rule-3-2-0': img('27.jpeg') + bub('Have you invested in property before?', 70, 30),
 'rule-3-2-1': img('2.jpeg') + bub('What do you hope this investment gives you?', 80, 20, w=440),
 'rule-3-2-2': img('28.jpeg') + bub('What would make this the wrong decision for you?', 80, 20, w=470),
 'rule-42-3-0': img('24.jpeg', '50% 60%') + bub('Let\'s read what the contract says.', 60, 30),
 'rule-42-4-0': img('g08.jpeg') + chip('Show both, then recommend', 'left:36px;bottom:36px'),
}
def page(b): return f'<!DOCTYPE html><html><head><meta charset="utf-8"><style>{CSS}</style></head><body>{b}</body></html>'
names = sys.argv[1:] or list(P)
tmp = tempfile.mkdtemp()
for k in names:
    h = os.path.join(tmp, k + '.html'); open(h, 'w').write(page(P[k])); png = h[:-5] + '.png'
    subprocess.run([CHROME, '--headless=new', '--disable-gpu', '--hide-scrollbars', '--allow-file-access-from-files', '--window-size=1000,650',
                    '--virtual-time-budget=3000', '--screenshot=' + png, 'file://' + h], stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
    subprocess.run(['sips', '-s', 'format', 'jpeg', '-s', 'formatOptions', '82', png, '--out', os.path.join(OUT, k + '.jpg')], stdout=subprocess.DEVNULL)
    print(k, os.path.getsize(os.path.join(OUT, k + '.jpg')))
