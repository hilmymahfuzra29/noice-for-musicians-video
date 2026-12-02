"""v9 — 'Noice for musicians' long cut (~2:13): warm white, real Gen on Track footage (muted), smooth transitions."""
import json, os, re, glob

B = "/home/claude/build"
F = "/home/claude/noice-live-demo/film9"
R = json.load(open(f"{B}/rects.json"))
Y, INK, BG = "#FAD810", "#121212", "#F7F6F2"
FONT = """@font-face{font-family:'Readex Pro';src:url('assets/fonts/readex-pro.woff2') format('woff2');font-weight:160 700;}
@font-face{font-family:'Inter';src:url('assets/fonts/inter.woff2') format('woff2');font-weight:100 900;}"""

def block(s, pid):
    i = s.find(f'data-pencil-id="{pid}"'); a = s.rfind("<div", 0, i); depth = 0
    for m in re.finditer(r"<div\b|</div>", s[a:]):
        depth += -1 if m.group() == "</div>" else 1
        if depth == 0: return s[a:a + m.end()]
def _ren(s):
    for a, b in [("NARA — LIVE IN CONCERT 2027", "SHEILA ON 7 — GEN ON TRACK"), ("Nara Live", "Gen on Track"), ("Nara", "Sheila on 7"),
                 ("assets/nara-concert-profile.png", "assets/still-42.jpg"), ("assets/generated-4.png", "assets/still-60.jpg")]:
        s = s.replace(a, b)
    return s
FR = {sid: _ren(open(f"{B}/{sid}.frag.html").read()) for sid in ["s1", "s2", "s3", "s4", "s8", "s9", "m1", "s7e"]}
CSSF = {sid: open(f"{B}/{sid}.css").read() for sid in FR}
def comp(rid, sid, pid, z, cx, cy):
    w, h = R[sid][pid][2], R[sid][pid][3]; W, H = w * z, h * z; L, T = cx - W / 2, cy - H / 2
    return (f'<div id="{rid}" class="rig" style="left:{L:.1f}px;top:{T:.1f}px;width:{W:.1f}px;height:{H:.1f}px">'
            f'<div class="cmp" style="width:{w}px;height:{h}px;zoom:{z}">{block(FR[sid], pid)}</div></div>'), (L, T, W, H)

LOCK = ('<svg viewBox="0 0 64 70" width="{w}" height="{h}"><g class="shackle"><path d="M20 34 V22 a12 12 0 0 1 24 0 V34" fill="none" stroke="{c}" stroke-width="6" stroke-linecap="round"/></g>'
        '<rect x="12" y="32" width="40" height="32" rx="7" fill="{c}"/><circle cx="32" cy="46" r="4.5" fill="{k}"/><rect x="29.8" y="47" width="4.4" height="9" rx="2.2" fill="{k}"/></svg>')
PLAY = '<svg width="{s}" height="{s}" viewBox="0 0 24 24"><path d="M7 4.5 L19.5 12 L7 19.5 Z" fill="{c}"/></svg>'
CURSOR = '<svg width="44" height="50" viewBox="0 0 34 38"><path d="M3 3 L3 29 L10 22 L15 33 L19.5 31 L14.5 20.5 L24.5 20.5 Z" fill="#FFFFFF" stroke="#000" stroke-width="2" stroke-linejoin="round"/></svg>'
LOGO = '<img src="assets/logo-noice.svg" alt="noice" style="height:{h}px;display:block">'

CSS = f"""
{FONT}
#root {{ position:absolute; inset:0; overflow:hidden; font-family:'Readex Pro',sans-serif; color:{INK}; }}
.in {{ position:absolute; inset:0; }}
.drift {{ position:absolute; inset:0; transform-origin:50% 60%; }}
.head {{ position:absolute; left:160px; top:70px; width:1600px; display:flex; flex-wrap:wrap; justify-content:center; gap:4px 22px; z-index:20; }}
.word {{ position:relative; display:inline-block; font:700 74px/1.12 'Readex Pro',sans-serif; letter-spacing:-0.025em; white-space:nowrap; }}
.word .ch {{ display:inline-block; }}
.word .hl {{ position:absolute; left:-8px; right:-8px; bottom:6px; height:36px; background:{Y}; border-radius:6px; z-index:-1; transform-origin:0 50%; transform:scaleX(0); }}
.rig {{ position:absolute; }}
.cmp {{ position:relative; }}
.cmp > div {{ position:relative !important; left:0 !important; top:0 !important; margin:0 !important; width:100% !important; height:100% !important; flex:none !important; }}
.card {{ position:absolute; border-radius:26px; overflow:hidden; background:#0d0d0d; box-shadow:0 40px 90px rgba(18,18,18,0.22), 0 6px 18px rgba(18,18,18,0.10); }}
.vid {{ position:absolute; left:0; top:0; width:100%; height:100%; object-fit:cover; }}
.pill {{ position:absolute; display:flex; align-items:center; gap:10px; border-radius:999px; font:700 24px 'Readex Pro',sans-serif; padding:8px 18px; }}
.live {{ background:#E5303A; color:#fff; }}
.cursor {{ position:absolute; left:0; top:0; width:44px; height:50px; transform-origin:4px 4px; opacity:0; z-index:60; }}
.ripple {{ position:absolute; left:0; top:0; width:90px; height:90px; border-radius:45px; border:4px solid {Y}; opacity:0; z-index:59; }}
.bub {{ display:flex; gap:12px; align-items:flex-start; padding:10px 4px; }}
.bub .av {{ width:34px; height:34px; border-radius:17px; flex-shrink:0; display:flex; align-items:center; justify-content:center; font:600 14px 'Readex Pro'; color:#222; }}
.bub .bn {{ font:600 15px 'Readex Pro'; margin-bottom:3px; }}
.bub .bx {{ font:400 18px/24px 'Readex Pro'; color:#EDEDED; }}
"""

JS = """
const tl = gsap.timeline({ paused: true });
const DUR = __DUR__;
__INTRO__
tl.fromTo("#__ID__-drift", { scale: 1 }, { scale: 1.035, duration: DUR, ease: "none" }, 0);
const headIn = (t) => {
  tl.fromTo("#__ID__-head .ch", { opacity: 0, y: 34, filter: "blur(8px)" }, { opacity: 1, y: 0, filter: "blur(0px)", duration: 0.55, ease: "power3.out", stagger: 0.014 }, t);
  tl.fromTo("#__ID__-head .hl", { scaleX: 0 }, { scaleX: 1, duration: 0.45, ease: "power3.inOut", stagger: 0.12 }, t + 0.45);
};
const pop = (sel, t, rot = -4, from = 0.85, y = 80, d = 0.8) => tl.fromTo(sel, { opacity: 0, scale: from, rotation: rot, y: y },
  { opacity: 1, scale: 1, rotation: 0, y: 0, duration: d, ease: "back.out(1.4)" }, t);
const click = (cur, rip, x, y, t) => {
  tl.to(cur, { scale: 0.82, duration: 0.08 }, t); tl.to(cur, { scale: 1, duration: 0.14 }, t + 0.08);
  tl.fromTo(rip, { x: x - 45, y: y - 45, scale: 0.2, opacity: 0.9 }, { scale: 1.5, opacity: 0, duration: 0.5, ease: "power2.out" }, t);
};
const press = (sel, t) => { tl.to(sel, { scale: 0.93, duration: 0.08 }, t); tl.to(sel, { scale: 1, duration: 0.3, ease: "back.out(3)" }, t + 0.08); };
const P = (scope, id) => document.querySelector(scope + " [data-pencil-id='" + id + "']");
const moveCur = (cur, x0, y0, x1, y1, t, d = 0.8) => tl.fromTo(cur, { x: x0, y: y0, opacity: 0 }, { x: x1, y: y1, opacity: 1, duration: d, ease: "power3.inOut" }, t);
"""
INTRO_STD = """tl.fromTo("#__ID__-in", { opacity: 0, x: 110, filter: "blur(10px)" }, { opacity: 1, x: 0, filter: "blur(0px)", duration: 0.75, ease: "power3.out" }, 0);
tl.to("#__ID__-in", { opacity: 0, x: -110, filter: "blur(10px)", duration: 0.5, ease: "power2.in" }, DUR - 0.5);"""

def head_html(sid, text, acc):
    out = []
    for i, w in enumerate(text.split(" ")):
        chars = "".join(f'<span class="ch">{c}</span>' for c in w)
        hl = '<span class="hl"></span>' if i in acc else ""
        out.append(f'<span class="word">{hl}{chars}</span>')
    return f'<div id="{sid}-head" class="head">{"".join(out)}</div>'

def video(vid, start, dur, mstart, track=0, extra_style=""):
    return (f'<video id="{vid}" class="clip vid" src="assets/got.mp4" data-start="{start}" data-duration="{dur}" '
            f'data-media-start="{mstart:.2f}" data-track-index="{track}" muted playsinline style="{extra_style}"></video>')

def cursor(sid):
    return f'<div id="{sid}-rip" class="ripple"></div><div id="{sid}-cur" class="cursor">{CURSOR}</div>'

