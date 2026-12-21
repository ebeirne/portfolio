"""Generic spec-carousel maker.
Each spec is spec/specs/<slug>.json:
{
 "slug": "acme", "co": "Acme", "title": "Page title", "intro": "One paragraph for the spec page.",
 "theme": "light" | "dark", "accent": "#ff5a1f", "source": "https://acme.com",
 "slides": [ {"k": "kicker", "h": "Headline", "p": "optional sub line", "big": "optional big number",
              "mono": ["optional", "mono chips"], "list": ["optional", "list rows"]} , ... ]
}
Run: python -I make_spec.py [slug ...]   (no args = all)
Writes spec/media/<slug>-<n>.jpg, spec/media/<slug>-carousel.pdf. build.py turns the JSON into spec/<slug>.html.
"""
import json, sys, pathlib, html
from playwright.sync_api import sync_playwright
from PIL import Image

D = pathlib.Path(__file__).parent
SPECS = D / "specs"; MEDIA = D / "media"; MEDIA.mkdir(exist_ok=True)
FONTS = '<link href="https://fonts.googleapis.com/css2?family=Archivo:wght@400;600;800&family=Instrument+Serif:ital@0;1&family=JetBrains+Mono&display=swap" rel="stylesheet">'
e = html.escape

def css(t, ac):
    bg, fg, mute, line, card = ("#f4f2ee", "#111", "#444", "#e4e1da", "#fff") if t == "light" else ("#0b0b0d", "#f2f2f2", "#a5a5a5", "#1d1d22", "#151519")
    return f"""*{{margin:0;padding:0;box-sizing:border-box}}
html,body{{width:1080px;height:1350px;background:{bg};color:{fg};font-family:'Archivo',sans-serif}}
.grid{{position:absolute;inset:0;background-image:linear-gradient({line} 1px,transparent 1px),linear-gradient(90deg,{line} 1px,transparent 1px);background-size:54px 54px;opacity:.6}}
.bar{{position:absolute;top:0;left:0;right:0;height:14px;background:{ac}}}
.n{{position:absolute;top:56px;right:96px;font-family:'JetBrains Mono';font-size:24px;color:{mute}}}
.co{{position:absolute;top:56px;left:96px;font-family:'JetBrains Mono';font-size:24px;color:{mute};letter-spacing:.08em}}
.s{{position:absolute;inset:0;padding:130px 96px;display:flex;flex-direction:column;justify-content:center}}
.k{{font-family:'JetBrains Mono';font-size:26px;letter-spacing:.14em;text-transform:uppercase;color:{ac};margin-bottom:28px;position:relative}}
h1{{font-size:82px;line-height:1.03;font-weight:800;letter-spacing:-.025em;position:relative}}
h1 em{{font-style:normal;color:{ac}}}
p{{font-size:40px;line-height:1.3;margin-top:38px;color:{mute};position:relative}}
.big{{font-size:260px;font-weight:800;line-height:.85;letter-spacing:-.05em;color:{ac};position:relative;margin-bottom:24px}}
.mono{{margin-top:40px;display:flex;flex-direction:column;gap:14px;position:relative}}
.mono div{{font-family:'JetBrains Mono';font-size:34px;background:{card};border:2px solid {fg};padding:14px 22px;align-self:flex-start}}
.mono div:last-child{{background:{ac};border-color:{ac};color:#fff}}
ul{{list-style:none;margin-top:44px;position:relative}}
li{{font-size:36px;line-height:1.3;padding:20px 0;border-top:2px solid {fg}}}
.fine{{position:absolute;bottom:40px;left:96px;right:96px;font-family:'JetBrains Mono';font-size:18px;color:{mute};opacity:.8}}"""

def slide(sp, i, s):
    n = len(sp["slides"])
    body = ""
    if s.get("k"): body += f'<div class="k">{e(s["k"])}</div>'
    if s.get("big"): body += f'<div class="big">{e(s["big"])}</div>'
    # *word* in a headline is highlighted
    h = e(s["h"]);
    while "*" in h and h.count("*") >= 2:
        h = h.replace("*", "<em>", 1).replace("*", "</em>", 1)
    body += f"<h1>{h}</h1>"
    if s.get("mono"): body += '<div class="mono">' + "".join(f"<div>{e(m)}</div>" for m in s["mono"]) + "</div>"
    if s.get("list"): body += "<ul>" + "".join(f"<li>{e(x)}</li>" for x in s["list"]) + "</ul>"
    if s.get("p"): body += f'<p>{e(s["p"])}</p>'
    return (f'<html><head>{FONTS}<style>{css(sp.get("theme","light"), sp.get("accent","#ff5a1f"))}</style></head><body>'
            f'<div class="grid"></div><div class="bar"></div><div class="co">{e(sp["co"].upper())}</div><div class="n">{i} / {n}</div>'
            f'<div class="s">{body}</div><div class="fine">Spec by Ethan Beirne. Not made for or approved by {e(sp["co"])}. Facts from {e(sp["source"])}</div></body></html>')

def make(slugs):
    files = [SPECS / f"{s}.json" for s in slugs] if slugs else sorted(SPECS.glob("*.json"))
    with sync_playwright() as p:
        b = p.chromium.launch(channel="chrome"); pg = b.new_page(viewport={"width":1080, "height":1350})
        for f in files:
            sp = json.loads(f.read_text(encoding="utf-8")); ims = []
            for i, s in enumerate(sp["slides"], 1):
                pg.set_content(slide(sp, i, s)); pg.wait_for_timeout(600)
                out = MEDIA / f'{sp["slug"]}-{i}.png'; pg.screenshot(path=str(out))
                im = Image.open(out).convert("RGB"); im.save(out.with_suffix(".jpg"), quality=86); out.unlink(); ims.append(im)
            ims[0].save(MEDIA / f'{sp["slug"]}-carousel.pdf', save_all=True, append_images=ims[1:])
            sheet = Image.new("RGB", (540 * 3, 675 * ((len(ims) + 2) // 3)), (40, 40, 40))
            for i, im in enumerate(ims): sheet.paste(im.resize((540, 675)), ((i % 3) * 540, (i // 3) * 675))
            sheet.save(MEDIA / f'_sheet-{sp["slug"]}.jpg', quality=80)
            print("made", sp["slug"], len(ims), "slides")
        b.close()

if __name__ == "__main__":
    make(sys.argv[1:])
