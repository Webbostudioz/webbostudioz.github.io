"""Webbo logo options: outlined wordmarks from Space Grotesk Bold plus custom marks.
Writes canvas boards (Logo*.dc.html) and plain SVG files for each option."""
import os, math
from fontTools.ttLib import TTFont
from fontTools.pens.svgPathPen import SVGPathPen
from fontTools.pens.transformPen import TransformPen

FONT = '/tmp/fontdl/fontsource-space-grotesk-5.3.1/files/space-grotesk-latin-700-normal.woff2'
F = TTFont(FONT); GS = F.getGlyphSet(); CMAP = F.getBestCmap(); HM = F['hmtx']
OUT = '/home/claude/webbo-canvas/project/'
SVG_OUT = '/home/claude/webbo-logos/'
os.makedirs(SVG_OUT, exist_ok=True)
LIME, INK, DARK, LIGHT = '#C8FF3D', '#F4F4F0', '#0B0B0E', '#F4F4F0'


def glyph(ch, x):
    """outline of one letter, baseline at y=0, y pointing down (SVG)"""
    g = CMAP[ord(ch)]; pen = SVGPathPen(GS)
    GS[g].draw(TransformPen(pen, (1, 0, 0, -1, x, 0)))
    return pen.getCommands(), HM[g][0]


def word(text, x=0, track=-36):
    ds, cx, pos = [], x, []
    for ch in text:
        d, adv = glyph(ch, cx); ds.append(d); pos.append(cx); cx += adv + track
    return ' '.join(ds), cx - track, pos


# ---------- the marks. Each returns (svg inner markup, viewBox) for given colours
def L0(ink, acc, anim=True):
    d, w, _ = word('webbo')
    cx = w + 52
    return (f'<path d="{d}" fill="{ink}"/><circle cx="{cx}" cy="-62" r="62" fill="{acc}" class="{"lg-pulse" if anim else ""}"/>', f'-30 -760 {cx + 100} 820')


def L1(ink, acc, anim=True):
    d, w, _ = word('webbo')
    x = w + 40
    return (f'<path d="{d}" fill="{ink}"/><rect x="{x}" y="-496" width="150" height="496" rx="18" fill="{acc}" class="{"lg-blink" if anim else ""}"/>', f'-30 -760 {x + 190} 820')


def ring(cx, cy, rx, ry, rot, acc, sw, part):
    # one half of a tilted ellipse: back = top half, front = bottom half
    a0, a1 = (math.pi, 2 * math.pi) if part == 'back' else (0, math.pi)
    pts = []
    for i in range(0, 61):
        t = a0 + (a1 - a0) * i / 60
        x, y = rx * math.cos(t), ry * math.sin(t)
        c, s = math.cos(math.radians(rot)), math.sin(math.radians(rot))
        pts.append((cx + x * c - y * s, cy + x * s + y * c))
    p = 'M' + ' L'.join(f'{a:.1f} {b:.1f}' for a, b in pts)
    return f'<path d="{p}" fill="none" stroke="{acc}" stroke-width="{sw}" stroke-linecap="round"/>'


def orbit_o(x, ink, acc, anim, bg=None):
    od, _ = glyph('o', x)
    cx, cy, rx, ry, rot = x + 306, -248, 385, 104, -16
    pathd = ' '.join(f'{"M" if i == 0 else "L"}{cx + rx * math.cos(t) * math.cos(math.radians(rot)) - ry * math.sin(t) * math.sin(math.radians(rot)):.1f} {cy + rx * math.cos(t) * math.sin(math.radians(rot)) + ry * math.sin(t) * math.cos(math.radians(rot)):.1f}'
                     for i, t in enumerate([j * 2 * math.pi / 72 for j in range(73)]))
    dot = (f'<circle r="34" fill="{acc}"><animateMotion dur="5.5s" repeatCount="indefinite" path="{pathd}"/></circle>' if anim
           else f'<circle cx="{cx + rx * math.cos(math.radians(rot)):.0f}" cy="{cy + rx * math.sin(math.radians(rot)):.0f}" r="34" fill="{acc}"/>')
    # a gap ring in the background colour keeps the front of the ring crisp over the letter
    gap = ring(cx, cy, rx, ry, rot, bg, 92, 'front') if bg else ''
    return ring(cx, cy, rx, ry, rot, acc, 40, 'back') + f'<path d="{od}" fill="{ink}"/>' + gap + ring(cx, cy, rx, ry, rot, acc, 40, 'front') + dot