def scene(sid, dur, head, stage, js, intro=INTRO_STD, bg=None, extra_css=""):
    hh = head_html(sid, *head) if head else ""
    bgdiv = f'<div id="{sid}-bg" style="position:absolute;inset:0;background:{bg}"></div>' if bg else ""
    body = JS.replace("__INTRO__", intro).replace("__ID__", sid).replace("__DUR__", str(dur))
    return f"""<template>
  <style>
{CSS}
{extra_css}
  </style>
  <div id="root" data-composition-id="{sid}" data-width="1920" data-height="1080" data-layout-allow-overflow data-layout-allow-overlap data-layout-allow-occlusion data-layout-allow-caption-zone>
    {bgdiv}
    <div id="{sid}-in" class="in">
      {hh}
      <div id="{sid}-drift" class="drift">
{stage}
      </div>
    </div>
  </div>
  <script>
{body}
{js}
{"headIn(0.25);" if head else ""}
window.__timelines["{sid}"] = tl;
  </script>
</template>
"""

# ------------------------------------------------------------------ scenes
SC = []   # (sid, dur, html-builder(abs_start))
def add(sid, dur, fn): SC.append((sid, dur, fn))
OFFSET = 6.0  # footage time = absolute video time + OFFSET (one continuous show)

PICK = {'s02': 8, 's03': 95, 's05': 60, 's06': 115, 's07': 35, 's09': 100, 's11': 75, 's18': 15, 's19': 110, 's20': 40}
def player(pid, x, y, w, h, abs0, dur, badge="live", extra="", mstart=None, vid_style=""):
    ms = PICK.get(pid[:3], abs0 + OFFSET) if mstart is None else mstart
    b = ""
    if badge == "live":
        b = (f'<div id="{pid}-badge" class="pill live" style="left:26px;top:24px"><span id="{pid}-dot" style="width:12px;height:12px;border-radius:6px;background:#fff;display:inline-block"></span>LIVE</div>'
             f'<div class="pill" style="left:136px;top:24px;background:rgba(0,0,0,0.55);color:#fff;font-weight:500;font-size:20px">1,3 rb menonton</div>')
    ctrl = (f'<div style="position:absolute;left:0;bottom:0;width:100%;height:120px;background:linear-gradient(180deg,rgba(0,0,0,0),rgba(0,0,0,0.75))"></div>'
            f'<div style="position:absolute;left:26px;right:26px;bottom:64px;height:5px;border-radius:3px;background:#E5303A"></div>'
            f'<div style="position:absolute;left:26px;bottom:20px;display:flex;gap:18px;align-items:center">'
            f'<div style="width:30px;height:30px;border-radius:8px;background:rgba(255,255,255,0.18)"></div><div style="width:30px;height:30px;border-radius:8px;background:rgba(255,255,255,0.18)"></div></div>'
            f'<div style="position:absolute;right:26px;bottom:20px;display:flex;gap:14px">' + "".join('<div style="width:30px;height:30px;border-radius:8px;background:rgba(255,255,255,0.18)"></div>' for _ in range(3)) + '</div>')
    return (f'<div id="{pid}" class="card" style="left:{x}px;top:{y}px;width:{w}px;height:{h}px">'
            f'{video(pid + "-v", 0, dur, ms, extra_style=vid_style)}{ctrl}{b}{extra}</div>')

# 01 intro logo
def s01(a):
    L = 150; Fz = round(1.0795 * L, 1); top = round(0.789 * L - 0.874 * Fz, 1)
    lock = (f'<div id="s01-lock" class="rig" style="left:0;top:0;width:1920px;height:1080px;display:flex;align-items:center;justify-content:center">'
            f'<div style="display:flex;align-items:flex-start"><div id="s01-logo">{LOGO.format(h=L)}</div>'
            f'<div id="s01-t" style="margin-left:{round(0.27 * Fz)}px;margin-top:{top}px;font:700 {Fz}px/1 \'Readex Pro\';letter-spacing:-0.02em;white-space:nowrap">'
            + "".join(f'<span class="ch" style="display:inline-block">{c if c != " " else "&nbsp;"}</span>' for c in "for musicians") +
            '</div></div></div>'
            f'<div id="s01-bar" class="rig" style="left:{960 - 30}px;top:760px;width:60px;height:10px;border-radius:5px;background:{Y}"></div>')
    js = """
tl.fromTo("#s01-logo", { opacity: 0, x: -40, filter: "blur(10px)" }, { opacity: 1, x: 0, filter: "blur(0px)", duration: 0.8, ease: "power3.out" }, 0.2);
tl.fromTo("#s01-t .ch", { opacity: 0, y: 50, filter: "blur(8px)" }, { opacity: 1, y: 0, filter: "blur(0px)", duration: 0.6, ease: "power3.out", stagger: 0.035 }, 0.55);
tl.fromTo("#s01-bar", { scaleX: 0, opacity: 1 }, { scaleX: 4, duration: 0.8, ease: "power3.inOut" }, 1.3);
"""
    intro = 'tl.to("#s01-in", { opacity: 0, y: -60, filter: "blur(10px)", duration: 0.5, ease: "power2.in" }, DUR - 0.5);'
    return lock, js, intro
add("s01", 4.0, s01)

# 02 the way fans watch is changing
def s02(a):
    st = player("s02-p", 280, 260, 1360, 765, a, 5.0, badge=None)
    js = 'pop("#s02-p", 0.35, -2, 0.92, 120, 1.0);'
    return st, js, None
add("s02", 5.0, s02)

# 03 at the venue / live online / on demand
def s03(a):
    W, H, gap = 520, 560, 40; x0 = (1920 - 3 * W - 2 * gap) / 2; y = 300
    p1 = (f'<div id="s03-a" class="card" style="left:{x0}px;top:{y}px;width:{W}px;height:{H}px">{video("s03-va", 0, 7.0, 139.5)}'
          f'<div class="pill" style="left:22px;bottom:22px;background:#fff;color:{INK}">📍 At the venue</div></div>')
    p2 = (f'<div id="s03-b" class="card" style="left:{x0 + W + gap}px;top:{y}px;width:{W}px;height:{H}px">{video("s03-vb", 0, 7.0, PICK["s03"])}'
          f'<div class="pill live" style="left:22px;top:22px">● LIVE</div><div class="pill" style="left:22px;bottom:22px;background:#fff;color:{INK}">Live online</div></div>')
    p3 = (f'<div id="s03-c" class="card" style="left:{x0 + 2 * (W + gap)}px;top:{y}px;width:{W}px;height:{H}px;background:url(\'assets/still-112.jpg\') center/cover">'
          f'<div class="pill" style="left:22px;top:22px;background:{Y};color:{INK}">↺ REPLAY</div>'
          f'<div style="position:absolute;left:22px;right:22px;bottom:84px;height:6px;border-radius:3px;background:rgba(255,255,255,0.3)"><div id="s03-bar" style="width:100%;height:6px;border-radius:3px;background:{Y};transform-origin:0 50%"></div></div>'
          f'<div class="pill" style="left:22px;bottom:22px;background:#fff;color:{INK}">On demand, later</div></div>')
    js = """
pop("#s03-a", 0.6, -5, 0.85, 120); pop("#s03-b", 1.6, 0, 0.85, 120); pop("#s03-c", 2.6, 5, 0.85, 120);
tl.fromTo("#s03-bar", { scaleX: 0.05 }, { scaleX: 0.55, duration: 3.5, ease: "power1.inOut" }, 3.0);
"""
    return p1 + p2 + p3, js, None
add("s03", 7.0, s03)

def section(sid, label, sub):
    def f(a):
        st = (f'<div id="{sid}-w" class="rig" style="left:0;top:0;width:1920px;height:1080px;display:flex;flex-direction:column;align-items:center;justify-content:center;gap:10px">'
              f'<div id="{sid}-sub" style="font:600 34px \'Readex Pro\';letter-spacing:0.18em;text-transform:uppercase;opacity:0.7">{sub}</div>'
              f'<div id="{sid}-t" style="font:700 230px/1 \'Readex Pro\';letter-spacing:-0.04em;white-space:nowrap">'
              + "".join(f'<span class="ch" style="display:inline-block">{c if c != " " else "&nbsp;"}</span>' for c in label) + '</div></div>'
              f'<div class="rig" style="left:80px;top:70px">{LOGO.format(h=56)}</div>')
        js = f"""
tl.fromTo("#{sid}-t .ch", {{ opacity: 0, y: 90, rotation: 6 }}, {{ opacity: 1, y: 0, rotation: 0, duration: 0.6, ease: "back.out(1.6)", stagger: 0.04 }}, 0.35);
tl.fromTo("#{sid}-sub", {{ opacity: 0, y: 20 }}, {{ opacity: 0.7, y: 0, duration: 0.4 }}, 0.3);
"""
        intro = f"""tl.fromTo("#{sid}-in", {{ clipPath: "inset(100% 0% 0% 0%)" }}, {{ clipPath: "inset(0% 0% 0% 0%)", duration: 0.55, ease: "power3.inOut" }}, 0);
tl.to("#{sid}-in", {{ clipPath: "inset(0% 0% 100% 0%)", duration: 0.5, ease: "power3.inOut" }}, DUR - 0.5);"""
        return st, js, intro
    return f

add("s04", 3.0, section("s04", "Live", "01 — Stream your show"))

# 05 go live
def s05(a):
    st = player("s05-p", 260, 250, 1400, 788, a, 7.0)
    js = 'pop("#s05-p", 0.3, 3, 0.9, 140, 1.0); tl.fromTo("#s05-p-dot", { opacity: 1 }, { opacity: 0.2, duration: 0.5, repeat: 12, yoyo: true }, 0.5);'
    return st, js, None
add("s05", 7.0, s05)

