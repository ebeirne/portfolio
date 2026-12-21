"""Builds the portfolio: index.html + work/<slug>.html from the WORK list.
Run: python -I build.py   (from anywhere)
Copy rules: real numbers only, no em dashes, concepts labelled as concepts."""
import pathlib, html

ROOT = pathlib.Path(__file__).parent
NAME = "Ethan Beirne"
EMAIL = "ethan.g.beirne@gmail.com"
X = "https://x.com/ethanbeirneLI"

WORK = [
 dict(slug="camino", n="01", title="Camino", kind="Civic tech / Product story", year="2026",
  card="assets/camino.jpg",
  line="Road money, made readable. A village administrator asked for the full report within two days.",
  role="Research, writing, design, code and outreach. Solo.",
  problem="Small New York villages get state money to fix their roads, but the rules are dense and the numbers live in spreadsheets nobody reads. The person who decides has about five minutes. The job was to make five years of road money make sense on one page, to someone who never asked for it.",
  made=[
   "A pipeline that turns public data (Census street maps, state road money, state aerial photos) into a one-page plan for any village. I ran it for 91 Long Island villages.",
   "An interactive mockup: pick a plan, press play, and watch the streets change colour year by year as the money runs out or doesn't.",
   "The words. Cold emails to village officials and town highway superintendents, printed letters, and a public site. One rule I set for the copy: the state pays this money back after the work is done, so we say \"carried over, not yet reimbursed\", never \"unclaimed\". Being exact is what makes an official trust the rest.",
  ],
  numbers=[("91","village plans, built from public data"),("$246k","a year in state money for Sea Cliff, against about $503k a year of need"),("2 days","from the first send to the first request for the full report")],
  media=[("img","assets/camino.jpg","The roads view. Colours are condition; lilac is what the plan fixes by the chosen year."),
         ("img","assets/camino-bus.jpg","The same village, seen through its bus lines.")],
  links=[("Live site","https://ebeirne.github.io/camino-site/"),("Sample report (PDF)","../assets/li-road-money-sample.pdf")],
  result="Outreach started December 18, 2026. Within two days a Long Island village administrator asked for the full report, and I sent it. Pilots are being offered now. No paid customer yet, and I won't claim one.",
  next="Ride along on a real road drive and replace the sample condition scores with measured ones."),

 dict(slug="model-citizen", n="02", title="Model Citizen", kind="Identity / Social", year="2026",
  card="assets/mc-sheet.jpg", cardpos="left",
  line="Five looks in two days to find one voice for a page with no face.",
  role="Art direction, writing, and the renderer that makes every post.",
  problem="A faceless page about AI tools. Every page in that niche looks the same: neon, emoji, \"you're using ChatGPT wrong\". It needed a look you would recognise without a logo, and a voice that sounded like a person who had taste and no face.",
  made=[
   "Version 1: lilac highlighter on black. Clean, but it looked like everyone else.",
   "Version 2 and 3: a candle-lit veiled figure for the identity, then each post set as a chapter of an old book. Beautiful, but too quiet to stop a thumb.",
   "Version 4: I studied two carousels that had 9K and 15.9K likes and copied their structure, not their look: a big number on the cover, a map of what's inside, dense rows.",
   "Three side-by-side concepts (The Faceless Order, The Case File, The Gallery), then the final: Bodoni headlines, candle gold, four items a slide, one line each.",
   "A renderer that turns a short text file into Instagram and TikTok sizes, plus a reel, so a post takes minutes, not an evening.",
  ],
  numbers=[("5","visual directions in two days"),("14","posts written and rendered"),("1","posted so far")],
  media=[("img","assets/mc-v1.jpg","Version 1."),("img","assets/mc-v3.jpg","Version 3, the book chapter."),("img","assets/mc-v4.jpg","Version 4, built to convert."),
         ("img","assets/mc-concepts.jpg","Three concepts, side by side."),("img","assets/mc-sheet.jpg","The final system, one full post."),
         ("video","assets/mc-reel.mp4","The reel cut of the first privacy post.")],
  links=[],
  result="The page moved to digital privacy, a niche with real sponsors and almost no good-looking pages. The system works; the posting schedule didn't. One post is up, the rest are ready. The lesson I took: the look was the fun part, consistency is the job.",
  next="Post the queue, then judge the calm version against the dense one on saves per view."),

 dict(slug="city-overlook", n="03", title="City Overlook", kind="3D / Film study", year="2026",
  card="assets/city.jpg",
  line="A city at night, built and lit in Blender, shot like a still from a film.",
  role="Everything: modelling, lighting, camera.",
  problem="Can I make one frame feel like the opening of a film? A quiet road, a tired town, and something enormous behind it.",
  made=[
   "A procedural Blender scene: towers, windows, skybridges, haze, a wet road, a fence and a meadow. No AI image or video generation; every light is placed.",
   "A five-second slow push toward the city, set up for a 4K render in Cycles.",
   "Many passes on the light alone. The early versions were bright and busy; the later ones are darker, with a few warm windows doing the work.",
  ],
  numbers=[],
  media=[("img","assets/city-v9.jpg","An early pass."),("img","assets/city-v16.jpg","Working on depth."),("img","assets/city.jpg","The current frame.")],
  links=[],
  result="A finished still and a camera blockout. The full 4K animation is not rendered yet, and the rider in the scene is still a rough blockout.",
  next="A character pass on the rider, then the full render."),

 dict(slug="gainlist", n="04", title="Gainlist", kind="Product video", year="2026",
  card="assets/gainlist-strip.jpg",
  line="A 21-second demo that shows the app working and ends on the real receipt.",
  role="Product, writing, edit.",
  problem="Gainlist gives skinny guys their bulking numbers and a priced grocery list for their own store. A creator's idea was to hold his real receipt next to the app's list. I needed a cut that proved the app works before anyone scrolled away.",
  made=[
   "A vertical 21-second edit at 120 bpm, so every cut lands on a beat: the hook, a one-minute quiz shown one screen per beat, the numbers, the list, the day's meals, the price.",
   "The hook is the question the viewer is already asking: \"Bulking on $50 a week?\"",
   "Only real app screens. Week one comes out at $53.04, three dollars over the budget. I kept that in. A demo that admits three dollars is easier to believe than one that's perfect.",
  ],
  numbers=[("21 s","total length"),("120","beats per minute, one cut per beat"),("$53.04","week one, shown as it is")],
  media=[("video","assets/gainlist-demo.mp4","The demo, with sound.")],
  links=[],
  result="A rough cut made for a creator pitch. I'm not claiming results from it.",
  next="Shoot the creator's receipt and cut the two together."),

 dict(slug="nocturne", n="05", title="Nocturne", kind="Brand concept", year="2026",
  card="assets/nocturne.jpg",
  line="How do you sell a scent through a screen?",
  role="Concept, 3D imagery, site.",
  problem="You can't smell a website. A fragrance page has to turn a smell into a mood and a mood into a choice, fast.",
  made=[
   "An independent fragrance concept with original Blender imagery of the bottle.",
   "A scent story written to be read in seconds, then a working format picker that turns wanting it into choosing it.",
  ],
  numbers=[],
  media=[("img","assets/nocturne.jpg","The bottle, rendered in Blender.")],
  links=[("Open the concept","https://beirne-websites.vercel.app/nocturne/")],
  result="A self-initiated concept, not a product for sale. Some imagery of the wearer is AI-generated.",
  next=""),

 dict(slug="edit-py", n="06", title="edit.py", kind="Creative tool", year="2026",
  card=None,
  line="The video editor I wrote so cutting a short takes minutes.",
  role="Design and code.",
  problem="For short-form, the edit is the bottleneck: cut the pauses, time the captions to each word, fit the screen recording to the voice, get the loudness right. Doing it by hand every time kills the volume you need.",
  made=[
   "Transcribes the voiceover with word-level timing, then cuts every dead pause.",
   "Fits the screen recording to the voice so the picture never runs ahead of the words.",
   "Burns in captions that highlight each word as it is said, plus a hook box for the first seconds.",
   "Sets loudness to the level the apps expect (-14 LUFS) and writes the video and a subtitle file.",
  ],
  numbers=[],
  media=[("code","", "python edit.py --screen rec.mp4 --voice vo.m4a\n\n  transcribe     word timings\n  cut            pauses over 0.18 s\n  fit            screen recording to voice\n  captions       3 words at a time, highlighted\n  loudness       -14 LUFS\n  write          ad.mp4 1080x1920 + ad.srt")],
  links=[],
  result="I use it for my own videos. It's a personal tool, not a product.",
  next=""),
]

