"""Builds a ~28 s 1920x1080 showreel from portfolio assets.
Run: python -I reel.py   -> ../assets/reel.mp4 and reel-poster.jpg"""
import pathlib, subprocess, imageio_ffmpeg
from playwright.sync_api import sync_playwright

HERE = pathlib.Path(__file__).parent
A = HERE.parent / "assets"
TMP = HERE / "tmp"; TMP.mkdir(exist_ok=True)
FF = imageio_ffmpeg.get_ffmpeg_exe()
FPS = 30

FONTS = '<link href="https://fonts.googleapis.com/css2?family=Instrument+Serif:ital@0;1&family=Inter+Tight:wght@400;500&family=JetBrains+Mono&display=swap" rel="stylesheet">'
BASE = "*{margin:0;padding:0;box-sizing:border-box}html,body{width:1920px;height:1080px;background:transparent;color:#eee;font-family:'Inter Tight'}.serif{font-family:'Instrument Serif'}i{color:#c9a15e}"

def label(n, title, line):
    return f'<div style="position:absolute;left:90px;bottom:80px;text-shadow:0 2px 30px rgba(0,0,0,.9)"><div style="font-size:22px;letter-spacing:.25em;color:#c9a15e">NO. {n}</div><div class="serif" style="font-size:96px;line-height:1">{title}</div><div style="font-size:30px;color:#ddd;margin-top:10px">{line}</div></div><div style="position:absolute;left:0;right:0;bottom:0;height:460px;background:linear-gradient(transparent,rgba(0,0,0,.75));z-index:-1"></div>'

CARDS = {
 "title": f'<div style="width:1920px;height:1080px;background:#050505;display:flex;flex-direction:column;justify-content:center;padding:0 140px"><div style="font-size:24px;letter-spacing:.3em;color:#888">ETHAN BEIRNE</div><div class="serif" style="font-size:150px;line-height:.95;margin-top:26px">I make hard things<br><i>make sense.</i></div></div>',
 "end": f'<div style="width:1920px;height:1080px;background:#050505;display:flex;flex-direction:column;justify-content:center;align-items:center;text-align:center"><div class="serif" style="font-size:120px">Ethan Beirne</div><div style="font-size:30px;color:#c9a15e;margin-top:24px;letter-spacing:.06em">ebeirne.github.io/portfolio</div><div style="font-size:22px;color:#888;margin-top:16px">Story, taste and the code to ship both.</div></div>',
 "edit": '<div style="width:1920px;height:1080px;background:#0a0a0a;display:flex;align-items:center;justify-content:center"><pre style="font-family:JetBrains Mono;font-size:34px;line-height:1.8;color:#ddd">python edit.py --screen rec.mp4 --voice vo.m4a\n\n  <span style="color:#c9a15e">transcribe</span>     word timings\n  <span style="color:#c9a15e">cut</span>            pauses over 0.18 s\n  <span style="color:#c9a15e">captions</span>       3 words at a time\n  <span style="color:#c9a15e">loudness</span>       -14 LUFS</pre></div>',
}
OVERLAYS = {
 "l1": label("01", "Camino", "Road money, made readable for a village with five minutes."),
 "l2": label("02", "Model Citizen", "Five looks in two days to find one voice."),
 "l3": label("03", "City Overlook", "A city at night, built and lit in Blender."),
 "l4": label("04", "Gainlist", "21 seconds, on the beat, ending on the real receipt."),
 "l5": label("05", "Nocturne", "How do you sell a scent through a screen?"),
 "l6": label("06", "edit.py", "The editor I wrote so a short takes minutes."),
}

def render():
    with sync_playwright() as p:
        b = p.chromium.launch(channel="chrome"); pg = b.new_page(viewport={"width":1920,"height":1080})
        for k, body in {**CARDS, **OVERLAYS}.items():
            pg.set_content(f"<html><head>{FONTS}<style>{BASE}</style></head><body>{body}</body></html>")
            pg.wait_for_timeout(900)
            pg.screenshot(path=str(TMP / f"{k}.png"), omit_background=k in OVERLAYS)
        b.close()