# 06 laptop or phone
def s06(a):
    chat = "".join(f'<div style="display:flex;gap:8px;align-items:center;margin-bottom:13px"><div style="width:16px;height:16px;border-radius:8px;background:{c}"></div><div style="height:8px;width:{w}px;border-radius:4px;background:#333"></div></div>'
                   for c, w in [("#9CC9F5", 120), ("#F5B38E", 90), ("#F2A7C3", 140), (Y, 100), ("#9CF5C2", 110), ("#C9B6F5", 80)])
    lap = (f'<div id="s06-lap" class="rig" style="left:150px;top:300px;width:1060px;height:640px">'
           f'<div style="position:absolute;left:60px;top:0;width:940px;height:590px;border-radius:22px;background:#161616;border:4px solid #2a2a2a;box-sizing:border-box;box-shadow:0 40px 90px rgba(18,18,18,0.25)">'
           f'<div style="position:absolute;left:16px;top:16px;width:690px;height:388px;border-radius:10px;overflow:hidden">{video("s06-v1", 0, 7.0, PICK["s06"])}'
           f'<div class="pill live" style="left:14px;top:12px;font-size:16px;padding:4px 12px">● LIVE</div></div>'
           f'<div style="position:absolute;left:16px;top:420px;color:#fff;font:700 22px \'Readex Pro\'">SHEILA ON 7 — GEN ON TRACK</div>'
           f'<div style="position:absolute;left:16px;top:456px;width:400px;height:10px;border-radius:5px;background:#2c2c2c"></div>'
           f'<div style="position:absolute;left:722px;top:16px;width:198px;height:554px;border-radius:10px;background:#0f0f0f;padding:16px;box-sizing:border-box"><div style="color:#fff;font:600 14px \'Readex Pro\';margin-bottom:16px">Live Chat</div>{chat}</div></div>'
           f'<div style="position:absolute;left:0;top:586px;width:1060px;height:30px;border-radius:0 0 28px 28px;background:linear-gradient(#cfcfcf,#9a9a9a)"></div></div>')
    ph = (f'<div id="s06-ph" class="rig" style="left:1300px;top:250px;width:380px;height:770px;border-radius:58px;background:#161616;border:12px solid #2a2a2a;box-sizing:border-box;overflow:hidden;box-shadow:0 40px 90px rgba(18,18,18,0.25)">'
          f'<div style="position:absolute;left:0;top:76px;width:356px;height:200px;overflow:hidden">{video("s06-v2", 0, 7.0, PICK["s06"])}'
          f'<div class="pill live" style="left:12px;top:10px;font-size:13px;padding:3px 10px">● LIVE</div></div>'
          f'<div style="position:absolute;left:124px;top:12px;width:108px;height:30px;border-radius:15px;background:#000"></div>'
          f'<div style="position:absolute;left:18px;top:296px;color:#fff;font:700 17px \'Readex Pro\'">SHEILA ON 7 — GEN ON TRACK</div>'
          f'<div style="position:absolute;left:18px;top:340px;width:320px">{chat}{chat}</div></div>')
    js = 'pop("#s06-lap", 0.4, -4, 0.85, 140, 0.9); pop("#s06-ph", 1.0, 6, 0.8, 160, 0.9); tl.to("#s06-ph", { y: -16, duration: 1.4, ease: "sine.inOut", yoyo: true, repeat: 2 }, 2.0);'
    return lap + ph, js, None
add("s06", 7.0, s06)

# 07 free preview
def s07(a):
    ov = (f'<div id="s07-badge" class="pill" style="right:26px;top:24px;background:rgba(20,20,20,0.88);color:#fff;font-weight:500">⏱ <span id="s07-cd">Preview tersisa 00:05</span></div>'
          f'<div id="s07-lock" style="position:absolute;inset:0;background:rgba(0,0,0,0.55);backdrop-filter:blur(14px);display:flex;flex-direction:column;align-items:center;justify-content:center;gap:18px;opacity:0">'
          f'<div id="s07-lk">{LOCK.format(w=70, h=77, c="#fff", k="#000")}</div>'
          f'<div style="color:#fff;font:700 44px \'Readex Pro\'">Waktu preview habis</div>'
          f'<div style="color:#ddd;font:400 24px \'Readex Pro\'">Buka konten untuk lanjut menonton.</div>'
          f'<div style="margin-top:8px;background:#fff;color:#111;font:700 24px \'Readex Pro\';padding:14px 34px;border-radius:999px">Buka Konten</div></div>')
    st = player("s07-p", 260, 250, 1400, 788, a, 6.0, extra=ov)
    js = """
pop("#s07-p", 0.3, -3, 0.9, 140, 1.0);
const cd = document.querySelector("#s07-cd"); const p7 = { t: 0 };
const r7 = (t) => { const s = Math.max(0, 5 - Math.floor(Math.max(0, t - 0.6) * 2.2)); cd.textContent = "Preview tersisa 00:0" + s; };
r7(0); tl.to(p7, { t: 6, duration: 6, ease: "none", onUpdate: () => r7(p7.t) }, 0);
tl.to("#s07-badge", { backgroundColor: "rgba(214,40,48,0.96)", duration: 0.15 }, 2.9);
tl.fromTo("#s07-lock", { opacity: 0 }, { opacity: 1, duration: 0.5, ease: "power2.out" }, 3.15);
tl.fromTo("#s07-lk", { scale: 1.8, opacity: 0 }, { scale: 1, opacity: 1, duration: 0.4, ease: "back.out(2)" }, 3.3);
tl.fromTo("#s07-lk .shackle", { y: -12 }, { y: 0, duration: 0.12, ease: "power4.in" }, 3.7);
"""
    return st, js, None
add("s07", 6.0, s07)

# 08 one tap to buy + pay their way
def s08(a):
    sheet, sb = comp("s08-sheet", "s2", "S6ozqv", 0.86, 600, 640)
    bx = sb[0] + (R["s2"]["RZuLt"][0] - R["s2"]["S6ozqv"][0] + R["s2"]["RZuLt"][2] / 2) * 0.86
    by = sb[1] + (R["s2"]["RZuLt"][1] - R["s2"]["S6ozqv"][1] + R["s2"]["RZuLt"][3] / 2) * 0.86
    tile = lambda inner, w=230, h=96: f'<div class="pt" style="width:{w}px;height:{h}px;background:#fff;border-radius:18px;display:flex;align-items:center;justify-content:center;box-shadow:0 10px 30px rgba(18,18,18,0.10)">{inner}</div>'
    img = lambda f, h=48: f'<img src="assets/pay/{f}" style="max-height:{h}px;max-width:180px">'
    row1 = tile(img("gopay.svg", 40)) + tile(img("qris.png", 46)) + tile(img("ovo.png", 66))
    row2 = tile('<div style="font:700 30px Inter,sans-serif;color:#EE4D2D;letter-spacing:-0.01em">ShopeePay</div>') + tile(img("visa.png", 34) + '<div style="width:16px"></div>' + img("mastercard.png", 52), 474)
    va = tile("".join(img(f, 30) + '<div style="width:14px"></div>' for f in ["bni.png", "bri.png", "mandiri.png", "permata.png", "cimb.png"]), 740, 96)
    panel = (f'<div id="s08-pay" class="rig" style="left:1080px;top:300px;width:740px">'
             f'<div style="font:700 30px \'Readex Pro\';margin-bottom:18px">Pay their way</div>'
             f'<div style="display:flex;gap:25px;margin-bottom:24px">{row1}</div>'
             f'<div style="display:flex;gap:25px;margin-bottom:24px">{row2}</div>'
             f'<div style="font:600 22px \'Readex Pro\';opacity:0.6;margin:6px 0 12px">Virtual Account</div>{va}</div>')
    js = f"""
tl.fromTo("#s08-sheet", {{ opacity: 0, y: 600, rotation: -4 }}, {{ opacity: 1, y: 0, rotation: 0, duration: 0.9, ease: "back.out(1.2)" }}, 0.3);
tl.fromTo("#s08-pay > div", {{ opacity: 0 }}, {{ opacity: 1, duration: 0.3 }}, 2.3);
tl.fromTo("#s08-pay .pt", {{ opacity: 0, y: 40, scale: 0.8 }}, {{ opacity: 1, y: 0, scale: 1, duration: 0.5, ease: "back.out(1.8)", stagger: 0.12 }}, 2.4);
moveCur("#s08-cur", 1500, 1080, {bx:.0f}, {by:.0f}, 5.2, 0.9);
click("#s08-cur", "#s08-rip", {bx + 4:.0f}, {by + 4:.0f}, 6.3);
press(P("#s08-stage", "RZuLt"), 6.3);
tl.to("#s08-cur", {{ opacity: 0, duration: 0.3 }}, 7.0);
"""
    return f'<div id="s08-stage">{sheet}</div>' + panel + cursor("s08"), js, None
add("s08", 8.0, s08)

# 09 chat together
AV = {"K": "#9CC9F5", "L": "#F5B38E", "P": "#F2A7C3", "B": "#F7C873", "D": "#A6E9E0", "R": "#E9A6F2", "A": Y, "N": "#C9B6F5", "F": "#9CF5C2", "T": "#F5B38E"}
def bub(i, name, text, me=False):
    col = Y if me else AV.get(name[0], "#ddd")
    return (f'<div id="s09-m{i}" class="bub"><div class="av" style="background:{col}">{name[0]}</div><div><div class="bn" style="color:{col}">{name}</div>'
            f'<div class="bx">{text}</div></div></div>')