def L2(ink, acc, anim=True, bg=DARK):
    d, w, pos = word('webb')
    x = w - 36 + 120
    return (f'<path d="{d}" fill="{ink}"/>' + orbit_o(x, ink, acc, anim, bg), f'-30 -780 {x + 612 + 260} 860')


def growth_w(ink, acc, anim):
    d, _ = glyph('w', 0)
    # the last stroke of the w turns lime and keeps rising into an arrow
    k = 70 / 496
    h = 190
    ext = f'M619 -496 L744 -496 L{744 + k * h:.1f} {-496 - h} L{619 + k * h:.1f} {-496 - h} Z'
    tip_y = -496 - h - 150
    bx = (619 + 744) / 2 + k * h
    head = f'M{bx - 140:.1f} {-496 - h + 6} L{bx + 140:.1f} {-496 - h + 6} L{bx + k * 150:.1f} {tip_y} Z'
    last = 'M566 0 L575 -85 L619 -496 L744 -496 L674 0 Z'
    cls = 'lg-rise' if anim else ''
    return f'<path d="{d}" fill="{ink}"/><path d="{last}" fill="{acc}"/><g class="{cls}"><path d="{ext}" fill="{acc}"/><path d="{head}" fill="{acc}"/></g>'


def L3(ink, acc, anim=True):
    d, w, _ = word('ebbo', 784 - 36)
    return (growth_w(ink, acc, anim) + f'<path d="{d}" fill="{ink}"/>', f'-30 -960 {w + 90} 1020')


def window_icon(s, ink, acc, tile, edge):
    # app tile: a browser window with a bold w inside; one of the three dots is lime
    d, _ = glyph('w', 0)
    return (f'<rect x="0" y="0" width="{s}" height="{s}" rx="{s * .24:.0f}" fill="{tile}" stroke="{edge}" stroke-width="{s * .012:.1f}"/>'
            f'<line x1="0" y1="{s * .27:.1f}" x2="{s}" y2="{s * .27:.1f}" stroke="{edge}" stroke-width="{s * .012:.1f}"/>'
            f'<circle cx="{s * .16:.1f}" cy="{s * .135:.1f}" r="{s * .045:.1f}" fill="{edge}"/><circle cx="{s * .3:.1f}" cy="{s * .135:.1f}" r="{s * .045:.1f}" fill="{edge}"/><circle cx="{s * .44:.1f}" cy="{s * .135:.1f}" r="{s * .045:.1f}" fill="{acc}" class="lg-pulse"/>'
            f'<g transform="translate({s * .5 - 784 * s * .00068 / 2:.1f} {s * .8:.1f}) scale({s * .00068:.4f})"><path d="{d}" fill="{ink}"/></g>')


def L4(ink, acc, anim=True, tile='#141419', edge='#3A3A44'):
    d, w, _ = word('webbo', 930)
    return (f'<g transform="translate(0 -722)">' + window_icon(760, ink, acc, tile, edge) + f'</g><path d="{d}" fill="{ink}"/>', f'-30 -760 {w + 90} 820')


def layers_icon(ink, acc, anim):
    # three stacked plates seen from above: the top one is lime (the site on top of the system)
    def plate(y, fill, stroke, cls):
        return f'<path class="{cls}" d="M0 {y} L300 {y - 150} L600 {y} L300 {y + 150} Z" fill="{fill}" stroke="{stroke}" stroke-width="34" stroke-linejoin="round"/>'
    return (plate(-120, 'none', ink, 'lg-l3' if anim else '') + plate(-300, 'none', ink, 'lg-l2' if anim else '') + plate(-480, acc, acc, 'lg-l1' if anim else ''))


def L5(ink, acc, anim=True):
    d, w, _ = word('webbo', 760)
    return (layers_icon(ink, acc, anim) + f'<path d="{d}" fill="{ink}"/>', f'-30 -760 {w + 90} 820')


