"""Webbo logo round 2: drawn marks (not just font outlines).
N1 Loop · N2 Ligature · N3 Fold · N4 Select · N5 Switch"""
import os, math
from fontTools.ttLib import TTFont
from fontTools.pens.svgPathPen import SVGPathPen
from fontTools.pens.transformPen import TransformPen

FD = '/tmp/fontdl/fontsource-space-grotesk-5.3.1/files/'
FONTS = {w: TTFont(FD + f'space-grotesk-latin-{w}-normal.woff2') for w in (500, 700)}
LIME, INK, DARK, LIGHT = '#C8FF3D', '#F4F4F0', '#0B0B0E', '#F4F4F0'


def word(text, x=0, track=-30, wt=700):
    F = FONTS[wt]; GS = F.getGlyphSet(); CM = F.getBestCmap(); HM = F['hmtx']
    ds, cx = [], x
    for ch in text:
        g = CM[ord(ch)]; pen = SVGPathPen(GS)
        GS[g].draw(TransformPen(pen, (1, 0, 0, -1, cx, 0)))
        ds.append(pen.getCommands()); cx += HM[g][0] + track
    return ' '.join(ds), cx - track


def stroke(d, col, s, cls='', join='round'):
    c = f' class="{cls}"' if cls else ''
    return f'<path{c} d="{d}" fill="none" stroke="{col}" stroke-width="{s}" stroke-linecap="round" stroke-linejoin="{join}"/>'


# ---------------- N1 · Loop: a monoline wordmark drawn from circles and straight lines
S1 = 92


def loop_parts(x0=0):
    s = S1; top, base = -(496 - s / 2), -s / 2
    r = (base - top) / 2 * -1 if False else (top - base) / -2  # 202
    r = abs(top - base) / 2
    cy = (top + base) / 2
    asc = -(724 - s / 2)
    rw = 132
    gap = 66
    x = x0 + s / 2
    cupc = base - rw
    w = (f'M{x} {top} V{cupc} A{rw} {rw} 0 0 0 {x + 2 * rw} {cupc} V{top} '
         f'M{x + 2 * rw} {cupc} A{rw} {rw} 0 0 0 {x + 4 * rw} {cupc} V{top}')
    x = x + 4 * rw + s + gap
    ecx = x + r
    ea = math.radians(42)
    e = (f'M{x} {cy} H{x + 2 * r} A{r} {r} 0 1 0 {ecx + r * math.cos(ea):.1f} {cy + r * math.sin(ea):.1f}')
    x = x + 2 * r + s + gap
    b1 = f'M{x} {asc} V{cy} M{x} {cy} A{r} {r} 0 1 0 {x + 2 * r} {cy} A{r} {r} 0 1 0 {x} {cy}'
    x = x + 2 * r + s + gap
    b2 = f'M{x} {asc} V{cy} M{x} {cy} A{r} {r} 0 1 0 {x + 2 * r} {cy} A{r} {r} 0 1 0 {x} {cy}'
    x = x + 2 * r + s + gap
    ocx = x + r
    o = f'M{x} {cy} A{r} {r} 0 1 0 {x + 2 * r} {cy} A{r} {r} 0 1 0 {x} {cy}'
    return w, e, b1, b2, o, x + 2 * r + s / 2, (ocx, cy, r)


def N1(ink, acc, anim=True, bg=DARK):
    w, e, b1, b2, o, right, (ocx, cy, r) = loop_parts()
    spin = f'<g class="{"lg-draw" if anim else ""}">' + stroke(o, acc, S1) + '</g>'
    return (stroke(w, ink, S1) + stroke(e, ink, S1) + stroke(b1, ink, S1) + stroke(b2, ink, S1) + spin, f'-40 -770 {right + 80} 830')


def N1_icon(ink, acc, bg):
    rw, s = 132, S1
    w = (f'M0 -404 V-178 A{rw} {rw} 0 0 0 {2 * rw} -178 V-404 M{2 * rw} -178 A{rw} {rw} 0 0 0 {4 * rw} -178 V-404')
    k = 1.18
    return (f'<rect x="-500" y="-500" width="1000" height="1000" rx="230" fill="{bg}"/>'
            f'<g transform="translate({-2 * rw * k:.1f} {225 * k + 20:.1f}) scale({k})">' + stroke(w, acc, s) + '</g>')