def s09(a):
    pl = player("s09-p", 110, 260, 1140, 641, a, 10.0)
    msgs = [("Kevin", "Dari Surabaya, merinding dengernya 😭"), ("Laras", "Lagu ini bikin nostalgia SMA 🎸"), ("Putri", "Duta suaranya masih sama!!"),
            ("Bima", "Salam dari Medan 👋"), ("Dimas", "Encore! Encore!"), ("Andra", "Akhirnya bisa nonton live dari rumah 🙌", True), ("Tasya", "Sama! Nggak sempat ke venue 🥲")]
    lst = "".join(bub(i, *m) for i, m in enumerate(msgs))
    panel = (f'<div id="s09-chat" class="card" style="left:1290px;top:260px;width:520px;height:760px;background:#151515">'
             f'<div style="position:absolute;left:0;top:0;width:100%;height:70px;border-bottom:1px solid #2a2a2a;display:flex;align-items:center;padding:0 24px;box-sizing:border-box;color:#fff;font:600 22px \'Readex Pro\'">Live Chat</div>'
             f'<div style="position:absolute;left:24px;right:24px;top:80px;bottom:110px;overflow:hidden;display:flex;flex-direction:column;justify-content:flex-end"><div id="s09-list">{lst}</div></div>'
             f'<div style="position:absolute;left:20px;right:20px;bottom:24px;height:64px;border-radius:14px;background:#222;border:1px solid #333;display:flex;align-items:center;padding:0 18px;box-sizing:border-box">'
             f'<div id="s09-typed" style="flex:1;color:#888;font:400 20px \'Readex Pro\';white-space:nowrap;overflow:hidden">Tulis pesan...</div>'
             f'<div id="s09-send" style="background:#fff;color:#111;font:700 18px \'Readex Pro\';padding:8px 16px;border-radius:999px">Kirim</div></div></div>')
    js = """
pop("#s09-p", 0.3, -2, 0.9, 120, 0.9); pop("#s09-chat", 0.6, 3, 0.9, 120, 0.9);
const N = 7, H = [];
document.querySelectorAll("#s09-list .bub").forEach((e) => H.push(e.offsetHeight));
let acc = H.slice(2).reduce((s, h) => s + h, 0);
tl.set("#s09-list", { y: acc }, 0);
const times = [1.4, 2.4, 3.3, 4.2, 5.2, 7.2, 8.4];
for (let i = 2; i < N; i++) { acc -= H[i]; tl.to("#s09-list", { y: acc, duration: 0.4, ease: "power2.out" }, times[i]);
  tl.fromTo("#s09-m" + i, { opacity: 0, x: -20 }, { opacity: 1, x: 0, duration: 0.35 }, times[i] + 0.05); }
const ty = document.querySelector("#s09-typed"); const txt = Array.from("Akhirnya bisa nonton live dari rumah 🙌"); const p9 = { t: 0 };
const r9 = (t) => { if (t < 5.6 || t >= 7.15) { ty.textContent = "Tulis pesan..."; ty.style.color = "#888"; return; }
  const n = Math.max(0, Math.min(txt.length, Math.floor((t - 5.7) / 1.1 * txt.length))); ty.textContent = txt.slice(0, n).join("") + (Math.floor(t * 4) % 2 ? "|" : "\\u00a0"); ty.style.color = "#fff"; };
r9(0); tl.to(p9, { t: 10, duration: 10, ease: "none", onUpdate: () => r9(p9.t) }, 0);
press("#s09-send", 7.0);
"""
    return pl + panel, js, None
add("s09", 10.0, s09)

add("s10", 3.0, section("s10", "On demand", "02 — Watch it later"))

# 11 the show ends, the replay stays
def s11(a):
    ov = ('<div id="s11-end" style="position:absolute;inset:0;background:rgba(0,0,0,0.6);display:flex;flex-direction:column;align-items:center;justify-content:center;gap:10px;opacity:0">'
          '<div style="color:#fff;font:700 46px \'Readex Pro\'">Live telah berakhir</div><div style="color:#ccc;font:400 24px \'Readex Pro\'">Replay segera tersedia</div></div>'
          f'<div id="s11-rep" class="pill" style="left:26px;top:24px;background:{Y};color:{INK};opacity:0">↺ REPLAY</div>')
    pl = player("s11-p", 260, 250, 1400, 788, a, 7.0, extra=ov)
    cards = "".join(f'<div id="s11-c{i}" class="card" style="left:{x}px;top:640px;width:380px;height:214px;background:url(\'assets/{im}\') center/cover"><div class="pill" style="right:12px;bottom:12px;background:rgba(0,0,0,0.7);color:#fff;font-size:16px;padding:3px 10px">{d}</div></div>'
                    for i, (x, im, d) in enumerate([(770, "still-15.jpg", "45:20"), (1190, "still-95.jpg", "38:12"), (1610, "still-7.jpg", "51:03")]))
    shelf = f'<div id="s11-shelf" class="rig" style="left:330px;top:590px;font:700 30px \'Readex Pro\';opacity:0">Gen on Track — Episodes</div>'
    js = """
pop("#s11-p", 0.3, 0, 0.92, 120, 0.9);
tl.to("#s11-p-badge", { opacity: 0, duration: 0.2 }, 1.8);
tl.fromTo("#s11-end", { opacity: 0 }, { opacity: 1, duration: 0.4 }, 1.8);
tl.to("#s11-end", { opacity: 0, duration: 0.3 }, 3.2);
tl.fromTo("#s11-rep", { opacity: 0, scale: 0.6 }, { opacity: 1, scale: 1, duration: 0.35, ease: "back.out(2)" }, 3.3);
tl.to("#s11-p", { x: 70, y: 390, scale: 380 / 1400, transformOrigin: "0% 0%", duration: 1.0, ease: "power3.inOut" }, 3.4);
tl.fromTo("#s11-shelf", { opacity: 0, y: 20 }, { opacity: 1, y: 0, duration: 0.4 }, 4.1);
[0, 1, 2].forEach((i) => pop("#s11-c" + i, 4.2 + i * 0.15, 0, 0.8, 60, 0.6));
"""
    return pl + shelf + cards, js, None
add("s11", 7.0, s11)

# 12 catalog page (Catalog Revamp style) — missed it? watch it anytime
def s12(a):
    side_items = ["Beranda", "Genre", "Histori", "Konten Disukai", "Konten Dibeli", "Podcast", "Audioseries", "Radio", "Audiobook", "Kelas", "Playlist"]
    side = "".join(f'<div style="display:flex;gap:12px;align-items:center;padding:10px 14px;border-radius:10px;{"background:#232323;" if i == 0 else ""}color:#ddd;font:500 15px \'Readex Pro\'"><div style="width:18px;height:18px;border-radius:5px;background:#3a3a3a"></div>{t}</div>' for i, t in enumerate(side_items))
    def ecard(i, img, title, sub, price=None, preview=False, replay=False):
        top = (f'<div style="position:relative;width:100%;height:156px;border-radius:12px;overflow:hidden;background:url(\'assets/{img}\') center/cover">'
               + (f'<div style="position:absolute;left:10px;top:10px;background:{Y};color:#111;font:700 13px \'Readex Pro\';padding:3px 10px;border-radius:999px">↺ REPLAY</div>' if replay else "")
               + f'<div style="position:absolute;right:8px;bottom:8px;background:rgba(0,0,0,0.75);color:#fff;font:600 12px Inter;padding:2px 7px;border-radius:5px">{sub[0]}</div>'
               + '<div style="position:absolute;left:8px;bottom:8px;width:22px;height:22px;border-radius:6px;background:rgba(0,0,0,0.6);display:flex;align-items:center;justify-content:center">' + PLAY.format(s=14, c="#fff") + '</div></div>')
        banner = '<div style="background:#2a2a2a;color:#cfcfcf;font:500 12px \'Readex Pro\';padding:5px 10px;border-radius:0 0 8px 8px;margin-top:-4px">Tonton preview gratis</div>' if preview else ""
        pr = f'<div style="color:#fff;font:700 16px \'Readex Pro\';margin-top:6px">{price}</div>' if price else ""
        return (f'<div id="s12-e{i}" style="width:270px">{top}{banner}<div style="color:#fff;font:700 16px/21px \'Readex Pro\';margin-top:10px">{title}</div>'
                f'<div style="color:#9a9a9a;font:400 13px \'Readex Pro\';margin-top:4px">▶ {sub[1]}</div>{pr}</div>')
    grid = "".join([
        ecard(0, "still-60.jpg", "Sheila on 7 — Live Session (Replay)", ("15:56", "Baru saja"), "Rp 15.000", True, True),
        ecard(1, "still-15.jpg", "Eps. 10 — Live Session", ("45:20", "8 hari lalu"), "Rp 15.000", True),
        ecard(2, "still-95.jpg", "Eps. 9 — Live Session", ("38:12", "2 minggu lalu")),
        ecard(3, "still-7.jpg", "Eps. 8 — Live Session", ("51:03", "3 minggu lalu"), "Rp 15.000"),
    ])
    win = (f'<div id="s12-win" class="card" style="left:190px;top:250px;width:1540px;height:790px;background:#0e0e0e">'
           f'<div style="position:absolute;left:0;top:0;width:100%;height:44px;background:#1c1c1c;display:flex;align-items:center;gap:8px;padding-left:18px">'
           + "".join(f'<div style="width:12px;height:12px;border-radius:6px;background:{c}"></div>' for c in ["#ff5f57", "#febc2e", "#28c840"]) +
           f'<div style="margin-left:30px;width:420px;height:24px;border-radius:12px;background:#2b2b2b;color:#999;font:400 13px Inter;display:flex;align-items:center;padding-left:14px">noice.id/catalog/gen-on-track</div></div>'
           f'<div id="s12-page" style="position:absolute;left:0;top:44px;width:1540px;height:746px;overflow:hidden">'
           f'<div style="position:absolute;left:0;top:0;width:230px;height:100%;background:#121212;padding:18px 14px;box-sizing:border-box">'
           f'<div style="margin:0 0 18px 6px">{LOGO.format(h=26).replace("logo-noice.svg", "logo-noice-white.svg")}</div>{side}</div>'
           f'<div id="s12-main" style="position:absolute;left:260px;top:24px;width:1250px">'
           f'<div style="display:flex;gap:28px;align-items:center"><div style="width:150px;height:150px;border-radius:10px;background:url(\'assets/still-42.jpg\') center/cover"></div>'
           f'<div><div style="color:#fff;font:700 40px \'Readex Pro\'">GEN ON TRACK</div><div style="color:#aaa;font:400 15px \'Readex Pro\';margin:6px 0 14px">Live music sessions · Episodes</div>'
           f'<div style="display:flex;gap:10px"><div style="background:#fff;color:#111;font:700 15px \'Readex Pro\';padding:9px 18px;border-radius:999px">▶ Putar</div><div style="background:#2a2a2a;color:#fff;font:600 15px \'Readex Pro\';padding:9px 18px;border-radius:999px">Ikuti</div></div></div></div>'
           f'<div style="display:flex;gap:26px;margin:26px 0 12px;color:#fff;font:600 15px \'Readex Pro\'"><div style="border-bottom:2px solid #fff;padding-bottom:6px">Episode (11)</div><div style="color:#888">Detail</div></div>'
           f'<div style="display:inline-block;background:#232323;color:#ddd;font:500 13px \'Readex Pro\';padding:6px 12px;border-radius:8px;margin-bottom:18px">Terbaru ⇅</div>'
           f'<div style="display:flex;gap:22px">{grid}</div></div></div></div>')
    # cursor target: first card thumbnail center (page coords -> frame): main left 190+260, top 250+44+24 + header etc. approximate measured at runtime
    js = """
pop("#s12-win", 0.3, 0, 0.92, 140, 1.0);
pop("#s12-e0", 1.4, -6, 0.6, 40, 0.7);
tl.fromTo("#s12-e0", { boxShadow: "0 0 0 0px rgba(250,216,16,0)" }, { boxShadow: "0 0 0 6px rgba(250,216,16,1)", duration: 0.3 }, 2.0);
tl.to("#s12-head", { opacity: 0, y: -30, duration: 0.4, ease: "power2.in" }, 3.2);
tl.to("#s12-win", { scale: 1.55, x: 520, y: -150, duration: 1.6, ease: "power3.inOut" }, 3.4);
const e0 = document.querySelector("#s12-e0").getBoundingClientRect();
moveCur("#s12-cur", 1600, 1080, 1000, 640, 5.0, 0.9);
click("#s12-cur", "#s12-rip", 1004, 644, 6.2);
press("#s12-e0", 6.2);
tl.to("#s12-cur", { opacity: 0, duration: 0.3 }, 6.8);
tl.to("#s12-win", { scale: 2.6, x: 1050, y: -260, opacity: 0, duration: 0.8, ease: "power3.in" }, 7.0);
"""
    return win + cursor("s12"), js, None