def seal(r, ink, acc, anim, uid, bg=DARK):
    t = 'WEBBO · WEB STUDIO · DHAKA · '
    d, _ = glyph('w', 0)
    sc = r * .0011
    return (f'<defs><path id="sp{uid}" d="M{-r * .78:.1f} 0 a{r * .78:.1f} {r * .78:.1f} 0 1 1 {r * 1.56:.1f} 0 a{r * .78:.1f} {r * .78:.1f} 0 1 1 {-r * 1.56:.1f} 0"/></defs>'
            f'<circle r="{r}" fill="none" stroke="{ink}" stroke-opacity=".22" stroke-width="{r * .012:.1f}"/>'
            f'<g class="{"lg-spin" if anim else ""}"><text font-family="Space Grotesk, sans-serif" font-weight="700" font-size="{r * .17:.1f}" letter-spacing="{r * .028:.1f}" fill="{ink}"><textPath href="#sp{uid}">{t}</textPath></text></g>'
            f'<circle r="{r * .52:.1f}" fill="{acc}"/><g transform="translate({-392 * sc:.1f} {248 * sc:.1f}) scale({sc:.4f})"><path d="{d}" fill="{bg}"/></g>')


def L6(ink, acc, anim=True, uid='a', bg=DARK):
    d, w, _ = word('webbo', 1060)
    return (f'<g transform="translate(400 -330)">' + seal(400, ink, acc, anim, uid, bg) + f'</g><path d="{d}" fill="{ink}"/>', f'-30 -760 {w + 90} 860')


# icons (square marks) for app icon / favicon / profile picture
def icon(kind, ink, acc, bg, anim=True, uid='i'):
    if kind == 'L0':
        d, _ = glyph('w', 0)
        return f'<rect x="-500" y="-500" width="1000" height="1000" rx="230" fill="{bg}"/><g transform="translate(-450 210) scale(1)"><path d="{d}" fill="{ink}"/></g><circle cx="388" cy="148" r="62" fill="{acc}"/>'
    if kind == 'L1':
        d, _ = glyph('w', 0)
        return f'<rect x="-500" y="-500" width="1000" height="1000" rx="230" fill="{bg}"/><g transform="translate(-430 250)"><path d="{d}" fill="{ink}"/></g><rect x="296" y="-160" width="150" height="410" rx="18" fill="{acc}" class="{"lg-blink" if anim else ""}"/>'
    if kind == 'L2':
        return f'<rect x="-500" y="-500" width="1000" height="1000" rx="230" fill="{bg}"/><g transform="translate(-306 248) scale(1)">' + orbit_o(0, ink, acc, anim, bg) + '</g>'
    if kind == 'L3':
        return f'<rect x="-500" y="-500" width="1000" height="1000" rx="230" fill="{bg}"/><g transform="translate(-345 330) scale(.92)">' + growth_w(ink, acc, anim) + '</g>'
    if kind == 'L4':
        return f'<g transform="translate(-500 -500) scale(1.1628)">' + window_icon(860, ink, acc, '#141419' if bg == DARK else bg, '#3A3A44' if bg == DARK else ink) + '</g>'
    if kind == 'L5':
        return f'<rect x="-500" y="-500" width="1000" height="1000" rx="230" fill="{bg}"/><g transform="translate(-300 300)">' + layers_icon(ink, acc, anim) + '</g>'
    if kind == 'L6':
        return f'<rect x="-500" y="-500" width="1000" height="1000" rx="230" fill="{bg}"/>' + seal(440, ink, acc, anim, uid, bg)


MARKS = {
    'L0': ('Refined dot', 'The mark you have now, done properly: letters outlined and spaced by hand, and the lime dot sized to sit like a full stop after "webbo". Calm, familiar, nothing to relearn.', L0),
    'L1': ('Cursor', 'The full stop becomes a blinking text cursor: "webbo" is being typed, a site is being built. Simple, techy and very easy to animate on the site, in videos and in posters.', L1),
    'L2': ('Orbit', 'The last o becomes a planet with a lime ring and a dot circling it, a nod to the black hole intro on the homepage. The o on its own makes a strong app icon and favicon.', L2),
    'L3': ('Growth w', 'The last stroke of the w turns lime and keeps rising into an arrow: a website that grows the business. The w on its own works as a small icon.', L3),
    'L4': ('Window', 'A small browser window with a bold w inside (one of the three dots is lime), next to the wordmark. Clear at a glance that you make websites, and very readable at small sizes.', L4),
    'L5': ('Layers', 'Three stacked plates with a lime one on top: the site people see, sitting on the systems behind it (orders, payments, dashboards). Fits the "website to business system" story.', L5),
    'L6': ('Seal', 'A round badge with WEBBO · WEB STUDIO · DHAKA turning around a lime w, based on React Bits Circular Text. Great on posters, stickers, video corners and packaging.', L6),
}


