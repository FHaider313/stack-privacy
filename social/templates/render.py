#!/usr/bin/env python3
"""Render a branded Instagram post (1080x1440 PNG) from a JSON spec.

Usage:  python3 render.py spec.json out.png
Brands: "stack" (dark, blue accent) and "sqe" (bright, colourful).
Checks that nothing overflows the canvas and that any QR code scans.
"""
import html, json, sys, base64, pathlib, io
from playwright.sync_api import sync_playwright

HERE = pathlib.Path(__file__).resolve().parent
BRAND = HERE.parent / "brand"
W, H = 1080, 1440
e = html.escape


def data_uri(png_bytes):
    return "data:image/png;base64," + base64.b64encode(png_bytes).decode()


def qr_png(url):
    import qrcode
    q = qrcode.QRCode(border=1, box_size=12, error_correction=qrcode.constants.ERROR_CORRECT_M)
    q.add_data(url); q.make(fit=True)
    buf = io.BytesIO(); q.make_image(fill_color="black", back_color="white").save(buf, "PNG")
    return buf.getvalue()


def lines(txt_or_list):
    return txt_or_list if isinstance(txt_or_list, list) else [txt_or_list]


# ---------- STACK ----------
def stack_html(s):
    logo = data_uri((BRAND / "stack-logo.png").read_bytes())
    head = "<br>".join(e(l) for l in lines(s["headline"]))
    bullets = "".join(f'<li><span class="sl">/</span>{e(b)}</li>' for b in s.get("bullets", []))
    qr = ""
    if s.get("qr"):
        qr = f'<div class="qr"><img src="{data_uri(qr_png(s["qr"]["url"]))}"><span>{e(s["qr"].get("caption",""))}</span></div>'
    cta = s.get("cta", {})
    shot = ""
    if s.get("screenshot"):
        p = pathlib.Path(s["screenshot"])
        if not p.is_absolute():
            p = (HERE.parent / s["screenshot"]).resolve()
        mime = "image/jpeg" if p.suffix.lower() in (".jpg", ".jpeg") else "image/png"
        uri = f"data:{mime};base64," + base64.b64encode(p.read_bytes()).decode()
        shot = f'<div class="phone"><img src="{uri}"></div>'
    return f"""<!DOCTYPE html><html><head><meta charset="utf-8"><style>
*{{box-sizing:border-box;margin:0;padding:0}}
body{{width:{W}px;height:{H}px;overflow:hidden;font-family:'DM Sans','Poppins',sans-serif;background:#1C1F26;color:#fff}}
.phone{{flex:none;width:{s.get('phone_width',330)}px;border-radius:44px;border:12px solid #0B0D11;background:#0B0D11;box-shadow:0 0 0 3px #0092CA,0 30px 70px rgba(0,0,0,.55);overflow:hidden}}
.phone img{{display:block;width:100%;border-radius:32px}}
.post{{position:relative;width:{W}px;height:{H}px;overflow:hidden;
  background:radial-gradient(ellipse at 50% 22%,#2E313A 0,#2E313A 22%,#1A1D24 70%,#121419 100%)}}
.grid{{position:absolute;inset:0;background-image:linear-gradient(rgba(0,146,202,.07) 1px,transparent 1px),linear-gradient(90deg,rgba(0,146,202,.07) 1px,transparent 1px);background-size:54px 54px}}
.frame{{position:absolute;inset:22px;border:2px solid rgba(0,146,202,.55);border-radius:26px;box-shadow:inset 0 0 60px rgba(0,146,202,.12)}}
.bar{{position:absolute;left:22px;top:560px;width:10px;height:300px;background:repeating-linear-gradient(180deg,#0092CA 0 18px,transparent 18px 28px);opacity:.8}}
.wrap{{position:relative;height:100%;display:flex;flex-direction:column;align-items:center;justify-content:center;padding:30px 70px {'170px' if s.get('cta') else '40px'}}}
.logo{{width:{s.get('logo_size',430)}px;height:{s.get('logo_size',430)}px;background:url({logo}) center/128% no-repeat;
  -webkit-mask-image:radial-gradient(circle,#000 55%,transparent 71%);mask-image:radial-gradient(circle,#000 55%,transparent 71%)}}
h1{{font-family:'Anton';font-weight:400;font-size:{s.get('headline_size',104)}px;line-height:1;text-align:center;text-transform:uppercase;margin-top:6px;letter-spacing:1px}}
.acc{{font-family:'Anton';font-size:{s.get('accent_size',58)}px;color:#0092CA;text-transform:uppercase;margin-top:10px;text-align:center}}
.mid{{display:flex;gap:34px;align-items:center;margin-top:34px;width:100%;justify-content:center}}
ul{{list-style:none;border:2px solid rgba(0,146,202,.5);border-radius:22px;padding:14px 40px;background:rgba(12,14,18,.55);min-width:560px}}
li{{font-weight:700;font-size:38px;padding:16px 0;border-bottom:2px solid rgba(0,146,202,.35);display:flex;align-items:center;gap:26px}}
li:last-child{{border-bottom:none}}
.sl{{color:#0092CA;font-weight:900;font-size:40px;font-style:italic}}
.qr{{display:flex;flex-direction:column;align-items:center;gap:12px}}
.qr img{{width:230px;height:230px;border-radius:16px;background:#fff;padding:10px;border:3px solid #0092CA}}
.qr span{{font-weight:700;font-size:24px;color:#fff}}
.side{{display:flex;flex-direction:column;align-items:stretch;gap:26px}}
.side .qr{{flex-direction:row;gap:22px;border:2px solid rgba(0,146,202,.5);border-radius:22px;padding:18px 24px;background:rgba(12,14,18,.55)}}
.side .qr img{{width:190px;height:190px}}
.side .qr span{{font-size:32px;line-height:1.2;max-width:290px}}
.cta{{position:absolute;left:44px;right:44px;bottom:44px;border:2px solid rgba(0,146,202,.7);border-radius:22px;padding:26px 30px;text-align:center;
  font-family:'Anton';font-size:{s.get('cta_size',44)}px;background:rgba(12,14,18,.7)}}
.cta b{{color:#0092CA;font-weight:400}}
</style></head><body><div class="post"><div class="grid"></div><div class="frame"></div><div class="bar"></div>
<div class="wrap"><div class="logo"></div><h1>{head}</h1>
{f'<div class="acc">{e(s["accent"])}</div>' if s.get("accent") else ''}
<div class="mid">{shot}{(f'<div class="side">' + (f'<ul>{bullets}</ul>' if bullets else '') + qr + '</div>') if (shot and qr) else ((f'<ul>{bullets}</ul>' if bullets else '') + qr)}</div></div>
{f'<div class="cta">{e(cta.get("left",""))} <b>{e(cta.get("highlight",""))}</b></div>' if cta else ''}
</div></body></html>"""


