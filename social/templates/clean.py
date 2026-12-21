#!/usr/bin/env python3
"""Clean STACK post: solid colour background, logo badge, 'them vs STACK' comparison.

Usage:  python3 clean.py spec.json out.png
Spec keys:
  bg        solid background colour, e.g. "#0092CA" (text colour is picked automatically)
  eyebrow   small pill above the headline, e.g. "Notebook vs STACK"
  headline  list of lines
  them      {"label": "Notebook", "items": [...]}   shown with crosses
  us        {"label": "STACK", "items": [...]}      shown with ticks
  screenshot  optional path (relative to social/) to a real app screenshot
  qr        optional URL for the QR code
  cta       big call-to-action line; cta_sub optional small line under it
Checks overflow and that the QR scans, like render.py.
"""
import json, sys, pathlib, base64
from playwright.sync_api import sync_playwright
from render import data_uri, qr_png, e, lines, BRAND, HERE, W, H


def ink_for(bg):
    h = bg.lstrip("#"); r, g, b = (int(h[i:i + 2], 16) for i in (0, 2, 4))
    return "#14161B" if (0.299 * r + 0.587 * g + 0.114 * b) > 165 else "#FFFFFF"


def clean_html(s):
    bg = s.get("bg", "#0092CA"); ink = ink_for(bg); dark = ink != "#FFFFFF"
    logo = data_uri((BRAND / "stack-logo.png").read_bytes())
    head = "<br>".join(e(l) for l in lines(s["headline"]))
    them, us = s["them"], s["us"]
    li = lambda items, mark: "".join(f'<li><i>{mark}</i><span>{e(x)}</span></li>' for x in items)
    shot = ""
    if s.get("screenshot"):
        p = (HERE.parent / s["screenshot"]).resolve()
        shot = f'<div class="phone"><img src="data:image/png;base64,{base64.b64encode(p.read_bytes()).decode()}"></div>'
    qr = f'<div class="qr"><img src="{data_uri(qr_png(s["qr"]))}"></div>' if s.get("qr") else ""
    cmp_cls = "cmp stack" if shot else "cmp"
    return f"""<!DOCTYPE html><html><head><meta charset="utf-8"><style>
*{{box-sizing:border-box;margin:0;padding:0}}
body{{width:{W}px;height:{H}px;overflow:hidden;font-family:'DM Sans','Poppins',sans-serif;background:{bg};color:{ink}}}
.wrap{{position:relative;height:100%;padding:64px 72px 60px;display:flex;flex-direction:column}}
.top{{display:flex;align-items:center;gap:22px}}
.badge{{flex:none;width:132px;height:132px;border-radius:34px;background:#2E313A url({logo}) center/150% no-repeat;box-shadow:0 10px 30px rgba(0,0,0,.18)}}
.pill{{font-family:'Poppins';font-weight:800;font-size:26px;letter-spacing:3px;text-transform:uppercase;padding:12px 26px;border-radius:40px;
  border:3px solid {ink};}}
h1{{font-family:'Anton';font-weight:400;font-size:{s.get('headline_size',120)}px;line-height:1;text-transform:uppercase;margin-top:44px;letter-spacing:.5px}}
.mid{{display:flex;gap:28px;margin:auto 0;padding:40px 0;align-items:center}}
.cmp{{flex:1;display:grid;grid-template-columns:1fr 1fr;gap:22px}}
.cmp.stack{{grid-template-columns:1fr}}
.card{{border-radius:30px;padding:32px 30px 34px}}
.them{{background:{'rgba(20,22,27,.08)' if dark else 'rgba(0,0,0,.18)'}}}
.us{{background:#fff;color:#14161B;box-shadow:0 16px 40px rgba(0,0,0,.16)}}
.card h3{{font-family:'Poppins';font-weight:800;font-size:28px;letter-spacing:2px;text-transform:uppercase;margin-bottom:16px}}
.them h3{{opacity:.75}}
.us h3{{color:{'#0092CA' if dark else bg}}}
ul{{list-style:none;display:flex;flex-direction:column;gap:14px}}
li{{display:flex;gap:14px;align-items:flex-start;font-weight:700;font-size:{s.get('item_size',34)}px;line-height:1.2}}
li i{{flex:none;font-style:normal;width:38px;height:38px;border-radius:50%;display:flex;align-items:center;justify-content:center;font-size:22px;font-weight:900;margin-top:-1px}}
.them li{{opacity:.85}}.them li i{{background:{'rgba(20,22,27,.15)' if dark else 'rgba(255,255,255,.22)'}}}
.us li i{{background:{'#0092CA' if dark else bg};color:#fff}}
.phone{{flex:none;width:{s.get('phone_width',300)}px;border-radius:40px;border:11px solid #0B0D11;background:#0B0D11;overflow:hidden;box-shadow:0 24px 60px rgba(0,0,0,.3);align-self:flex-start}}
.phone img{{display:block;width:100%;border-radius:30px}}
.foot{{display:flex;align-items:center;gap:30px}}
.qr img{{display:block;width:190px;height:190px;background:#fff;border-radius:22px;padding:12px}}
.ctxt b{{display:block;font-family:'Anton';font-weight:400;font-size:{s.get('cta_size',54)}px;line-height:1.05;text-transform:uppercase}}
.ctxt span{{display:block;margin-top:10px;font-weight:700;font-size:26px;opacity:.85}}
</style></head><body><div class="wrap">
<div class="top"><div class="badge"></div>{f'<div class="pill">{e(s["eyebrow"])}</div>' if s.get("eyebrow") else ''}</div>
<h1>{head}</h1>
<div class="mid">{shot}<div class="{cmp_cls}">
 <div class="card them"><h3>{e(them['label'])}</h3><ul>{li(them['items'], '✗')}</ul></div>
 <div class="card us"><h3>{e(us.get('label','STACK'))}</h3><ul>{li(us['items'], '✓')}</ul></div>
</div></div>
<div class="foot">{qr}<div class="ctxt"><b>{'<br>'.join(e(x) for x in lines(s.get('cta','')))}</b>{f'<span>{e(s["cta_sub"])}</span>' if s.get('cta_sub') else ''}</div></div>
</div></body></html>"""


