"""Turn Pencil HTML exports into scene fragments, add extra chat messages, write measure pages."""
import re, json, os

SRC = "/mnt/user-data/uploads/Product Roadmap/Claude outputs/noice-live-demo/pencil-export/html"
OUT = "/home/claude/build"

def block(s, pid):
    """Return (start, end) of the <div> carrying data-pencil-id=pid."""
    i = s.find(f'data-pencil-id="{pid}"')
    a = s.rfind("<div", 0, i)
    depth = 0
    for m in re.finditer(r"<div\b|</div>", s[a:]):
        depth += -1 if m.group() == "</div>" else 1
        if depth == 0:
            return a, a + m.end()
    raise ValueError(pid)

AV = {"P": "#F2A7C3", "K": "#9CC9F5", "M": "#B7E4A8", "Y": "#F7C873", "R": "#E9A6F2",
      "D": "#A6E9E0", "T": "#F5B38E", "A": "#FFD60A", "N": "#C9B6F5", "F": "#9CF5C2"}

def msg(mid, name, text, badge=None, me=False):
    ini = name[0]
    col = "#FFD60A" if me else AV.get(ini, "#D9CA94")
    b = ""
    if badge:
        b = (f'<div style="background:#2E2A12;border-radius:4px;padding:1px 6px;'
             f'font:600 10px \'Readex Pro\',sans-serif;color:#FFD60A">{badge}</div>')
    return f'''<div id="{mid}" class="xmsg" style="display:flex;flex-direction:row;gap:10px;align-items:flex-start;width:100%;flex-shrink:0">
  <div style="width:28px;height:28px;border-radius:14px;background:{col};display:flex;align-items:center;justify-content:center;flex-shrink:0;font:600 11px 'Readex Pro',sans-serif;color:#252525">{ini}</div>
  <div style="display:flex;flex-direction:column;gap:4px;flex:1 1 0">
    <div style="display:flex;gap:6px;align-items:center"><div style="font:600 11px 'Readex Pro',sans-serif;color:{col};white-space:nowrap">{name}</div>{b}</div>
    <div style="font:400 12px/17px 'Readex Pro',sans-serif;color:#E8E8E8;width:100%">{text}</div>
  </div>
</div>'''

SCENES = {
    "s1": dict(file="lC2bw", frame="lC2bw", ad="AQCHV", msgs="JyQP7", extras=[
        ("Kevin", "Nonton bareng keluarga dari Surabaya 🙌"),
        ("Laras", "Makassar hadir! 🔥"),
        ("Putri", "Dari Jogja ikut nonton, merinding 😭"),
        ("Yoga", "Balikpapan standby dari tadi!"),
    ], measure=["VbiWZ", "SkmZl", "eSw2H", "eb4Uf", "v3Ic0W", "JyQP7", "n72NX", "Y8KUHI", "AMP30", "F5WrQ"]),
    "s2": dict(file="oldlT", frame="oldlT", ad="sCtoB", msgs="HseG1", extras=[
        ("Rani", "Encore! Encore! 👏"),
        ("Dimas", "Yang baru gabung, buka aja kontennya. Nggak nyesel!"),
    ], measure=["x6bwQ", "CKE30", "ixg2a", "zr4P3", "cziAu", "S6ozqv", "RZuLt", "qkNmN", "L7iLW", "NuHwm", "a2SqH", "HseG1"]),
    "s3": dict(file="IQdP5", frame="IQdP5", ad=None, msgs=None, extras=[],
               measure=["y89As", "uvQXy", "TnQuU", "yig6y", "kOKvm"]),
    "s6": dict(file="ruJEc", frame="ruJEc", ad="cXPL9", msgs=None, extras=[],
               measure=["Ns5fg", "JIQ1z", "oFVNn", "FrFLV", "aYUIv", "zBaxK", "NEHdI"]),
    "s8": dict(file="BKO2d", frame="BKO2d", ad="KBaUN", msgs=None, extras=[], measure=["v70j6", "w5Oey"]),
    "s9": dict(file="RMdOs", frame="RMdOs", ad="f6f6sX", msgs=None, extras=[], measure=["jiAEI", "jWpUZ", "X0UiEQ"]),
    "m1": dict(file="TlKQC", frame="TlKQC", ad="UEsgu", msgs=None, extras=[], measure=["ILaso", "OlbrG", "qTINa"]),
    "s7e": dict(file="Q7cMS", frame="Q7cMS", ad="KEppC", msgs=None, extras=[], measure=["NQi5y", "GuC4B", "xZfrH"]),
    "s4": dict(file="pkJ5W", frame="pkJ5W", ad=None, msgs="bcnj5", extras=[
        ("Andra", "Akhirnya bisa ikut chat! Halo Nara 👋", None, True),
        ("Nadia Putri", "Halo Andra, selamat menikmati konsernya! 🎉", "Moderator"),
        ("Fajar", "Pas banget, habis ini lagu hits-nya 🔥"),
    ], measure=["BQJ8X", "WAERi", "FlQox", "bcnj5", "SSeHr", "XybTE", "Q66RQ", "dcfFB", "JYSxZ", "UceS0"]),
}