# ---------- SQE ----------
SQE_SUBJECTS = {
    "FLK1": ["Business Law & Practice", "Dispute Resolution", "Contract", "Tort",
             "Legal System of England & Wales", "Constitutional, Administrative & EU Law", "Legal Services"],
    "FLK2": ["Property Practice", "Land Law", "Wills & Administration of Estates", "Trusts",
             "Criminal Law & Practice", "Solicitors Accounts"],
}


def sqe_html(s):
    hl = lines(s["headline"])
    head = "<br>".join(e(l) for l in hl[:-1]) + ("<br>" if len(hl) > 1 else "") + f'<span class="hl">{e(hl[-1])}</span>'
    body = ""
    block = s.get("block", "subjects")
    if block == "subjects":
        cols = ""
        for i, (k, items) in enumerate(SQE_SUBJECTS.items(), 1):
            pills = "".join(f'<span class="pill">{e(x)}</span>' for x in items)
            cols += f'<div class="col c{i}"><h3>{k}</h3>{pills}</div>'
        body = f'<div class="card covered"><div class="title">{e(s.get("block_title","WHAT\'S COVERED"))}</div><div class="cols">{cols}</div></div>'
    elif block == "points":
        st = s.get("start", 1) - 1  # number of the first point, for one-point carousel slides
        pts = "".join(f'<div class="pt"><div class="num n{((st+i)%3)+1}">{st+i+1}</div><div><b>{e(p["title"])}</b>{f"<p>{e(p.get("text",""))}</p>" if p.get("text") else ""}</div></div>'
                      for i, p in enumerate(s["points"]))
        body = f'<div class="card covered"><div class="title">{e(s.get("block_title",""))}</div><div class="pts">{pts}</div></div>'
    elif block == "question":
        q = s["question"]
        opts = "".join(f'<div class="opt"><div class="num n{(i%3)+1}">{"ABCDE"[i]}</div><span>{e(o)}</span></div>' for i, o in enumerate(q["options"]))
        body = (f'<div class="card covered"><div class="title">{e(s.get("block_title","Question of the week"))}</div>'
                f'<p class="scen">{e(q["scenario"])}</p><p class="ask">{e(q["ask"])}</p><div class="opts">{opts}</div></div>')
    ticks = "".join(f'<div class="b"><div class="tick t{(i%3)+1}">✓</div>{e(t)}</div>' for i, t in enumerate(s.get("ticks", [])))
    qr = s.get("qr")
    row = ""
    if ticks or qr:
        qr_html = f'<div class="card qr"><img src="{data_uri(qr_png(qr["url"]))}"><span>{e(qr.get("caption",""))}</span></div>' if qr else ""
        row = f'<div class="row{" solo" if not qr else ""}"><div class="card benefits">{ticks}</div>{qr_html}</div>'
    cta = s.get("cta")
    cta_html = ""
    if cta:
        cta_html = (f'<div class="cta"><span class="lp">{e(cta.get("label",""))}</span>'
                    f'{f"<span class=price>{e(cta["price"])}</span>" if cta.get("price") else ""}'
                    f'<span class="rest">{"<br>".join(e(x) for x in lines(cta.get("text","")))}</span>'
                    f'{f"<s>{e(cta["was"])}</s>" if cta.get("was") else ""}</div>')
    foot = s.get("footer", "by Furqan Haider · SQE is a trade mark of the SRA, used under licence. Not affiliated with the SRA or Kaplan.")
    return f"""<!DOCTYPE html><html><head><meta charset="utf-8"><style>
*{{box-sizing:border-box;margin:0;padding:0}}
body{{width:{W}px;height:{H}px;overflow:hidden;font-family:'DM Sans','Poppins',sans-serif}}
.post{{position:relative;width:{W}px;height:{H}px;overflow:hidden;background:linear-gradient(170deg,#FFF6E5 0%,#FFE3EC 55%,#E3F1FF 100%);color:#14213D}}
.glow{{position:absolute;border-radius:50%;filter:blur(90px);opacity:.45}}
.g1{{width:520px;height:520px;background:#FFBE0B;top:-140px;left:-160px}}.g2{{width:560px;height:560px;background:#3A86FF;top:380px;right:-220px}}.g3{{width:520px;height:420px;background:#FF5D8F;bottom:-180px;left:120px}}
.dots{{position:absolute;inset:0;background-image:radial-gradient(rgba(20,33,61,.14) 1.6px,transparent 1.6px);background-size:28px 28px;opacity:.5;-webkit-mask-image:linear-gradient(180deg,#000 0,transparent 45%)}}
.wrap{{position:relative;padding:30px 60px 52px;display:flex;flex-direction:column;align-items:center;justify-content:center;height:100%}}
.logo{{flex:none;width:184px;height:184px;border-radius:50%;background:#12294A;border:7px solid #F2B707;display:flex;flex-direction:column;align-items:center;justify-content:center;box-shadow:0 18px 50px rgba(0,0,0,.28),0 0 0 10px rgba(58,134,255,.18)}}
.logo b{{font-family:'Inter';font-weight:900;font-size:58px;color:#fff;letter-spacing:-2px;line-height:1}}
.logo i{{font-style:normal;font-family:'Inter';font-weight:800;font-size:17px;color:#F2B707;margin-top:6px}}
h1{{font-family:'Anton';font-weight:400;font-size:{s.get('headline_size',104)}px;line-height:.95;text-align:center;margin-top:22px;text-transform:uppercase;letter-spacing:1px}}
h1 .hl{{color:#3A86FF}}
.tag{{margin-top:12px;font-family:'Poppins';font-weight:700;font-size:34px;letter-spacing:7px;color:#FF3D7F;text-transform:uppercase;display:flex;align-items:center;gap:20px;text-align:center}}
.tag:before,.tag:after{{content:"";flex:none;width:60px;height:4px;border-radius:4px;background:#FF3D7F}}
.card{{width:100%;background:#fff;border-radius:34px;box-shadow:0 20px 50px rgba(20,33,61,.14)}}
.covered{{margin-top:34px;padding:46px 30px 20px;position:relative}}
.covered .title{{position:absolute;top:-24px;left:50%;transform:translateX(-50%);background:#14213D;color:#fff;font-family:'Poppins';font-weight:800;font-size:24px;letter-spacing:3px;padding:10px 30px;border-radius:40px;white-space:nowrap;text-transform:uppercase}}
.cols{{display:grid;grid-template-columns:1fr 1fr;gap:26px}}.col{{text-align:center}}
.col h3{{font-family:'Poppins';font-weight:800;font-size:26px;display:inline-block;padding:4px 22px;border-radius:30px;margin-bottom:10px;color:#fff}}
.c1 h3{{background:#3A86FF}}.c2 h3{{background:#FF5D8F}}
.pill{{display:block;font-weight:600;font-size:18.5px;padding:6px 10px;border-radius:12px;margin-bottom:7px;line-height:1.25}}
.c1 .pill{{background:#EAF2FF;border-left:6px solid #3A86FF}}.c2 .pill{{background:#FFEAF1;border-left:6px solid #FF5D8F}}
.pts{{display:flex;flex-direction:column;gap:22px;padding:8px 10px}}
.pt{{display:flex;gap:22px;align-items:flex-start}}.pt b{{display:block;font-family:'Poppins';font-weight:800;font-size:30px;line-height:1.15}}.pt p{{font-size:23px;font-weight:500;margin-top:4px;line-height:1.3;opacity:.85}}
.num{{flex:none;width:58px;height:58px;border-radius:18px;color:#fff;font-family:'Anton';font-size:34px;display:flex;align-items:center;justify-content:center}}
.scen{{font-size:25px;font-weight:500;line-height:1.35;padding:0 14px}}.ask{{font-family:'Poppins';font-weight:800;font-size:28px;line-height:1.2;margin:16px 14px 14px}}
.opts{{display:flex;flex-direction:column;gap:12px;padding:0 10px 10px}}.opt{{display:flex;gap:18px;align-items:center;font-size:23px;font-weight:600;line-height:1.25}}.opt .num{{width:48px;height:48px;font-size:28px;border-radius:14px}}
.n1{{background:#3A86FF}}.n2{{background:#FF5D8F}}.n3{{background:#FFBE0B}}
.row{{margin-top:20px;display:grid;grid-template-columns:1.25fr 1fr;gap:22px;width:100%}}.row.solo{{grid-template-columns:1fr}}
.benefits{{padding:22px 26px;display:flex;flex-direction:column;justify-content:center;gap:18px}}
.b{{display:flex;align-items:center;gap:18px;font-weight:700;font-size:23px;line-height:1.2}}
.tick{{flex:none;width:48px;height:48px;border-radius:50%;display:flex;align-items:center;justify-content:center;color:#fff;font-size:26px;font-weight:900}}
.t1{{background:#3A86FF}}.t2{{background:#FF5D8F}}.t3{{background:#FFBE0B}}
.qr{{padding:16px;display:flex;flex-direction:column;align-items:center;justify-content:center}}
.qr img{{width:184px;height:184px;border-radius:14px;background:#fff;padding:8px}}
.qr span{{margin-top:12px;font-family:'Poppins';font-weight:800;font-size:22px;background:#E3F1FF;padding:6px 18px;border-radius:30px;text-align:center}}
.cta{{margin-top:20px;width:100%;background:#14213D;border-radius:30px;padding:8px 30px;display:flex;align-items:center;justify-content:center;gap:22px;color:#fff;box-shadow:0 14px 34px rgba(0,0,0,.22);min-height:100px}}
.cta .lp{{font-family:'Poppins';font-weight:800;font-size:28px;text-transform:uppercase;letter-spacing:1px}}
.cta .price{{font-family:'Anton';font-size:84px;line-height:1;color:#FFBE0B}}
.cta .rest{{font-family:'Poppins';font-weight:700;font-size:28px;line-height:1.15}}
.cta s{{font-family:'Poppins';font-weight:700;font-size:28px;opacity:.7;text-decoration-thickness:3px}}
.foot{{position:absolute;bottom:22px;left:0;right:0;text-align:center;font-size:16px;font-weight:600}}
</style></head><body><div class="post"><div class="glow g1"></div><div class="glow g2"></div><div class="glow g3"></div><div class="dots"></div>
<div class="wrap"><div class="logo"><b>SQE1</b><i>MADE SIMPLE</i></div>
<h1>{head}</h1>{f'<div class="tag">{e(s["tagline"])}</div>' if s.get("tagline") else ''}
{body}{row}{cta_html}</div><div class="foot">{e(foot)}</div></div></body></html>"""