def lockup(kind, ink, acc, anim=True, bg=DARK, uid='x'):
    f = MARKS[kind][2]
    if kind == 'L2':
        inner, vb = f(ink, acc, anim, bg)
    elif kind == 'L4':
        inner, vb = f(ink, acc, anim, tile='#141419' if bg == DARK else bg, edge='#3A3A44' if bg == DARK else ink)
    elif kind == 'L6':
        inner, vb = f(ink, acc, anim, uid, bg)
    else:
        inner, vb = f(ink, acc, anim)
    return inner, vb


def svg(inner, vb, w=None, h=None, style=''):
    a = (f' width="{w}"' if w else '') + (f' height="{h}"' if h else '')
    return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="{vb}"{a} style="{style}" role="img" aria-label="Webbo">{inner}</svg>'


CSS = '''
body{margin:0;background:#0B0B0E}
.lg-blink{animation:lgb 1.1s steps(1) infinite}@keyframes lgb{50%{opacity:0}}
.lg-pulse{animation:lgp 2.4s ease-in-out infinite;transform-box:fill-box;transform-origin:center}@keyframes lgp{50%{transform:scale(.8)}}
.lg-rise{animation:lgr 2.6s cubic-bezier(.34,1.56,.64,1) infinite}@keyframes lgr{0%,100%{transform:none}50%{transform:translate(8px,-46px)}}
.lg-l1{animation:lgl1 3.2s cubic-bezier(.34,1.56,.64,1) infinite}.lg-l2{animation:lgl2 3.2s cubic-bezier(.34,1.56,.64,1) infinite}
@keyframes lgl1{0%,100%{transform:none}50%{transform:translateY(-70px)}}@keyframes lgl2{0%,100%{transform:none}50%{transform:translateY(-30px)}}
.lg-spin{animation:lgs 18s linear infinite}@keyframes lgs{to{transform:rotate(360deg)}}
.pn{border-radius:28px;display:flex;align-items:center;justify-content:center;overflow:hidden;position:relative}
.cap{font:600 12px Inter,sans-serif;letter-spacing:.14em;color:#8A8A93;text-transform:uppercase}
'''