FONT = """@font-face{font-family:'Readex Pro';src:url('assets/fonts/readex-pro.woff2') format('woff2');font-weight:160 700;}
@font-face{font-family:'Inter';src:url('assets/fonts/inter.woff2') format('woff2');font-weight:100 900;}"""

meta = {}
for sid, c in SCENES.items():
    s = open(f"{SRC}/{c['file']}.html").read()
    # find ad id for s3/s4 automatically
    if c["ad"] is None:
        m = re.search(r'data-pencil-id="(\w+)"\s+data-pencil-name="Advertisement', s)
        c["ad"] = m.group(1) if m else None
    a, e = block(s, c["frame"])
    frag = s[a:e]
    frag = frag.replace("<div", f'<div id="{sid}-screen"', 1)
    frag = frag.replace("url('images/", "url('assets/").replace("[tanggal] pukul [waktu]", "27 Februari 2027 pukul 19.00 WIB").replace("box-sizing: content-box", "box-sizing: border-box")
    if c["msgs"]:
        ma, me_ = block(frag, c["msgs"])
        inner = frag[ma:me_]
        open_end = inner.find(">") + 1
        extras = "\n".join(
            msg(f"{sid}-x{i}", *ex) for i, ex in enumerate(c["extras"]))
        fillers = "\n".join(msg(f"{sid}-f{i}", n, t) for i, (n, t) in enumerate([
            ("Tasya", "Udah standby dari sore 😆"), ("Rangga", "Semoga ada lagu lama juga"),
            ("Kirana", "Lighting panggungnya cakep"), ("Bima", "Salam dari Medan!")]))
        new = (inner[:open_end] + f'<div id="{sid}-chatlist" style="display:flex;flex-direction:column;gap:18px;width:100%;flex-shrink:0">'
               + fillers + inner[open_end:-6] + extras + "</div></div>")
        frag = frag[:ma] + new + frag[me_:]
    css = f"""#{sid}-screen{{position:absolute;left:0;top:0;}}
#{sid}-screen [data-pencil-id="{c['ad']}"]{{visibility:hidden}}"""
    if c["msgs"]:
        css += f"""\n#{sid}-screen [data-pencil-id="{c['msgs']}"]{{overflow:hidden!important;justify-content:flex-end!important;min-height:0!important}}"""
    open(f"{OUT}/{sid}.frag.html", "w").write(frag)
    open(f"{OUT}/{sid}.css", "w").write(css)
    page = f"""<!doctype html><html><head><meta charset="utf-8"><style>{FONT}\n*{{box-sizing:border-box}}body{{margin:0;background:#111}}{css}</style></head>
<body><div style="position:relative;width:1280px">{frag}</div></body></html>"""
    open(f"/home/claude/noice-live-demo/film/_measure_{sid}.html", "w").write(page)
    meta[sid] = dict(measure=c["measure"], extras=[f"{sid}-x{i}" for i in range(len(c["extras"]))], ad=c["ad"], msgs=c["msgs"])
json.dump(meta, open(f"{OUT}/meta.json", "w"), indent=1)
open(f"{OUT}/font.css", "w").write(FONT)
print(json.dumps(meta))