CSS = """
*{margin:0;padding:0;box-sizing:border-box}
:root{--gold:#c9a15e;--mute:#9a9a9a;--dim:#6f6f6f}
html{background:#050505}
body{background:#050505;color:#ececec;font-family:'Inter Tight',system-ui,sans-serif;font-size:16px;line-height:1.6;-webkit-font-smoothing:antialiased}
a{color:inherit}
.serif{font-family:'Instrument Serif',Georgia,serif;font-weight:400}
.top{display:flex;justify-content:space-between;align-items:center;padding:28px 44px;font-size:12px;letter-spacing:.2em;text-transform:uppercase;color:#cfcfcf;position:relative;z-index:2}
.top a{text-decoration:none;margin-left:28px}.top a:hover{color:var(--gold)}
.hero{min-height:100vh;position:relative;background:url(assets/city.jpg) center/cover;display:flex;flex-direction:column}
.hero:after{content:"";position:absolute;inset:0;background:linear-gradient(180deg,rgba(0,0,0,.45),rgba(0,0,0,.05) 38%,rgba(5,5,5,.96))}
.hero .title{position:relative;z-index:1;margin-top:auto;padding:0 44px 72px}
.hero h1{font-family:'Instrument Serif',serif;font-weight:400;font-size:clamp(56px,8.2vw,124px);line-height:.95}
.hero h1 i{color:var(--gold)}
.hero p{margin-top:22px;font-size:17px;color:#c4c4c4;max-width:600px}
.sec{padding:110px 44px 40px}
.label{font-size:11px;letter-spacing:.22em;text-transform:uppercase;color:var(--dim)}
.grid{display:grid;grid-template-columns:1fr 1fr;gap:80px 56px;margin-top:40px}
.card{text-decoration:none;display:block}
.card .im{aspect-ratio:16/9;overflow:hidden;background:#111}
.card img{width:100%;height:100%;object-fit:cover;transition:transform .8s ease,filter .8s ease;filter:brightness(.92)}
.card:hover img{transform:scale(1.025);filter:brightness(1)}
.card .term{width:100%;height:100%;padding:8% 9%;font-family:'JetBrains Mono',monospace;font-size:clamp(11px,1.1vw,15px);color:#d8d8d8;white-space:pre;background:#0c0c0c;border:1px solid #1f1f1f;line-height:1.7}
.term b{color:var(--gold);font-weight:400}
.meta{display:flex;justify-content:space-between;margin-top:16px;font-size:11px;letter-spacing:.2em;text-transform:uppercase;color:var(--dim)}
.card h2{font-family:'Instrument Serif',serif;font-weight:400;font-size:46px;line-height:1.1;margin-top:6px}
.card:hover h2{color:var(--gold)}
.card p{color:var(--mute);font-size:15px;margin-top:6px;max-width:560px}
.about{display:grid;grid-template-columns:1fr 1.3fr;gap:56px;padding:120px 44px;border-top:1px solid #1c1c1c;margin-top:80px}
.about h3{font-family:'Instrument Serif',serif;font-weight:400;font-size:52px;line-height:1.05}
.about h3 i{color:var(--gold)}
.about p{color:#bdbdbd;margin-bottom:18px;max-width:620px}
.does{display:flex;flex-wrap:wrap;gap:10px;margin-top:26px}
.does span{border:1px solid #2a2a2a;padding:6px 14px;font-size:13px;color:#cfcfcf;border-radius:99px}
.contact{padding:120px 44px 60px;border-top:1px solid #1c1c1c}
.contact a.big{font-family:'Instrument Serif',serif;font-size:clamp(40px,6vw,88px);text-decoration:none;display:inline-block;line-height:1.05}
.contact a.big:hover{color:var(--gold)}
.foot{display:flex;justify-content:space-between;margin-top:80px;font-size:12px;color:var(--dim);letter-spacing:.1em;text-transform:uppercase}
/* case pages */
.case-hero{padding:40px 44px 0}
.case-hero h1{font-family:'Instrument Serif',serif;font-weight:400;font-size:clamp(64px,10vw,150px);line-height:.95;margin-top:70px}
.case-hero .lede{font-size:22px;color:#cfcfcf;max-width:820px;margin-top:22px;line-height:1.45}
.facts{display:flex;gap:56px;margin-top:40px;padding-bottom:40px;border-bottom:1px solid #1c1c1c;flex-wrap:wrap}
.facts div{font-size:14px;color:var(--mute)}.facts b{display:block;font-size:11px;letter-spacing:.2em;text-transform:uppercase;color:var(--dim);font-weight:400;margin-bottom:4px}
.block{display:grid;grid-template-columns:240px 1fr;gap:40px;padding:56px 44px;border-bottom:1px solid #141414}
.block .body{max-width:760px;font-size:18px;color:#d0d0d0}
.block ol{list-style:none;counter-reset:s}
.block li{counter-increment:s;padding:0 0 18px 44px;position:relative}
.block li:before{content:counter(s,decimal-leading-zero);position:absolute;left:0;top:4px;font-size:12px;color:var(--gold);letter-spacing:.1em}
.nums{display:grid;grid-template-columns:repeat(3,1fr);gap:40px;padding:56px 44px;border-bottom:1px solid #141414}
.nums div{font-size:15px;color:var(--mute)}
.nums b{display:block;font-family:'Instrument Serif',serif;font-weight:400;font-size:72px;color:#f0f0f0;line-height:1}
.media{padding:56px 44px;display:grid;grid-template-columns:1fr 1fr;gap:40px}
.media figure.wide{grid-column:1/-1}
.media img,.media video{width:100%;display:block;background:#111}
.media video.tall{max-height:86vh;width:auto;margin:0 auto}
.media figcaption{font-size:13px;color:var(--dim);margin-top:10px}
.media pre{font-family:'JetBrains Mono',monospace;font-size:15px;background:#0c0c0c;border:1px solid #1f1f1f;padding:36px;color:#d8d8d8;line-height:1.8;overflow:auto}
.links{padding:0 44px 40px;display:flex;gap:16px;flex-wrap:wrap}
.links a{border:1px solid #333;padding:10px 20px;border-radius:99px;text-decoration:none;font-size:14px}
.links a:hover{border-color:var(--gold);color:var(--gold)}
.nextp{display:flex;justify-content:space-between;align-items:end;padding:90px 44px 60px;text-decoration:none}
.nextp span{font-size:11px;letter-spacing:.2em;text-transform:uppercase;color:var(--dim)}
.nextp h2{font-family:'Instrument Serif',serif;font-weight:400;font-size:clamp(48px,7vw,96px);line-height:1}
.nextp:hover h2{color:var(--gold)}
.fade{opacity:0;transform:translateY(18px);transition:opacity .9s ease,transform .9s ease}.fade.in{opacity:1;transform:none}
@media(max-width:820px){
 .top{padding:22px}.top a{margin-left:16px}
 .hero .title,.sec,.about,.contact,.case-hero,.block,.nums,.media,.links,.nextp{padding-left:22px;padding-right:22px}
 .grid,.about,.media{grid-template-columns:1fr}.block{grid-template-columns:1fr;gap:12px}
 .nums{grid-template-columns:1fr;gap:28px}.card h2{font-size:38px}
}
"""