add("s12", 8.0, s12)

# 13 watch it again and again
def s13(a):
    cuts = [(0, 2.8, 5.0), (2.8, 2.6, 55.0), (5.4, 2.6, 118.0)]
    vids = "".join(video(f"s13-v{i}", s, d, m) for i, (s, d, m) in enumerate(cuts))
    marks = "".join(f'<div style="position:absolute;left:{p}%;top:-6px;width:4px;height:18px;border-radius:2px;background:#fff;opacity:0.7"></div>' for p in (18, 49, 71))
    pl = (f'<div id="s13-p" class="card" style="left:260px;top:250px;width:1400px;height:788px">{vids}'
          f'<div style="position:absolute;left:0;bottom:0;width:100%;height:150px;background:linear-gradient(180deg,rgba(0,0,0,0),rgba(0,0,0,0.8))"></div>'
          f'<div class="pill" style="left:26px;top:24px;background:{Y};color:{INK}">↺ REPLAY</div>'
          f'<div style="position:absolute;left:30px;right:30px;bottom:74px;height:6px;border-radius:3px;background:rgba(255,255,255,0.3)">{marks}<div id="s13-fill" style="width:100%;height:6px;border-radius:3px;background:{Y};transform-origin:0 50%"></div>'
          f'<div id="s13-knob" style="position:absolute;top:-9px;left:0;width:24px;height:24px;border-radius:12px;background:#fff;margin-left:-12px"></div></div>'
          f'<div id="s13-time" style="position:absolute;left:30px;bottom:24px;color:#fff;font:600 22px Inter">03:12 / 15:56</div></div>')
    js = """
pop("#s13-p", 0.3, 2, 0.9, 120, 0.9);
const W = 1340, f = document.querySelector("#s13-fill"), k = document.querySelector("#s13-knob"), tm = document.querySelector("#s13-time"); const p13 = { t: 0 };
const fmt = (s) => String(Math.floor(s / 60)).padStart(2, "0") + ":" + String(Math.floor(s % 60)).padStart(2, "0");
const r13 = (t) => { let pos; if (t < 2.8) pos = 0.20 + t * 0.002; else if (t < 5.4) pos = 0.52 + (t - 2.8) * 0.002; else pos = 0.74 + (t - 5.4) * 0.002;
  f.style.transform = "scaleX(" + pos + ")"; k.style.left = (pos * W) + "px"; tm.textContent = fmt(pos * 956) + " / 15:56"; };
r13(0); tl.to(p13, { t: 8, duration: 8, ease: "none", onUpdate: () => r13(p13.t) }, 0);
"""
    return pl, js, None
add("s13", 8.0, s13)

add("s14", 3.0, section("s14", "New releases", "03 — Pay per content"))

# 15 music videos & lyric videos
def s15(a):
    def rel(i, kind, title, thumb, chip):
        return (f'<div id="s15-r{i}" class="card" style="left:{150 + i * 560}px;top:300px;width:500px;height:560px;background:#151515">'
                f'<div style="position:absolute;left:0;top:0;width:500px;height:282px;{thumb}"></div>'
                f'<div class="pill" style="left:20px;top:18px;background:{chip[0]};color:{chip[1]};font-size:18px;padding:5px 14px">{kind}</div>'
                f'<div style="position:absolute;left:26px;top:306px;color:#fff;font:700 32px \'Readex Pro\'">{title}</div>'
                f'<div style="position:absolute;left:26px;top:352px;color:#9a9a9a;font:500 22px \'Readex Pro\'">Sheila on 7</div>'
                f'<div style="position:absolute;left:26px;top:404px;color:#fff;font:700 24px \'Readex Pro\'">Rp 15.000</div>'
                f'<div id="s15-b{i}" style="position:absolute;left:26px;bottom:28px;display:flex;align-items:center;gap:10px;background:{Y};color:#111;font:700 22px \'Readex Pro\';padding:12px 24px;border-radius:999px">{LOCK.format(w=20, h=22, c="#111", k=Y)}<span id="s15-bt{i}">Buka Konten</span></div></div>')
    lyr = ("background:linear-gradient(135deg,#2b2408,#0d0d0d);")
    r0 = rel(0, "MUSIC VIDEO", "New single — official video", "background:url('assets/still-112.jpg') center/cover;", (Y, "#111"))
    r1 = rel(1, "LYRIC VIDEO", "New single — lyric video", lyr, ("#fff", "#111"))
    r1 = r1.replace(f'<div class="pill" style="left:20px;top:18px;background:#fff', '<div style="position:absolute;left:0;top:90px;width:500px;text-align:center;color:#fff;font:700 34px/1.35 \'Readex Pro\'">' + 'la la la, lirik<br><span style="color:' + Y + '">tampil di sini</span></div><div class="pill" style="left:20px;top:18px;background:#fff', 1)
    r2 = rel(2, "ACOUSTIC", "Acoustic session", "background:url('assets/still-42.jpg') center/cover;", ("#fff", "#111"))
    js = """
pop("#s15-r0", 0.4, -6, 0.8, 160, 0.9); pop("#s15-r1", 0.7, 0, 0.8, 160, 0.9); pop("#s15-r2", 1.0, 6, 0.8, 160, 0.9);
tl.to("#s15-r0", { y: -14, duration: 1.4, ease: "sine.inOut", yoyo: true, repeat: 1 }, 2.0);
tl.to("#s15-r2", { y: 14, duration: 1.4, ease: "sine.inOut", yoyo: true, repeat: 1 }, 2.2);
moveCur("#s15-cur", 1600, 1080, 300, 812, 4.6, 1.0);
click("#s15-cur", "#s15-rip", 304, 816, 5.8);
press("#s15-b0", 5.8);
tl.to("#s15-b0", { backgroundColor: "#121212", color: "#ffffff", duration: 0.2 }, 6.0);
tl.call(() => {}, null, 6.0);
tl.to("#s15-cur", { opacity: 0, duration: 0.3 }, 6.6);
"""
    js += """
const bt = document.querySelector("#s15-bt0"); const p15 = { t: 0 };
const r15 = (t) => { bt.textContent = t >= 6.0 ? "Terbuka ✓" : "Buka Konten"; };
r15(0); tl.to(p15, { t: 9, duration: 9, ease: "none", onUpdate: () => r15(p15.t) }, 0);
"""
    return r0 + r1 + r2 + cursor("s15"), js, None
