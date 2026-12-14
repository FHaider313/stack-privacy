#!/usr/bin/env python3
"""TikTok versions of the render.py posts: 1080x1920 slides, plus an optional MP4.

Usage:  python3 tiktok.py spec.json out_dir
Spec:   {"brand": "stack"|"sqe", "name": "slug", "slides": [<render.py slide spec without brand>, ...],
         "video": {"seconds": [2.5, 3, ...], "fade": 0.3}}   # omit "video" for a photo carousel
Reuses render.py's templates, so the brands look the same as on Instagram. Keeps content out of
TikTok's bottom overlay (caption and buttons), checks overflow and that every QR scans.
"""
import json, sys, pathlib, subprocess, tempfile, os
import render
from playwright.sync_api import sync_playwright

W, H = 1080, 1920
SAFE_BOTTOM = 1560          # TikTok's caption and buttons cover roughly the bottom 360px
render.W, render.H = W, H   # render.py's templates read these when they build the page

EXTRA = {
    "stack": ".wrap{padding:150px 80px 380px !important}.phone{box-shadow:0 0 0 4px #0092CA,0 30px 70px rgba(0,0,0,.55)}",
    "sqe": (".wrap{padding:120px 80px 380px !important}.foot{bottom:330px !important;font-size:18px !important}"
            ".pt b{font-size:40px !important}.pt p{font-size:30px !important;line-height:1.35}"
            ".b{font-size:28px !important}.covered{margin-top:48px !important}.row{margin-top:30px !important}.pill{font-size:25px !important;padding:8px 10px !important}.col h3{font-size:32px !important}.qr img{width:230px !important;height:230px !important}"),
}


def slide_html(brand, s):
    s = dict(s, brand=brand)
    page = {"stack": render.stack_html, "sqe": render.sqe_html}[brand](s)
    return page.replace("</style>", EXTRA[brand] + "</style>", 1)


def main(spec_path, out_dir):
    spec = json.loads(pathlib.Path(spec_path).read_text())
    brand, name = spec["brand"], spec["name"]
    out = pathlib.Path(out_dir); out.mkdir(parents=True, exist_ok=True)
    pngs, ok = [], True
    with sync_playwright() as p:
        b = p.chromium.launch(executable_path="/usr/bin/google-chrome")
        pg = b.new_page(viewport={"width": W, "height": H})
        for i, s in enumerate(spec["slides"], 1):
            f = out / f"{name}-{i:02d}.png"
            pg.set_content(slide_html(brand, s)); pg.wait_for_timeout(300)
            bottom = pg.evaluate("Math.max(...[...document.querySelectorAll('.wrap > *')].map(el=>el.getBoundingClientRect().bottom))")
            top = pg.evaluate("Math.min(...[...document.querySelectorAll('.wrap > *')].map(el=>el.getBoundingClientRect().top))")
            pg.screenshot(path=str(f))
            good = bottom <= SAFE_BOTTOM and top >= 0
            ok &= good
            msg = f"{f.name}: content {top:.0f}-{bottom:.0f}px (safe 0-{SAFE_BOTTOM}) {'OK' if good else 'OVERFLOW'}"
            if s.get("qr"):
                import zxingcpp
                from PIL import Image
                found = [r.text for r in zxingcpp.read_barcodes(Image.open(f))]
                q = s["qr"]["url"] in found
                ok &= q
                msg += f", QR {'OK' if q else 'FAIL'}"
            print(msg); pngs.append(f)
        b.close()
    v = spec.get("video")
    if v and ok:
        fade, parts = v.get("fade", 0.3), []
        with tempfile.TemporaryDirectory() as td:
            for f, sec in zip(pngs, v["seconds"]):
                part, tmp = pathlib.Path(td) / f"{f.stem}.mp4", pathlib.Path(td) / f"{f.stem}.part.mp4"
                vf = (f"format=yuv420p,loop=-1:1,trim=duration={sec},setpts=PTS-STARTPTS,"
                      f"fade=t=in:st=0:d={fade},fade=t=out:st={sec-fade}:d={fade}")
                subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-framerate", "30", "-i", str(f), "-vf", vf,
                                "-c:v", "libx264", "-crf", "18", "-preset", "veryfast", "-pix_fmt", "yuv420p",
                                "-r", "30", str(tmp)], check=True)
                os.rename(tmp, part); parts.append(part)
            lst = pathlib.Path(td) / "list.txt"
            lst.write_text("".join(f"file '{x}'\n" for x in parts))
            mp4 = out / f"{name}.mp4"
            subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-f", "concat", "-safe", "0", "-i", str(lst),
                            "-c", "copy", "-movflags", "+faststart", str(mp4)], check=True)
        print("video:", mp4, f"{sum(v['seconds']):.1f}s")
    return ok


if __name__ == "__main__":
    sys.exit(0 if main(sys.argv[1], sys.argv[2]) else 1)