FONTS = '<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin><link href="https://fonts.googleapis.com/css2?family=Instrument+Serif:ital@0;1&family=Inter+Tight:wght@400;500&family=JetBrains+Mono&display=swap" rel="stylesheet">'
JS = "<script>const io=new IntersectionObserver(e=>e.forEach(x=>{if(x.isIntersecting){x.target.classList.add('in');io.unobserve(x.target)}}),{threshold:.12});document.querySelectorAll('.fade').forEach(el=>io.observe(el));</script>"
e = html.escape

def head(title, desc, prefix=""):
    return f'<!DOCTYPE html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>{e(title)}</title><meta name="description" content="{e(desc)}"><meta property="og:title" content="{e(title)}"><meta property="og:description" content="{e(desc)}"><meta property="og:image" content="{prefix}assets/city.jpg">{FONTS}<link rel="stylesheet" href="{prefix}style.css"></head><body>'

def term(w):
    code = w["media"][0][2]
    lines = code.split("\n")
    return '<div class="term">' + e(lines[0]) + "\n" + "\n".join(("<b>" + e(l[:17]) + "</b>" + e(l[17:])) if l.strip() else "" for l in lines[1:]) + "</div>"

def card(w):
    im = term(w) if w["card"] is None else f'<img src="{w["card"]}" alt="{e(w["title"])}" style="object-position:{w.get("cardpos","center")}">'
    return f'<a class="card fade" href="work/{w["slug"]}.html"><div class="im">{im}</div><div class="meta"><span>No. {w["n"]} &nbsp; {e(w["kind"])}</span><span>{w["year"]}</span></div><h2>{e(w["title"])}</h2><p>{e(w["line"])}</p></a>'