add("s15", 9.0, s15)

# 16 fans pay, you get supported directly
def s16(a):
    dlg, _ = comp("s16-dlg", "s3", "uvQXy", 1.12, 960, 640)
    floats = "".join(f'<div class="s16-f" style="position:absolute;left:{x}px;top:{y}px;width:{s}px;height:{s}px;border-radius:{s//2}px;background:{c};display:flex;align-items:center;justify-content:center;font:700 {s//2}px \'Readex Pro\';color:#111;opacity:0">{g}</div>'
                     for x, y, s, c, g in [(420, 760, 90, Y, "♥"), (560, 900, 64, "#121212", ""), (1380, 820, 100, Y, "♥"), (1520, 600, 70, "#121212", ""), (330, 480, 60, Y, "♥"), (1440, 380, 56, Y, "♥"), (640, 360, 46, "#121212", "")])
    js = """
pop("#s16-dlg", 0.4, -5, 0.7, 60, 0.8);
document.querySelectorAll("#s16-drift .s16-f").forEach((e, i) => {
  tl.fromTo(e, { opacity: 0, y: 80, scale: 0.4 }, { opacity: 1, y: 0, scale: 1, duration: 0.6, ease: "back.out(2)" }, 1.2 + i * 0.22);
  tl.to(e, { y: -60 - i * 8, duration: 4, ease: "sine.inOut" }, 1.8 + i * 0.22);
});
"""
    return dlg + floats, js, None
add("s16", 8.0, s16)

add("s17", 3.0, section("s17", "Protected", "04 — Content security"))

# 18 DRM
def s18(a):
    A = (f'<div id="s18-a" class="card" style="left:150px;top:330px;width:780px;height:439px">{video("s18-v", 0, 7.0, PICK["s18"])}'
         f'<div class="pill live" style="left:20px;top:18px;font-size:20px">● LIVE</div>'
         f'<div class="pill" style="right:20px;top:16px;background:{Y};color:#111">{LOCK.format(w=26, h=28, c="#111", k=Y)}DRM</div></div>')
    Bc = (f'<div id="s18-b" class="card" style="left:990px;top:330px;width:780px;height:439px;background:#050505">'
          f'<div class="pill" style="left:20px;top:18px;color:#fff"><span id="s18-dot" style="width:16px;height:16px;border-radius:8px;background:#E5303A;display:inline-block"></span>REC</div></div>')
    labels = (f'<div id="s18-la" class="rig" style="left:150px;top:800px;width:780px;text-align:center;font:600 34px \'Readex Pro\'">On Noice</div>'
              f'<div id="s18-lb" class="rig" style="left:990px;top:800px;width:780px;text-align:center;font:600 34px \'Readex Pro\'">Screen recording</div>')
    js = """
tl.fromTo("#s18-a", { opacity: 0, x: -300, rotation: -6 }, { opacity: 1, x: 0, rotation: 0, duration: 0.8, ease: "back.out(1.3)" }, 0.4);
tl.fromTo("#s18-b", { opacity: 0, x: 300, rotation: 6 }, { opacity: 1, x: 0, rotation: 0, duration: 0.8, ease: "back.out(1.3)" }, 1.4);
tl.fromTo(["#s18-la", "#s18-lb"], { opacity: 0, y: 20 }, { opacity: 1, y: 0, duration: 0.4, stagger: 1.0 }, 1.0);
tl.fromTo("#s18-dot", { opacity: 1 }, { opacity: 0.2, duration: 0.4, repeat: 9, yoyo: true }, 1.8);
"""
    return A + Bc + labels, js, None
add("s18", 7.0, s18)

# 19 invisible watermark
def s19(a):
    WM = "".join(f'<div style="position:absolute;white-space:nowrap;color:rgba(255,255,255,0.6);font:700 30px \'Space Mono\',monospace;letter-spacing:0.08em;transform:rotate(-14deg);top:{r*92 - 60}px;left:{-220 + (r % 2) * 130}px">' + "&nbsp;&nbsp;&nbsp;&nbsp;".join(["ID 8F3K-2Q7M"] * 9) + '</div>' for r in range(10))
    c = (f'<div id="s19-c" class="card" style="left:320px;top:250px;width:1280px;height:720px">{video("s19-v", 0, 6.0, PICK["s19"])}'
         f'<div id="s19-wm" data-layout-ignore style="position:absolute;inset:0;overflow:hidden;opacity:0;clip-path:inset(0% 0% 100% 0%)">{WM}</div>'
         f'<div id="s19-scan" data-layout-ignore style="position:absolute;left:0;top:0;width:1280px;height:8px;background:{Y};box-shadow:0 0 30px 10px rgba(250,216,16,0.5);opacity:0"></div>'
         f'<div id="s19-tag" class="pill" style="left:28px;bottom:26px;background:rgba(0,0,0,0.9);border:2px solid {Y};color:#fff;border-radius:14px;font-weight:600;opacity:0">Leak source:&nbsp;<b style="color:{Y};font-family:\'Space Mono\',monospace">ID 8F3K-2Q7M</b></div></div>')
    js = """
pop("#s19-c", 0.3, 3, 0.9, 120, 0.9);
tl.set("#s19-scan", { opacity: 0 }, 0);
tl.set("#s19-wm", { opacity: 1 }, 1.4);
tl.fromTo("#s19-scan", { y: 0, opacity: 1 }, { y: 712, opacity: 1, duration: 1.3, ease: "power1.inOut", immediateRender: false }, 1.4);
tl.fromTo("#s19-wm", { clipPath: "inset(0% 0% 100% 0%)" }, { clipPath: "inset(0% 0% 0% 0%)", duration: 1.3, ease: "power1.inOut" }, 1.4);
tl.to("#s19-scan", { opacity: 0, duration: 0.15 }, 2.7);
tl.fromTo("#s19-tag", { opacity: 0, scale: 0.6 }, { opacity: 1, scale: 1, duration: 0.45, ease: "back.out(2)" }, 2.8);
tl.to("#s19-wm", { opacity: 0.08, duration: 0.6 }, 3.6);
"""
    return c, js, None
add("s19", 6.0, s19)

# 20 one account, one screen at a time
def s20(a):
    ov = ('<div id="s20-blk" style="position:absolute;inset:0;background:rgba(0,0,0,0.62);backdrop-filter:blur(16px);display:flex;flex-direction:column;align-items:center;justify-content:center;gap:12px;opacity:0">'
          '<div style="width:64px;height:44px;border:4px solid #fff;border-radius:8px"></div>'
          '</div>')
    pl = player("s20-p", 260, 250, 1400, 788, a, 6.0, extra=ov)
    dlg, _ = comp("s20-dlg", "s9", "jWpUZ", 1.9, 960, 660)
    js = """
pop("#s20-p", 0.3, -3, 0.9, 120, 0.9);
tl.fromTo("#s20-blk", { opacity: 0 }, { opacity: 1, duration: 0.5 }, 1.3);
tl.fromTo("#s20-p", { x: 0 }, { x: 12, duration: 0.05, repeat: 5, yoyo: true, ease: "none", immediateRender: false }, 1.35);
pop("#s20-dlg", 3.0, 6, 0.6, 60, 0.7);
"""
    return pl + dlg, js, None
add("s20", 6.0, s20)

# 21 end card
def s21(a):
    st, js, _ = s01(a)
    st = st.replace("s01-", "s21-"); js = js.replace("s01-", "s21-")
    js += 'tl.to("#s21-in", { opacity: 0, duration: 0.8 }, DUR - 0.9);'
    return st, js, ""
add("s21", 6.0, s21)

HEADS = {
    "s02": ("The way fans watch is changing.", [5]),
    "s03": ("At the venue. Live online. On demand, later.", [3, 4, 5, 6, 7]),
    "s05": ("Go live from your stage.", [0, 1]),
    "s06": ("Fans watch on laptop or phone.", [3, 5]),
    "s07": ("A free preview pulls them in.", [1, 2]),
    "s08": ("One tap to buy. Pay their way.", [0, 1, 5, 6]),
    "s09": ("Chat together while the band plays.", [0, 1]),
    "s11": ("The show ends. The replay stays.", [4, 5]),
    "s12": ("Missed it? Watch it anytime.", [3, 4]),
    "s13": ("Watch it again and again.", [2, 3, 4]),
    "s15": ("Drop music videos and lyric videos.", [1, 2, 4, 5]),
    "s16": ("Fans pay. You get supported directly.", [3, 4, 5]),
    "s18": ("Protected by DRM.", [2]),
    "s19": ("Invisible watermarks trace every leak.", [0, 1]),
    "s20": ("One account, one screen at a time.", [2, 3]),
}
SECTIONS = {"s04", "s10", "s14", "s17"}


# ================= v10 overrides: Pencil designs with the footage inside, no section cards
def inject(html, img_pid, vhtml):
    i = html.find(f'data-pencil-id="{img_pid}"'); j = html.find(">", i) + 1
    return html[:j] + vhtml + html[j:]

def pcomp(rid, sid, pid, z, cx, cy, img=None, vid=None, extra=""):
    h, box = comp(rid, sid, pid, z, cx, cy)
    if img and vid: h = inject(h, img, vid)
    if extra: h = h[:-6] + extra + "</div>"
    return h, box

SCOPED = ""
def css_for(*sids):
    out = []
    for s in sids:
        for line in CSSF[s].splitlines():
            if "-screen{" in line: continue
            out.append(line.replace(f"#{s}-screen ", ""))
    return "\n".join(out)