def board(kind, n):
    name, text, _ = MARKS[kind]
    big, vb = lockup(kind, INK, LIME, True, DARK, 'b' + kind)
    onl, vbl = lockup(kind, DARK, DARK, True, LIME, 'l' + kind)
    onw, vbw = lockup(kind, DARK, '#8DBA00', True, LIGHT, 'w' + kind)
    nav, vbn = lockup(kind, INK, LIME, False, '#111114', 'n' + kind)
    ic = lambda bg, ink, acc, sz, uid, anim=True: svg(icon(kind, ink, acc, bg, anim, uid), '-500 -500 1000 1000', sz, sz)
    pick = ' <span style="margin-left:10px;padding:4px 10px;border-radius:999px;background:#C8FF3D;color:#0B0B0E;font:700 12px Inter,sans-serif;letter-spacing:0;vertical-align:4px">MY PICK</span>' if kind == 'L2' else ''
    html = f'''<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<title>Webbo logo · {name}</title>
<script src="./support.js"></script>
</head>
<body>
<x-dc>
<helmet>
<link rel="preconnect" href="https://fonts.googleapis.com">
<link href="https://fonts.googleapis.com/css2?family=Space+Grotesk:wght@500;600;700&family=Inter:wght@400;500;600;700&display=swap" rel="stylesheet">
<style>{CSS}</style>
</helmet>
<div style="width: 1440px; height: 980px; box-sizing: border-box; padding: 56px; background: #0B0B0E; color: #F4F4F0; font-family: Inter, sans-serif">
  <div style="display: flex; align-items: flex-end; justify-content: space-between; gap: 40px">
    <div>
      <div class="cap" style="color: #C8FF3D">Logo option {n}</div>
      <div style="margin-top: 10px; font-family: 'Space Grotesk', sans-serif; font-weight: 700; font-size: 44px; letter-spacing: -.04em">{kind} · {name}{pick}</div>
    </div>
    <p style="margin: 0; max-width: 640px; color: #A6A6AE; font-size: 16px; line-height: 1.6">{text}</p>
  </div>
  <div style="margin-top: 36px; display: grid; grid-template-columns: 1fr 360px; gap: 20px">
    <div class="pn" style="height: 420px; background: radial-gradient(70% 90% at 80% 0%, rgba(120,150,60,.35), rgba(120,150,60,0) 70%), #111114; border: 1px solid #22222A">{svg(big, vb, style="width: 72%; max-height: 300px; overflow: visible")}
      <span class="cap" style="position: absolute; left: 24px; bottom: 20px">Main · on dark</span></div>
    <div style="display: grid; grid-template-rows: 1fr 1fr; gap: 20px">
      <div class="pn" style="background: #111114; border: 1px solid #22222A; gap: 22px">{ic(DARK, INK, LIME, 132, 'a' + kind)}{ic(DARK, INK, LIME, 64, 'c' + kind, False)}{ic(DARK, INK, LIME, 32, 'd' + kind, False)}
        <span class="cap" style="position: absolute; left: 20px; bottom: 16px">App icon · 64 · 32</span></div>
      <div class="pn" style="background: #111114; border: 1px solid #22222A; flex-direction: column; gap: 10px">
        <div style="position: relative">{ic(DARK, INK, LIME, 112, 'e' + kind)}<span style="position: absolute; right: 6px; bottom: 6px; width: 18px; height: 18px; border-radius: 50%; background: #25D366; border: 3px solid #111114"></span></div>
        <div style="font: 600 15px Inter, sans-serif">Webbo</div><div style="font-size: 12px; color: #8A8A93; margin-top: -6px">WhatsApp Business</div>
      </div>
    </div>
  </div>
  <div style="margin-top: 20px; display: grid; grid-template-columns: 1fr 1fr 1fr; gap: 20px">
    <div class="pn" style="height: 200px; background: #C8FF3D">{svg(onl, vbl, style="width: 62%; max-height: 110px; overflow: visible")}<span class="cap" style="position: absolute; left: 20px; bottom: 16px; color: rgba(11,11,14,.55)">On lime</span></div>
    <div class="pn" style="height: 200px; background: #F4F4F0">{svg(onw, vbw, style="width: 62%; max-height: 110px; overflow: visible")}<span class="cap" style="position: absolute; left: 20px; bottom: 16px; color: #6A6A72">On light</span></div>
    <div class="pn" style="height: 200px; background: #0B0B0E; border: 1px solid #22222A; flex-direction: column; justify-content: flex-start; padding-top: 22px">
      <div style="width: 88%; height: 56px; border-radius: 14px; background: #111114; border: 1px solid #22222A; display: flex; align-items: center; justify-content: space-between; padding: 0 16px; box-sizing: border-box">
        {svg(nav, vbn, style="height: 24px; width: auto; overflow: visible")}
        <span style="display: flex; gap: 14px; font-size: 12px; color: #A6A6AE">Work<span>Services</span><span style="padding: 5px 10px; border-radius: 999px; background: #C8FF3D; color: #0B0B0E; font-weight: 600">WhatsApp</span></span>
      </div>
      <div style="margin-top: 16px; width: 88%; height: 40px; border-radius: 10px 10px 0 0; background: #1C1C22; display: flex; align-items: center; gap: 8px; padding: 0 12px; box-sizing: border-box">
        {ic(DARK, INK, LIME, 18, 'f' + kind, False)}<span style="font-size: 12px; color: #C9C9CF">Webbo · Web studio, Dhaka</span>
      </div>
      <span class="cap" style="position: absolute; left: 20px; bottom: 16px">In use · nav + browser tab</span>
    </div>
  </div>
</div>
</x-dc>
</body>
</html>
'''
    open(OUT + f'Logo{kind}.dc.html', 'w').write(html)
    # plain files to keep: lockups on dark/lime/light and the icon, no animation
    for tag, (ink, acc, bg) in {'dark': (INK, LIME, DARK), 'lime': (DARK, DARK, LIME), 'light': (DARK, '#8DBA00', LIGHT)}.items():
        inner, v = lockup(kind, ink, acc, False, bg, tag + kind)
        open(SVG_OUT + f'webbo-{kind}-{name.lower().replace(" ", "-")}-{tag}.svg', 'w').write(svg(inner, v))
    open(SVG_OUT + f'webbo-{kind}-{name.lower().replace(" ", "-")}-icon.svg', 'w').write(svg(icon(kind, INK, LIME, DARK, False, 'z' + kind), '-500 -500 1000 1000'))


if __name__ == '__main__':
    for i, k in enumerate(MARKS):
        board(k, i + 1)
    print('boards', len(MARKS))