def index():
    desc = "Ethan Beirne makes hard things make sense: the words, the look, the video and the code."
    s = head(f"{NAME}", desc)
    s += f'<section class="hero"><div class="top"><span>{NAME}</span><span><a href="#reel">Reel</a><a href="#work">Work</a><a href="#about">About</a><a href="#contact">Contact</a></span></div>'
    s += '<div class="title"><h1>I make hard things<br><i>make sense.</i></h1><p>The words, the look, the video and the code, usually by myself. Open to founding storyteller, creative and new media roles. NYC or remote.</p></div></section>'
    s += '<section class="sec" id="reel"><div class="label">Reel, 30 seconds</div><video src="assets/reel.mp4" poster="assets/reel-poster.jpg" controls playsinline preload="metadata" style="width:100%;margin-top:28px;display:block;background:#111"></video></section>'
    s += '<section class="sec" id="work"><div class="label">Selected work, 2026</div><div class="grid">' + "".join(card(w) for w in WORK) + "</div></section>"
    s += ('<section class="about" id="about"><h3 class="fade">I find the story,<br><i>then I ship all of it.</i></h3><div class="fade">'
          "<p>I'm a builder on Long Island. I start companies and make everything people see: the pitch, the page, the video, the letter that gets a town official to write back. I write the code too, so an idea becomes a thing in days, not a deck.</p>"
          "<p>My bias is toward plain words and real numbers. If a demo is three dollars over budget, the demo says so. That's usually the part people believe.</p>"
          '<div class="does"><span>Writing</span><span>Art direction</span><span>Short-form video</span><span>Websites</span><span>3D</span><span>AI tools I build myself</span></div></div></section>')
    s += f'<section class="contact" id="contact"><div class="label">Contact</div><a class="big" href="mailto:{EMAIL}">{EMAIL}</a><div class="foot"><span><a href="{X}">X / @ethanbeirneLI</a></span><span>Long Island, NY</span></div></section>'
    return s + JS + "</body></html>"