def vtag(vid, dur, ms):
    return video(vid, 0, dur, ms)

def s05(a):
    h, _ = pcomp("s05-p", "s4", "BQJ8X", 1.5, 960, 650, "WAERi", vtag("s05-v", 7.0, PICK["s05"]))
    return h, 'pop("#s05-p", 0.3, 3, 0.9, 140, 1.0);', None

def s06(a):
    # laptop shows the full desktop screen 41 (player + chat), phone shows Mobile 01 (live + chat)
    W = R["s4"]["BQJ8X"]; z = 0.67
    desk = _ren(open(f"{B}/s4.frag.html").read())
    desk = inject(desk, "WAERi", vtag("s06-v1", 7.0, PICK["s06"]))
    mob = inject(FR["m1"], "OlbrG", vtag("s06-v2", 7.0, PICK["s06"]))
    lap = (f'<div id="s06-lap" class="rig" style="left:150px;top:290px;width:1060px;height:650px">'
           f'<div style="position:absolute;left:60px;top:0;width:940px;height:600px;border-radius:22px;background:#111;border:4px solid #2a2a2a;box-sizing:border-box;overflow:hidden;box-shadow:0 40px 90px rgba(18,18,18,0.25)">'
           f'<div style="position:absolute;left:10px;top:10px;width:1280px;height:1084px;zoom:{z}">{desk}</div></div>'
           f'<div style="position:absolute;left:0;top:596px;width:1060px;height:30px;border-radius:0 0 28px 28px;background:linear-gradient(#cfcfcf,#9a9a9a)"></div></div>')
    ph = (f'<div id="s06-ph" class="rig" style="left:1300px;top:230px;width:380px;height:800px;border-radius:58px;background:#111;border:12px solid #2a2a2a;box-sizing:border-box;overflow:hidden;box-shadow:0 40px 90px rgba(18,18,18,0.25)">'
          f'<div style="position:absolute;left:0;top:0;width:390px;height:868px;zoom:0.913">{mob}</div></div>')
    js = 'pop("#s06-lap", 0.4, -4, 0.85, 140, 0.9); pop("#s06-ph", 1.0, 6, 0.8, 160, 0.9); tl.to("#s06-ph", { y: -16, duration: 1.4, ease: "sine.inOut", yoyo: true, repeat: 2 }, 2.0);'
    return lap + ph, js, None

def s07(a):
    h1, _ = pcomp("s07-a", "s1", "VbiWZ", 1.5, 960, 650, "SkmZl", vtag("s07-v1", 6.0, PICK["s07"]))
    h2, _ = pcomp("s07-b", "s2", "ixg2a", 1.5, 960, 650, "n2a33W", vtag("s07-v2", 6.0, PICK["s07"] + 3.0))
    js = """
pop("#s07-a", 0.3, -3, 0.9, 140, 1.0);
tl.set("#s07-b", { opacity: 0 }, 0);
const cd = P("#s07-a", "eb4Uf"), bx = P("#s07-a", "eSw2H"); const p7 = { t: 0 };
const r7 = (t) => { const s = Math.max(0, 5 - Math.floor(Math.max(0, t - 0.6) * 2.2)); cd.textContent = "Preview tersisa 00:0" + s; };
r7(0); tl.to(p7, { t: 6, duration: 6, ease: "none", onUpdate: () => r7(p7.t) }, 0);
tl.to(bx, { backgroundColor: "rgba(214,40,48,0.96)", duration: 0.15 }, 2.9);
tl.fromTo("#s07-b", { opacity: 0 }, { opacity: 1, duration: 0.5, ease: "power2.out" }, 3.15);
tl.fromTo("#s07-b", { scale: 1.02 }, { scale: 1, duration: 0.6, ease: "power2.out", immediateRender: false }, 3.15);
"""
    return h1 + h2, js, None

def s09(a):
    h1, _ = pcomp("s09-p", "s4", "BQJ8X", 1.2, 770, 640, "WAERi", vtag("s09-v", 10.0, PICK["s09"]))
    h2, cb = pcomp("s09-c", "s4", "FlQox", 1.07, 1530, 640)
    sx, sy = R["s4"]["dcfFB"][0] - R["s4"]["FlQox"][0] + R["s4"]["dcfFB"][2] / 2, R["s4"]["dcfFB"][1] - R["s4"]["FlQox"][1] + R["s4"]["dcfFB"][3] / 2
    sendx, sendy = cb[0] + sx * 1.07, cb[1] + sy * 1.07
    ids = [k for k in R["s4"] if k.startswith("s4-x")]; steps = [R["s4"][i][3] + 18 for i in ids]
    js = f"""
pop("#s09-p", 0.3, -2, 0.9, 120, 0.9); pop("#s09-c", 0.6, 3, 0.9, 120, 0.9);
const ids = {json.dumps(ids)}, steps = {json.dumps(steps)}, times = [7.3, 8.1, 8.8];
let acc = steps.reduce((s, v) => s + v, 0);
tl.set("#s4-chatlist", {{ y: acc }}, 0);
ids.forEach((id, i) => {{ acc -= steps[i]; tl.to("#s4-chatlist", {{ y: acc, duration: 0.4, ease: "power2.out" }}, times[i]);
  tl.fromTo("#" + id, {{ opacity: 0 }}, {{ opacity: 1, duration: 0.35 }}, times[i] + 0.05); }});
const ph = P("#s09-c", "Q66RQ"), phC = getComputedStyle(ph).color, phT = ph.textContent.trim();
const ch = Array.from("Akhirnya bisa ikut chat! Halo Sheila on 7 👋"); const p9 = {{ t: 0 }};
const r9 = (t) => {{ if (t < 4.6 || t >= 7.2) {{ ph.textContent = phT; ph.style.color = phC; return; }}
  const n = Math.max(0, Math.min(ch.length, Math.floor((t - 4.7) / 1.6 * ch.length))); ph.textContent = ch.slice(0, n).join("") + (Math.floor(t * 4) % 2 ? "|" : "\\u00a0"); ph.style.color = "#fff"; }};
r9(0); tl.to(p9, {{ t: 10, duration: 10, ease: "none", onUpdate: () => r9(p9.t) }}, 0);
moveCur("#s09-cur", 1700, 1080, {sendx:.0f}, {sendy:.0f}, 6.3, 0.7);
click("#s09-cur", "#s09-rip", {sendx + 4:.0f}, {sendy + 4:.0f}, 7.15);
press(P("#s09-c", "dcfFB"), 7.15);
tl.to("#s09-cur", {{ opacity: 0, duration: 0.3 }}, 7.8);
"""
    return h1 + h2 + cursor("s09"), js, None

def s11(a):
    h, _ = pcomp("s11-p", "s7e", "NQi5y", 1.5, 960, 650, "xZfrH", vtag("s11-v", 7.0, PICK["s11"]),
                 extra=f'<div id="s11-rep" class="pill" style="left:30px;top:26px;background:{Y};color:{INK};opacity:0;font-size:32px">↺ REPLAY</div>')
    cards = "".join(f'<div id="s11-c{i}" class="card" style="left:{x}px;top:640px;width:380px;height:214px;background:url(\'assets/{im}\') center/cover"><div class="pill" style="right:12px;bottom:12px;background:rgba(0,0,0,0.7);color:#fff;font-size:16px;padding:3px 10px">{d}</div></div>'
                    for i, (x, im, d) in enumerate([(770, "still-15.jpg", "45:20"), (1190, "still-95.jpg", "38:12"), (1610, "still-7.jpg", "51:03")]))
    shelf = f'<div id="s11-shelf" class="rig" style="left:330px;top:590px;font:700 30px \'Readex Pro\';opacity:0">Gen on Track — Episodes</div>'
    L = 960 - 916 * 1.5 / 2; T = 650 - 515 * 1.5 / 2
    js = f"""
pop("#s11-p", 0.3, 0, 0.92, 120, 0.9);
tl.fromTo(P("#s11-p", "GuC4B"), {{ opacity: 0 }}, {{ opacity: 1, duration: 0.4 }}, 1.8);
tl.to(P("#s11-p", "GuC4B"), {{ opacity: 0, duration: 0.3 }}, 3.2);
tl.fromTo("#s11-rep", {{ opacity: 0, scale: 0.6 }}, {{ opacity: 1, scale: 1, duration: 0.35, ease: "back.out(2)" }}, 3.3);
tl.to("#s11-p", {{ x: {330 - L:.1f}, y: {640 - T:.1f}, scale: {380 / (916 * 1.5):.4f}, transformOrigin: "0% 0%", duration: 1.0, ease: "power3.inOut" }}, 3.4);
tl.fromTo("#s11-shelf", {{ opacity: 0, y: 20 }}, {{ opacity: 1, y: 0, duration: 0.4 }}, 4.1);
[0, 1, 2].forEach((i) => pop("#s11-c" + i, 4.2 + i * 0.15, 0, 0.8, 60, 0.6));
"""
    return h + shelf + cards, js, None