def render(spec_path, out_path):
    s = json.loads(pathlib.Path(spec_path).read_text())
    page = clean_html(s)
    pathlib.Path(out_path).with_suffix(".html").write_text(page)
    with sync_playwright() as p:
        b = p.chromium.launch(executable_path="/usr/bin/google-chrome")
        pg = b.new_page(viewport={"width": W, "height": H})
        pg.set_content(page); pg.wait_for_timeout(300)
        # the footer sits at the bottom; content above it must not run into it
        mid = pg.evaluate("Math.max(...[...document.querySelectorAll('.mid > *')].map(el=>el.getBoundingClientRect().bottom))")
        foot = pg.evaluate("document.querySelector('.foot').getBoundingClientRect().top")
        right = pg.evaluate("Math.max(...[...document.querySelectorAll('.wrap *')].map(el=>el.getBoundingClientRect().right))")
        pg.screenshot(path=out_path); b.close()
    ok = mid <= foot - 24 and right <= W - 40
    print(f"comparison bottom {mid:.0f}px, footer top {foot:.0f}px, rightmost {right:.0f}px -> {'OK' if ok else 'OVERFLOW: shorten text or reduce sizes'}")
    if s.get("qr"):
        import zxingcpp
        from PIL import Image
        found = [r.text for r in zxingcpp.read_barcodes(Image.open(out_path))]
        print("QR scans:", found, "OK" if s["qr"] in found else "FAIL")
        ok = ok and s["qr"] in found
    return ok


if __name__ == "__main__":
    sys.exit(0 if render(sys.argv[1], sys.argv[2]) else 1)