def media(m):
    kind, src, cap = m
    if kind == "img":
        return f'<figure class="fade"><img src="../{src}" alt="{e(cap)}" loading="lazy"><figcaption>{e(cap)}</figcaption></figure>'
    if kind == "video":
        tall = ' class="tall"' if ("gainlist" in src or "mc-reel" in src) else ""
        poster = {"assets/gainlist-demo.mp4": "../assets/gainlist-poster.jpg", "assets/mc-reel.mp4": "../assets/mc-reel-poster.jpg"}.get(src, "")
        p = f' poster="{poster}"' if poster else ""
        return f'<figure class="wide fade"><video{tall} src="../{src}"{p} controls playsinline preload="metadata"></video><figcaption>{e(cap)}</figcaption></figure>'
    return f'<figure class="wide fade"><pre>{e(cap)}</pre></figure>'

def case(i, w):
    nxt = WORK[(i + 1) % len(WORK)]
    s = head(f'{w["title"]} / {NAME}', w["line"], "../")
    s += f'<div class="top"><a href="../index.html" style="margin:0">{NAME}</a><span><a href="../index.html#work">Work</a><a href="../index.html#contact">Contact</a></span></div>'
    s += f'<section class="case-hero"><div class="label">No. {w["n"]} &nbsp; {e(w["kind"])} &nbsp; {w["year"]}</div><h1>{e(w["title"])}</h1><p class="lede">{e(w["line"])}</p>'
    s += f'<div class="facts"><div><b>Role</b>{e(w["role"])}</div></div></section>'
    s += f'<section class="block"><div class="label">The problem</div><div class="body fade">{e(w["problem"])}</div></section>'
    s += '<section class="block"><div class="label">What I made</div><div class="body fade"><ol>' + "".join(f"<li>{e(x)}</li>" for x in w["made"]) + "</ol></div></section>"
    if w["numbers"]:
        s += '<section class="nums">' + "".join(f'<div class="fade"><b>{e(a)}</b>{e(b)}</div>' for a, b in w["numbers"]) + "</section>"
    s += '<section class="media">' + "".join(media(m) for m in w["media"]) + "</section>"
    if w["links"]:
        s += '<div class="links">' + "".join(f'<a href="{u}" target="_blank" rel="noopener">{e(t)} &rarr;</a>' for t, u in w["links"]) + "</div>"
    s += f'<section class="block"><div class="label">What happened</div><div class="body fade">{e(w["result"])}</div></section>'
    if w["next"]:
        s += f'<section class="block"><div class="label">What\'s next</div><div class="body fade">{e(w["next"])}</div></section>'
    s += f'<a class="nextp" href="{nxt["slug"]}.html"><div><span>Next</span><h2>{e(nxt["title"])}</h2></div><span>No. {nxt["n"]}</span></a>'
    return s + JS + "</body></html>"