def run(args): subprocess.run([FF, "-y", "-loglevel", "error", *args], check=True)

def still(src, secs, out, ov=None, zoom=True):
    """Still image -> clip with a slow push, optional transparent overlay."""
    n = int(secs * FPS)
    z = f"zoompan=z='1+0.06*on/{n}':x='iw/2-(iw/zoom/2)':y='ih/2-(ih/zoom/2)':d={n}:s=1920x1080:fps={FPS}" if zoom else f"fps={FPS}"
    pre = "scale=2400:1350:force_original_aspect_ratio=increase,crop=2400:1350," if zoom else "scale=1920:1080:force_original_aspect_ratio=increase,crop=1920:1080,"
    if ov:
        run(["-loop","1","-t",str(secs),"-i",str(src),"-loop","1","-t",str(secs),"-i",str(TMP/f"{ov}.png"),
             "-filter_complex",f"[0]{pre}{z},format=yuv420p[b];[b][1]overlay=0:0,trim=duration={secs},format=yuv420p","-r",str(FPS),str(out)])
    else:
        run(["-loop","1","-t",str(secs),"-i",str(src),"-vf",f"{pre}{z},trim=duration={secs},format=yuv420p","-r",str(FPS),str(out)])

def build():
    render()
    clips = []
    def add(f): clips.append(f)
    still(TMP/"title.png", 2.6, TMP/"c00.mp4", zoom=False); add("c00.mp4")
    still(A/"camino.jpg", 3.2, TMP/"c01.mp4", "l1"); add("c01.mp4")
    still(A/"camino-bus.jpg", 1.6, TMP/"c02.mp4"); add("c02.mp4")
    for i, f in enumerate(["mc-v1.jpg", "mc-v3.jpg", "mc-v4.jpg"]):
        still(A/f, 0.7, TMP/f"c03{i}.mp4"); add(f"c03{i}.mp4")
    still(A/"mc-sheet.jpg", 2.4, TMP/"c04.mp4", "l2"); add("c04.mp4")
    still(A/"city-v9.jpg", 1.0, TMP/"c05.mp4"); add("c05.mp4")
    still(A/"city.jpg", 3.2, TMP/"c06.mp4", "l3"); add("c06.mp4")
    # Gainlist: real demo, vertical, centred on black, 6 s from 1.0 s
    run(["-ss","1.0","-t","6","-i",str(A/"gainlist-demo.mp4"),"-i",str(TMP/"l4.png"),"-filter_complex",
         f"[0]scale=-2:1080,pad=1920:1080:(ow-iw)/2+300:0:color=0x050505,fps={FPS},format=yuv420p[b];[b][1]overlay=-40:0,format=yuv420p","-an","-r",str(FPS),str(TMP/"c07.mp4")]); add("c07.mp4")
    still(A/"nocturne.jpg", 2.6, TMP/"c08.mp4", "l5"); add("c08.mp4")
    still(TMP/"edit.png", 2.4, TMP/"c09.mp4", "l6", zoom=False); add("c09.mp4")
    still(TMP/"end.png", 3.0, TMP/"c10.mp4", zoom=False); add("c10.mp4")
    (TMP/"list.txt").write_text("".join(f"file '{c}'\n" for c in clips))
    out = A/"reel.mp4"
    run(["-f","concat","-safe","0","-i",str(TMP/"list.txt"),"-c:v","libx264","-crf","22","-preset","slow","-pix_fmt","yuv420p","-movflags","+faststart",str(out)])
    run(["-ss","4","-i",str(out),"-frames:v","1",str(A/"reel-poster.jpg")])
    print("wrote", out)

if __name__ == "__main__":
    build()