# ---------------- N2 · Ligature: one heavy line writes "wb", the bowl of the b is lime
S2 = 150


def lig(ink, acc, x0=0, cls=''):
    s = S2; top, base = -(496 - s / 2), -s / 2
    rw = 118; cupc = base - rw
    asc = -(760 - s / 2)
    x = x0 + s / 2
    w = (f'M{x} {top} V{cupc} A{rw} {rw} 0 0 0 {x + 2 * rw} {cupc} V{top} '
         f'M{x + 2 * rw} {cupc} A{rw} {rw} 0 0 0 {x + 4 * rw} {cupc} V{asc}')
    bx = x + 4 * rw
    r = abs(top - base) / 2; cy = (top + base) / 2
    bowl = f'M{bx} {cy} A{r} {r} 0 1 0 {bx + 2 * r} {cy} A{r} {r} 0 1 0 {bx} {cy}'
    return f'<g class="{cls}">' + stroke(bowl, acc, s) + '</g>' + stroke(w, ink, s), bx + 2 * r + s / 2


def N2(ink, acc, anim=True, bg=DARK):
    m, mw = lig(ink, acc, 0, 'lg-pop' if anim else '')
    k = 1.12
    d, ww = word('webbo', mw * k + 210, -20, 500)
    return (f'<g transform="scale({k})">{m}</g>' + f'<rect x="{mw * k + 95:.0f}" y="-640" width="12" height="680" fill="{ink}" opacity=".25"/>' + f'<path d="{d}" fill="{ink}"/>', f'-40 -880 {ww + 90} 940')


def N2_icon(ink, acc, bg):
    m, mw = lig(ink, acc, 0)
    k = 0.92
    return (f'<rect x="-500" y="-500" width="1000" height="1000" rx="230" fill="{bg}"/>'
            f'<g transform="translate({-mw * k / 2:.1f} {380 * k:.1f}) scale({k})">' + m + '</g>')


# ---------------- N3 · Fold: a W made of two overlapping V's; where they cross, the colour flips
def fold(ink, acc, x0=0, h=520, cls='', bg=DARK, uid='f'):
    # one heavy W line; it turns lime from the middle peak on, like a page folding over
    Wd, th = 1.22 * h, 0.25 * h
    pts = [(th * .42, -h * 1.2), (Wd * .25, 0), (Wd * .5, -h * .66), (Wd * .75, 0), (Wd - th * .42, -h * 1.2)]
    d = 'M' + ' L'.join(f'{x0 + x:.1f} {y:.1f}' for x, y in pts)
    line = lambda col: f'<path d="{d}" fill="none" stroke="{col}" stroke-width="{th:.1f}" stroke-linejoin="miter" stroke-miterlimit="8"/>'
    mid = x0 + Wd * .5
    return (f'<defs><clipPath id="ft{uid}"><rect x="{x0 - th}" y="{-h}" width="{Wd + 2 * th}" height="{h + th}"/></clipPath>'
            f'<clipPath id="fl{uid}"><rect x="{x0 - th}" y="{-h}" width="{mid - x0 + th:.1f}" height="{h + th}"/></clipPath>'
            f'<clipPath id="fr{uid}"><rect x="{mid:.1f}" y="{-h}" width="{Wd:.1f}" height="{h + th}"/></clipPath></defs>'
            f'<g clip-path="url(#ft{uid})"><g clip-path="url(#fl{uid})">{line(ink)}</g><g class="{cls}" clip-path="url(#fr{uid})">{line(acc)}</g></g>', x0 + Wd)


def N3(ink, acc, anim=True, bg=DARK):
    m, mw = fold(ink, acc, 0, 640, '', bg, 'a' + ink[1:3] + acc[1:3])
    d, ww = word('webbo', mw + 110)
    return (m + f'<path d="{d}" fill="{ink}"/>', f'-40 -760 {ww + 90} 820')


def N3_icon(ink, acc, bg):
    m, mw = fold(ink, acc, 0, 560, '', bg, 'i' + ink[1:3] + acc[1:3] + bg[1:3])
    return (f'<rect x="-500" y="-500" width="1000" height="1000" rx="230" fill="{bg}"/>'
            f'<g transform="translate({-mw / 2:.1f} 280)">' + m + '</g>')