def render(spec_path, out_path):
    s = json.loads(pathlib.Path(spec_path).read_text())
    page_html = {"stack": stack_html, "sqe": sqe_html}[s["brand"]](s)
    pathlib.Path(out_path).with_suffix(".html").write_text(page_html)
    with sync_playwright() as p:
        b = p.chromium.launch(executable_path="/usr/bin/google-chrome")
        pg = b.new_page(viewport={"width": W, "height": H})
        pg.set_content(page_html); pg.wait_for_timeout(300)
        # overflow check: lowest content edge must stay above the footer/CTA zone
        bottom = pg.evaluate("""Math.max(...[...document.querySelectorAll('.wrap > *')].map(el=>el.getBoundingClientRect().bottom))""")
        pg.screenshot(path=out_path); b.close()
    limit = 1395 if s["brand"] == "sqe" else (1440 - 150 if s.get("cta") else 1410)
    ok = bottom <= limit
    print(f"content bottom {bottom:.0f}px (limit {limit}) -> {'OK' if ok else 'OVERFLOW: shorten text or reduce sizes'}")
    if s.get("qr"):
        import zxingcpp
        from PIL import Image
        found = [r.text for r in zxingcpp.read_barcodes(Image.open(out_path))]
        print("QR scans:", found, "OK" if s["qr"]["url"] in found else "FAIL")
    return ok


if __name__ == "__main__":
    sys.exit(0 if render(sys.argv[1], sys.argv[2]) else 1)