def s18(a):
    A, _ = pcomp("s18-a", "s4", "BQJ8X", 0.85, 540, 550, "WAERi", vtag("s18-v", 7.0, PICK["s18"]),
                 extra=f'<div class="pill" style="right:20px;top:16px;background:{Y};color:#111;z-index:5">{LOCK.format(w=26, h=28, c="#111", k=Y)}DRM</div>')
    Bc = (f'<div id="s18-b" class="card" style="left:990px;top:331px;width:779px;height:438px;background:#050505;border-radius:10px">'
          f'<div class="pill" style="left:20px;top:18px;color:#fff"><span id="s18-dot" style="width:16px;height:16px;border-radius:8px;background:#E5303A;display:inline-block"></span>REC</div></div>')
    labels = (f'<div id="s18-la" class="rig" style="left:150px;top:800px;width:780px;text-align:center;font:600 34px \'Readex Pro\'">On Noice</div>'
              f'<div id="s18-lb" class="rig" style="left:990px;top:800px;width:780px;text-align:center;font:600 34px \'Readex Pro\'">Screen recording</div>')
    js = """
tl.fromTo("#s18-a", { opacity: 0, x: -300, rotation: -6 }, { opacity: 1, x: 0, rotation: 0, duration: 0.8, ease: "back.out(1.3)" }, 0.4);
tl.fromTo("#s18-b", { opacity: 0, x: 300, rotation: 6 }, { opacity: 1, x: 0, rotation: 0, duration: 0.8, ease: "back.out(1.3)" }, 1.4);
tl.fromTo(["#s18-la", "#s18-lb"], { opacity: 0, y: 20 }, { opacity: 1, y: 0, duration: 0.4, stagger: 1.0 }, 1.0);
tl.fromTo("#s18-dot", { opacity: 1 }, { opacity: 0.2, duration: 0.4, repeat: 9, yoyo: true }, 1.8);
"""
    return A + Bc + labels, js, None

def s19(a):
    WM = "".join(f'<div style="position:absolute;white-space:nowrap;color:rgba(255,255,255,0.6);font:700 30px \'Space Mono\',monospace;letter-spacing:0.08em;transform:rotate(-14deg);top:{r*92 - 60}px;left:{-220 + (r % 2) * 130}px">' + "&nbsp;&nbsp;&nbsp;&nbsp;".join(["ID 8F3K-2Q7M"] * 9) + '</div>' for r in range(10))
    W, H = 916 * 1.39, 515 * 1.39
    ov = (f'<div id="s19-wm" data-layout-ignore style="position:absolute;left:0;top:0;width:{W:.0f}px;height:{H:.0f}px;overflow:hidden;opacity:0;clip-path:inset(0% 0% 100% 0%);z-index:5">{WM}</div>'
          f'<div id="s19-scan" data-layout-ignore style="position:absolute;left:0;top:0;width:{W:.0f}px;height:8px;background:{Y};box-shadow:0 0 30px 10px rgba(250,216,16,0.5);opacity:0;z-index:6"></div>'
          f'<div id="s19-tag" class="pill" style="left:28px;bottom:90px;background:rgba(0,0,0,0.9);border:2px solid {Y};color:#fff;border-radius:14px;font-weight:600;opacity:0;z-index:7">Leak source:&nbsp;<b style="color:{Y};font-family:\'Space Mono\',monospace">ID 8F3K-2Q7M</b></div>')
    h, _ = pcomp("s19-c", "s4", "BQJ8X", 1.39, 960, 640, "WAERi", vtag("s19-v", 6.0, PICK["s19"]), extra=ov)
    js = f"""
pop("#s19-c", 0.3, 3, 0.9, 120, 0.9);
tl.set("#s19-scan", {{ opacity: 0 }}, 0);
tl.set("#s19-wm", {{ opacity: 1 }}, 1.4);
tl.fromTo("#s19-scan", {{ y: 0, opacity: 1 }}, {{ y: {H - 8:.0f}, opacity: 1, duration: 1.3, ease: "power1.inOut", immediateRender: false }}, 1.4);
tl.fromTo("#s19-wm", {{ clipPath: "inset(0% 0% 100% 0%)" }}, {{ clipPath: "inset(0% 0% 0% 0%)", duration: 1.3, ease: "power1.inOut" }}, 1.4);
tl.to("#s19-scan", {{ opacity: 0, duration: 0.15 }}, 2.7);
tl.fromTo("#s19-tag", {{ opacity: 0, scale: 0.6 }}, {{ opacity: 1, scale: 1, duration: 0.45, ease: "back.out(2)" }}, 2.8);
tl.to("#s19-wm", {{ opacity: 0.08, duration: 0.6 }}, 3.6);
"""
    return h, js, None

def s20(a):
    h1, _ = pcomp("s20-p", "s8", "v70j6", 1.5, 960, 650, "tItmK", vtag("s20-v", 6.0, PICK["s20"]))
    dlg, _ = comp("s20-dlg", "s9", "jWpUZ", 1.9, 960, 660)
    js = """
pop("#s20-p", 0.3, -3, 0.9, 120, 0.9);
tl.fromTo(P("#s20-p", "w5Oey"), { opacity: 0 }, { opacity: 1, duration: 0.5 }, 1.3);
tl.fromTo("#s20-p", { x: 0 }, { x: 12, duration: 0.05, repeat: 5, yoyo: true, ease: "none", immediateRender: false }, 1.35);
tl.fromTo("#s20-dim", { opacity: 0 }, { opacity: 0.5, duration: 0.3 }, 3.6);
pop("#s20-dlg", 3.7, 6, 0.6, 60, 0.7);
"""
    return h1 + '<div id="s20-dim" class="rig" style="left:273px;top:263.75px;width:1374px;height:772.5px;background:#000;opacity:0;border-radius:12px"></div>' + dlg, js, None

NEW = {"s05": s05, "s06": s06, "s07": s07, "s09": s09, "s11": s11, "s18": s18, "s19": s19, "s20": s20}
SC = [(sid, d, NEW.get(sid, fn)) for sid, d, fn in SC if sid not in ("s04", "s10", "s14", "s17")]
SECTIONS = set()
EXTRA_CSS = css_for("s1", "s2", "s4", "s8", "s7e", "m1") + "\\n[data-pencil-id='JHUDX']{display:none!important}"
# ------------------------------------------------------------------ write
for f in glob.glob(f"{F}/compositions/*.html"): os.remove(f)
OVER = 0.5
t = 0.0; HOSTS = []
for sid, dur, fn in SC:
    st, js, intro = fn(t)
    bg = Y if sid in SECTIONS else None
    html = scene(sid, dur, HEADS.get(sid), st, js, intro if intro is not None else INTRO_STD, bg=bg, extra_css=EXTRA_CSS)
    open(f"{F}/compositions/{sid}.html", "w").write(html)
    HOSTS.append((sid, round(t, 2), dur)); t = round(t + dur - OVER, 2)
TOTAL = round(HOSTS[-1][1] + HOSTS[-1][2], 2)
hosts = "\n".join(f'      <div id="{h}" data-composition-id="{h}" data-composition-src="compositions/{h}.html" data-start="{s}" data-duration="{d}" '
                  f'data-track-index="{i % 2}" data-track-kind="graphics" data-width="1920" data-height="1080" style="z-index:{i + 2}"></div>' for i, (h, s, d) in enumerate(HOSTS))
INDEX = f"""<!doctype html>
<html lang="en" data-resolution="landscape">
  <head>
    <meta charset="UTF-8" />
    <meta name="viewport" content="width=1920, height=1080" />
    <script src="assets/gsap.min.js"></script>
    <style>
      * {{ margin: 0; padding: 0; box-sizing: border-box; }}
      html, body {{ margin: 0; width: 1920px; height: 1080px; overflow: hidden; background: {BG}; }}
      #bg {{ position: absolute; inset: 0; background: radial-gradient(1400px 900px at 50% 60%, #FFFFFF 0%, {BG} 65%); }}
    </style>
  </head>
  <body>
    <div id="root" data-composition-id="main" data-start="0" data-duration="{TOTAL}" data-width="1920" data-height="1080">
      <div id="bg" style="z-index:1"></div>
{hosts}
      <audio id="music" class="clip" src="assets/music.wav" data-start="0" data-duration="{TOTAL}" data-track-index="3" data-volume="1.35"></audio>
      <audio id="sfx" class="clip" src="assets/sfx.wav" data-start="0" data-duration="{TOTAL}" data-track-index="4" data-volume="1.2"></audio>
    </div>
    <script>
      window.__timelines = window.__timelines || {{}};
      const tl = gsap.timeline({{ paused: true }});
      window.__timelines["main"] = tl;
    </script>
  </body>
</html>
"""
open(f"{F}/index.html", "w").write(INDEX)
S = {h: s for h, s, d in HOSTS}
ev = dict(
    whoosh=[s for h, s, d in HOSTS[1:]],
    pop=[S["s09"] + x for x in (2.4, 3.3, 4.2, 5.2, 7.2, 8.4)] + [S["s03"] + x for x in (0.6, 1.6, 2.6)] + [S["s12"] + 1.4, S["s16"] + 0.4],
    click=[S["s08"] + 6.3, S["s12"] + 6.2, S["s15"] + 5.8, S["s09"] + 7.0],
    tick=[S["s09"] + 5.7 + i * (1.1 / 38) for i in range(38)],
    swoosh=[S["s08"] + 0.3, S["s11"] + 3.4, S["s12"] + 3.4, S["s20"] + 3.0],
    chime=[S["s16"] + 0.5, S["s15"] + 6.0],
    buzz=[S["s07"] + 3.15, S["s20"] + 1.3],
    slam=[S["s19"] + 2.8],
)
ev["sections"] = [S["s05"], S["s11"], S["s15"], S["s18"]]
ev["end"] = S["s21"]; ev["total"] = TOTAL
json.dump(ev, open(f"{B}/events9.json", "w"))
print("total", TOTAL); print(HOSTS)