# ---------------- N4 · Select: the wordmark sits in a design-tool selection box with handles
def select_box(x0, y0, x1, y1, acc, sw, hs, bg):
    hh = hs / 2
    out = f'<rect x="{x0}" y="{y0}" width="{x1 - x0}" height="{y1 - y0}" fill="none" stroke="{acc}" stroke-width="{sw}"/>'
    for (x, y) in ((x0, y0), (x1, y0), (x0, y1), (x1, y1)):
        out += f'<rect x="{x - hh}" y="{y - hh}" width="{hs}" height="{hs}" fill="{bg}" stroke="{acc}" stroke-width="{sw}"/>'
    return out


def cursor(x, y, sc, fill, edge):
    d = 'M0 0 L0 300 L78 226 L130 340 L184 316 L132 204 L236 204 Z'
    return f'<g transform="translate({x} {y}) scale({sc})"><path d="{d}" fill="{fill}" stroke="{edge}" stroke-width="22" stroke-linejoin="round"/></g>'


def N4(ink, acc, anim=True, bg=DARK):
    d, ww = word('webbo')
    pad = 90
    box = select_box(-pad, -760, ww + pad, 120, acc, 16, 64, bg)
    cur = cursor(ww + pad - 40, 70, .82, acc, bg)
    return (f'<path d="{d}" fill="{ink}"/><g class="{"lg-sel" if anim else ""}">{box}</g>' + cur, f'{-pad - 60} -830 {ww + 2 * pad + 220} 1260')


def N4_icon(ink, acc, bg):
    F = FONTS[700]; GS = F.getGlyphSet(); CM = F.getBestCmap()
    pen = SVGPathPen(GS); GS[CM[ord('w')]].draw(TransformPen(pen, (1, 0, 0, -1, 0, 0)))
    return (f'<rect x="-500" y="-500" width="1000" height="1000" rx="230" fill="{bg}"/>'
            + select_box(-330, -300, 330, 300, acc, 14, 58, bg)
            + f'<g transform="translate(-275 168) scale(.70)"><path d="{pen.getCommands()}" fill="{ink}"/></g>'
            + cursor(250, 230, .62, acc, bg))


# ---------------- N5 · Switch: the last o is a switch turned on
SW_DROP = 8
def switch(x, acc, ink, bg, anim, h=420):
    w = h * 1.72
    r = h / 2
    kn = r - 52
    cls = 'lg-knob' if anim else ''
    drop = SW_DROP  # the switch sits on the baseline like the round letters (a hair of overshoot)
    return (f'<rect x="{x}" y="{-h + drop}" width="{w:.1f}" height="{h}" rx="{r}" fill="{acc}"/>'
            f'<circle class="{cls}" cx="{x + w - r:.1f}" cy="{-h / 2 + drop}" r="{kn}" fill="{bg}"/>', x + w)


def N5(ink, acc, anim=True, bg=DARK):
    d, ww = word('webb')
    sw, right = switch(ww + 40, acc, ink, bg, anim)
    return (f'<path d="{d}" fill="{ink}"/>' + sw, f'-40 -760 {right + 90} 820')


def N5_icon(ink, acc, bg):
    h = 380; w = h * 1.72
    return (f'<rect x="-500" y="-500" width="1000" height="1000" rx="230" fill="{bg}"/>'
            + f'<g transform="translate({-w / 2:.1f} {h / 2 - SW_DROP})">' + switch(0, acc, ink, bg, False, h)[0] + '</g>')


MARKS = {
    'N1': ('Loop', 'A wordmark drawn from scratch with one even line, only circles and straight strokes. The w is two cups, the b\'s and the o share one circle, and the last o is lime: the finished site. Calm, clean and easy to own.', N1, N1_icon),
    'N2': ('Ligature', 'One bold line writes "wb": the end of the w keeps rising into the b, and the bowl of the b is lime. A real monogram for the icon, with "webbo" set beside it in a lighter weight. Feels like an agency.', N2, N2_icon),
    'N3': ('Fold', 'One heavy, sharp W that turns lime from the middle peak on, like a page folding over: half your business, half our build. Bold and geometric, with a very strong icon.', N3, N3_icon),
    'N4': ('Select', '"webbo" sits inside a selection box with corner handles and a pointer, like an object picked in a design tool. Says "we design and build" in a second, without being cheesy.', N4, N4_icon),
    'N5': ('Switch', 'The last o becomes a lime switch turned on: we switch your business on online. Friendly, memorable, and it animates nicely (the knob slides on).', N5, N5_icon),
}