(ROOT / "style.css").write_text(CSS, encoding="utf-8")
(ROOT / "index.html").write_text(index(), encoding="utf-8")
(ROOT / "work").mkdir(exist_ok=True)
for i, w in enumerate(WORK):
    (ROOT / "work" / f'{w["slug"]}.html').write_text(case(i, w), encoding="utf-8")
# guard: no em dashes anywhere in output
for p in [ROOT / "index.html", *(ROOT / "work").glob("*.html")]:
    assert "\u2014" not in p.read_text(encoding="utf-8"), p
print("built", 1 + len(WORK), "pages")

# ---- unlisted spec pages (one per application), linked only from applications ----
SPECS = [
 dict(slug="kai", co="k-ID", title="Kai in 20 seconds",
  intro="A spec ad for Kai's first campaign. The moment that makes it click: the same game, three players, and the features switching on their own. Every claim and feature state comes from Kai's own page.",
  body='<video src="media/kai-spec.mp4" controls playsinline preload="metadata" style="max-height:86vh;display:block;margin:0 auto;background:#111"></video>'),
 dict(slug="forgepoint", co="Forgepoint", title="Your pricing lives in RE: RE: FW: pricing?",
  intro="A spec LinkedIn carousel for job shops. It opens on a line any estimator will recognise, then lets Frank answer it. Every claim is from forgepoint.ai.",
  body='<div style="display:grid;grid-template-columns:repeat(3,1fr);gap:16px">' + "".join(f'<img src="media/fp-slide-{i}.jpg" style="width:100%">' for i in range(1,7)) + '</div><p style="margin-top:20px"><a href="media/forgepoint-spec-carousel.pdf">Download as a LinkedIn PDF carousel</a></p>'),
 dict(slug="thera", co="Thera", title="Your best line is halfway down the page.",
  intro="A spec homepage rewrite and a repeatable short-form format, from Thera's own site as of December 20, 2026.",
  body='<img src="media/thera-spec.png" style="width:100%;max-width:816px;display:block;background:#fff"><p style="margin-top:20px"><a href="media/thera-spec.pdf">Download the PDF</a></p>'),
]
import json as _json
for f in sorted((ROOT / "spec" / "specs").glob("*.json")):
    j = _json.loads(f.read_text(encoding="utf-8")); n = len(j["slides"])
    SPECS.append(dict(slug=j["slug"], co=j["co"], title=j["title"], intro=j["intro"],
      body='<div style="display:grid;grid-template-columns:repeat(auto-fill,minmax(260px,1fr));gap:16px">' + "".join(f'<img src="media/{j["slug"]}-{i}.jpg" style="width:100%" alt="Slide {i}">' for i in range(1, n + 1)) + f'</div><p style="margin-top:20px"><a href="media/{j["slug"]}-carousel.pdf">Download as a PDF carousel</a> &nbsp; <a href="{j["source"]}" target="_blank" rel="noopener">Source: {e(j["source"])}</a></p>'))
for sp in SPECS:
    for k in ("title", "intro"): assert "\u2014" not in sp[k], sp["slug"]
    s = f'<!DOCTYPE html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><meta name="robots" content="noindex"><title>{e(sp["title"])} / spec for {e(sp["co"])}</title>{FONTS}<link rel="stylesheet" href="../style.css"></head><body>'
    s += f'<div class="top"><a href="../index.html" style="margin:0">{NAME}</a><span><a href="../index.html#work">Portfolio</a><a href="../index.html#contact">Contact</a></span></div>'
    s += f'<section class="case-hero"><div class="label">Spec for {e(sp["co"])} &nbsp; December 2026</div><h1 style="font-size:clamp(44px,6vw,88px)">{e(sp["title"])}</h1><p class="lede">{e(sp["intro"])}</p></section>'
    s += f'<section class="media" style="display:block">{sp["body"]}</section>'
    s += f'<section class="block"><div class="label">Note</div><div class="body">Spec work by me. Not made for, commissioned or approved by {e(sp["co"])}. Made to show how I would approach the role.</div></section>'
    s += '</body></html>'
    (ROOT / "spec" / f'{sp["slug"]}.html').write_text(s, encoding="utf-8")
print("spec pages", len(SPECS))
