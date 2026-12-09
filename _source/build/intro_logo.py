"""Intro: the Webbo logo comes out of the explosion instead of the four hero cards.
Runs after hero_live.py / work_alt.py and patches the built canvas files.
  IV = 'A' lands in the nav · 'B' crowns the headline · 'C' giant watermark · 'D' switch flicks on, letters follow, then the nav
  LOGO = 'switch' (current) or 'dot' (the old webbo• wordmark; also puts the old logo back in the header and footer)
"""
import os, re, sys
sys.path.insert(0, '/home/claude/webbo-build')
from logos2 import word, LIME, INK
_hl = open('/home/claude/webbo-build/hero_live.py').read()
T = float(re.search(r'^T = ([\d.]+)', _hl, re.M).group(1))  # explosion moment, read from hero_live.py (importing it would rebuild the files)

OUT = '/home/claude/webbo-canvas/project/'
IV = os.environ.get('IV', 'E')            # live: E (the blast writes the word)
LOGO = os.environ.get('LOGO', 'switch')
LSTYLE = os.environ.get('LSTYLE', 'thrown')  # E only: 'forged' (each letter flashes in white-hot) or 'thrown' (the blast flings it into place)
f = lambda x: '%.2fs' % x

# ---------- the big logo ----------
def big_switch(h_px):
    d, ww = word('webb')
    hh, w = 420, 420 * 1.72
    r, kn, drop = hh / 2, 420 / 2 - 52, 8
    x0 = ww + 40
    vb = '-40 -760 %.1f 820' % (x0 + w + 90 + 40)
    width = h_px * (x0 + w + 130) / 820
    svg = ('<svg viewBox="%s" width="%.1f" height="%.1f" style="display: block; overflow: visible">' % (vb, width, h_px) +
           '<path class="hh-lgw" d="%s" fill="%s"></path>' % (d, INK) +
           '<rect class="hh-lgp" x="%.1f" y="%.1f" width="%.1f" height="%d" rx="%.1f" fill="%s"></rect>' % (x0, -hh + drop, w, hh, r, LIME) +
           '<circle class="hh-lgk" cx="%.1f" cy="%.1f" r="%.1f" fill="#09090B"></circle></svg>' % (x0 + w - r, -hh / 2 + drop, kn))
    return svg, width, h_px


def big_letters(h_px, fid='hh-lgf'):
    """The Switch logo with each letter of "webb" as its own path, plus a ring per letter and the switch as its own group (E)."""
    text, track = 'webb', -30
    d, ww = word(text)
    hh, w = 420, 420 * 1.72
    r, kn, drop = hh / 2, 420 / 2 - 52, 8
    x0 = ww + 40
    W = x0 + w + 90 + 40
    vb = '-40 -760 %.1f 820' % W
    width = h_px * (x0 + w + 130) / 820
    cx, cy = -40 + W / 2, -350
    out = ''
    for i, ch in enumerate(text):
        st = 0 if i == 0 else word(text[:i])[1] + track
        adv = word(ch)[1]
        lx, ly = st + adv / 2, -300
        dl = word(ch, x=st)[0]
        sty = 'style="--i: %d; --fx: %.1fpx; --fy: %.1fpx"' % (i, cx - lx, cy - ly)
        out += ('<circle class="hh-lgr" %s cx="%.1f" cy="%.1f" r="150" fill="none" stroke="%s" stroke-width="10"></circle>' % (sty, lx, ly, LIME) +
                '<g class="hh-lgg" %s><path class="hh-lgh" d="%s" fill="%s" stroke="%s" stroke-width="34" stroke-linejoin="round" filter="url(#%s)"></path>' % (sty, dl, LIME, LIME, fid) +
                '<path class="hh-lgl" d="%s" fill="%s"></path></g>' % (dl, INK))
    sx = x0 + w / 2
    out += ('<g class="hh-lgs" style="--fx: %.1fpx; --fy: 0px">' % (cx - sx) +
            '<rect class="hh-lgp" x="%.1f" y="%.1f" width="%.1f" height="%d" rx="%.1f" fill="%s"></rect>' % (x0, -hh + drop, w, hh, r, LIME) +
            '<circle class="hh-lgk" cx="%.1f" cy="%.1f" r="%.1f" fill="#09090B"></circle></g>' % (x0 + w - r, -hh / 2 + drop, kn))
    # the blur filter itself is made by script (ilMount): the board would lowercase <feGaussianBlur> and break it
    return '<svg viewBox="%s" width="%.1f" height="%.1f" style="display: block; overflow: visible">%s</svg>' % (vb, width, h_px, out)


def shift_switch(h_px):
    d, ww = word('webb'); w = 420 * 1.72; x0 = ww + 40
    vbw = x0 + w + 130; scale = h_px / 820
    return -((x0 + w / 2) - (-40 + vbw / 2)) * scale


def big_dot(fs):
    dz, mt = round(fs / 3), round(fs * .4)
    html = ('<span style="display: inline-flex; align-items: center; gap: %dpx; font-family: \'Space Grotesk\', sans-serif; font-size: %dpx; font-weight: 700; letter-spacing: -.04em; line-height: 1; color: #F4F4F0; white-space: nowrap">'
            '<span class="hh-lgw">webbo</span><span class="hh-lgk" style="width: %dpx; height: %dpx; border-radius: 50%%; background: #C8FF3D; margin-top: %dpx"></span></span>' % (round(fs / 15), fs, dz, dz, mt))
    return html


KN = 302.4  # how far the knob travels, in logo units (off -> on)
CSS = '''
.hh-lgA{position:absolute;left:0;top:0;width:0;height:0}
.hh-lgT{position:absolute;left:0;top:0;width:0;height:0;pointer-events:none;will-change:transform,opacity}
.hh-lgC{position:absolute;left:0;top:0;transform:translate(-50%,-50%)}
.hh-lgB{transform-origin:50% 50%;will-change:transform,opacity,filter}
@keyframes hh-lgb{0%{opacity:0;transform:scale(.2);filter:blur(16px)}60%{opacity:1;transform:scale(1.08);filter:blur(0)}100%{opacity:1;transform:scale(1);filter:blur(0)}}
@keyframes hh-lgk{from{transform:translateX(-''' + str(KN) + '''px)}to{transform:none}}
@keyframes hh-lgp{from{fill:#3A3A44}to{fill:#C8FF3D}}
@keyframes hh-lgd{0%{transform:scale(0)}55%{transform:scale(1.8);box-shadow:0 0 0 0 rgba(200,255,61,.7)}100%{transform:scale(1);box-shadow:0 0 0 24px rgba(200,255,61,0)}}
@keyframes hh-lgwd{from{opacity:0;transform:translateX(-14%);filter:blur(8px)}to{opacity:1;transform:none;filter:blur(0)}}
@keyframes hh-lgta{0%{transform:none;opacity:1}37%{transform:translate(var(--lx),var(--ly)) scale(var(--ls));opacity:1}85%{transform:translate(var(--lx),var(--ly)) scale(var(--ls));opacity:1}100%{transform:translate(var(--lx),var(--ly)) scale(var(--ls));opacity:0}}
@keyframes hh-lgtd{0%{transform:none;opacity:1}48%{transform:translate(var(--lx),var(--ly)) scale(var(--ls));opacity:1}82%{transform:translate(var(--lx),var(--ly)) scale(var(--ls));opacity:1}100%{transform:translate(var(--lx),var(--ly)) scale(var(--ls));opacity:0}}
@keyframes hh-lgtb{from{transform:none}to{transform:translate(var(--lx),var(--ly)) scale(var(--ls))}}
@keyframes hh-lgtc{0%{transform:none;opacity:1}100%{transform:translate(var(--lx),var(--ly)) scale(var(--ls));opacity:.075}}
.hh-lgk{transform-box:fill-box}
'''
ANIM = {
    # burst, knob/dot, word, travel  -> (delay, duration, extra)
    'A': dict(b=(T, .55), k=(T + .12, .45), w=None, t=('hh-lgta', T + .55, 1.9, 'cubic-bezier(.7,0,.2,1)')),
    'B': dict(b=(T, .55), k=(T + .12, .45), w=None, t=('hh-lgtb', T + .55, .75, 'cubic-bezier(.7,0,.2,1)')),
    'C': dict(b=(T, .55), k=(T + .12, .45), w=None, t=('hh-lgtc', T + .5, 1.2, 'cubic-bezier(.6,0,.2,1)')),
    # D, slowed down: the switch pops in OFF and holds a beat, flicks ON, "webb" slides in, the whole logo holds, then glides to the menu
    'D': dict(b=(T, .75), k=(T + .5, .7), w=(T + 1.15, .75), t=('hh-lgtd', T + 2.05, 2.1, 'cubic-bezier(.65,0,.25,1)')),
    # E: the blast writes the word: w, e, b, b one by one, then the switch pops in as the "o" and flicks on, then it glides to the menu
    'E': dict(b=None, l=(T + .32, .17), s=(T + 1.06, .55), k=(T + 1.42, .6), w=None, t=('hh-lgtd', T + 2.05, 2.1, 'cubic-bezier(.65,0,.25,1)')),
}[IV]


HOLD = 1.9 if IV in ('D', 'E') else 0
# E: once the logo leaves, the rest of the hero lands quickly (the gaps between reveals shrink to this share)
COMP = .6 if IV == 'E' else 1


def hold_reveals(s):
    """Push back the hero's after-blast reveals (headline, eyebrow, picker, buttons, motto, menu, WhatsApp button) by HOLD."""
    if not HOLD: return s
    after = T + .6  # every reveal starts after this; the blast itself (flash, shake) is earlier
    n = [0]
    def bump(m):
        v = float(m.group(2))
        if v < after or v > T + 3: return m.group(0)
        n[0] += 1
        nv = T + .62 + HOLD + (v - (T + .62)) * COMP
        return m.group(1) + ('%.2f' % nv).rstrip('0').rstrip('.') + 's'
    s = re.sub(r'(animation-delay: ?)(\d+(?:\.\d+)?)s', bump, s)
    assert n[0] == 7, n[0]  # eyebrow, address bar (hidden variant), main button, second button, ticks (5 inline) + menu + WhatsApp button (CSS)
    for a, b in [('T + .62 + (n++)', 'T + .62 + %s + (n++)' % HOLD),
                 ('(%s + 2.4) * 1000' % T, '(%s + %s) * 1000' % (T, 2.4 + HOLD)),
                 # the page holds still until the hero's buttons are in, then scrolling is free
                 ('(%s + 3) * 1000' % T, '(%s + %s) * 1000' % (T, round(3 + HOLD if COMP == 1 else .62 + HOLD + (1.94 - .62) * COMP + .05, 2)))]:
        assert s.count(a) == 1, a
        s = s.replace(a, b)
    return s


def css_letters(a):
    l0, gap = a['l']; s0, sdu = a['s']; k0, kdu = a['k']
    s = '.hh-lgg,.hh-lgr,.hh-lgs{transform-box:fill-box;transform-origin:50% 50%}'
    # each letter's own start time: one after another (the letter, its glow and its ring move together)
    s += '.hh-lgg,.hh-lgg .hh-lgl,.hh-lgg .hh-lgh,.hh-lgr{animation-delay:calc(%.3fs + var(--i) * %.3fs) !important}' % (l0, gap)
    if LSTYLE == 'thrown':
        s += '@keyframes hh-lgg{0%{opacity:0;transform:translate(var(--fx),var(--fy)) scale(.12)}12%{opacity:1}60%{transform:scale(1.07)}100%{opacity:1;transform:none}}'
        s += '.hh-lgg{animation:hh-lgg .6s cubic-bezier(.2,.9,.3,1.1) both}'
    else:
        s += '@keyframes hh-lgg{0%{opacity:0;transform:scale(1.45)}30%{opacity:1;transform:scale(.97)}100%{opacity:1;transform:none}}'
        s += '.hh-lgg{animation:hh-lgg .55s cubic-bezier(.2,.9,.3,1) both}'
    s += '@keyframes hh-lgl{0%{fill:#FFFFFF}40%{fill:#F7FFD6}100%{fill:#F4F4F0}}.hh-lgg .hh-lgl{animation:hh-lgl .9s ease-out both}'
    s += '@keyframes hh-lgh{0%{opacity:0}18%{opacity:.95}100%{opacity:0}}.hh-lgg .hh-lgh{animation:hh-lgh 1s ease-out both}'
    s += '@keyframes hh-lgr{0%{opacity:0;transform:scale(.2);stroke-width:18}6%{opacity:.95}100%{opacity:0;transform:scale(2.3);stroke-width:2}}'
    s += '.hh-lgr{animation:hh-lgr .7s cubic-bezier(.1,.8,.3,1) both}'
    # the switch: pops in OFF as the "o", then flicks ON
    if LSTYLE == 'thrown':
        s += '@keyframes hh-lgs{0%{opacity:0;transform:translate(var(--fx),var(--fy)) scale(.12)}60%{opacity:1;transform:scale(1.08)}100%{opacity:1;transform:none}}'
    else:
        s += '@keyframes hh-lgs{0%{opacity:0;transform:scale(.3)}60%{opacity:1;transform:scale(1.08)}100%{opacity:1;transform:none}}'
    s += '.hh-lgs{animation:hh-lgs %s cubic-bezier(.2,1.2,.4,1) %s both}' % (f(sdu), f(s0))
    s += '.hh-lgB .hh-lgk{animation:hh-lgk %s cubic-bezier(.34,1.56,.64,1) %s both}' % (f(kdu), f(k0))
    s += '.hh-lgB .hh-lgp{animation:hh-lgp %s ease %s both}' % (f(kdu), f(k0))
    name, d, du, ease = a['t']
    s += '.hh-lgT{animation:%s %s %s %s both}' % (name, f(du), ease, f(d))
    allc = '.hh-lgT,.hh-lgg,.hh-lgg .hh-lgl,.hh-lgg .hh-lgh,.hh-lgr,.hh-lgs,.hh-lgB .hh-lgk,.hh-lgB .hh-lgp'
    s += ','.join('.hh-skip ' + c for c in allc.split(',')) + '{animation-delay:-60s !important}'
    s += '@media (prefers-reduced-motion:reduce){' + allc + '{animation-delay:-60s !important}}'
    return s


def css():
    a = ANIM
    s = CSS
    if IV == 'E':
        return s + css_letters(a)
    s += '.hh-lgB{animation:hh-lgb %s cubic-bezier(.2,1.2,.4,1) %s both}' % (f(a['b'][1]), f(a['b'][0]))
    if LOGO == 'switch':
        s += '.hh-lgB .hh-lgk{animation:hh-lgk %s cubic-bezier(.34,1.56,.64,1) %s both}' % (f(a['k'][1]), f(a['k'][0]))
        s += '.hh-lgB .hh-lgp{animation:hh-lgp %s ease %s both}' % (f(a['k'][1]), f(a['k'][0]))
    else:
        s += '.hh-lgB .hh-lgk{animation:hh-lgd %s cubic-bezier(.34,1.56,.64,1) %s both}' % (f(a['k'][1] + .1), f(a['k'][0] + .1))
    if a['w']:
        s += '@keyframes hh-lgsh{from{transform:translateX(var(--sh))}to{transform:none}}'
        s += '.hh-lgB > svg,.hh-lgB > span{animation:hh-lgsh %s cubic-bezier(.16,1,.3,1) %s both}' % (f(a['w'][1]), f(a['w'][0]))
        s += '.hh-skip .hh-lgB > svg,.hh-skip .hh-lgB > span{animation-delay:-60s !important}'
        s += '.hh-lgB .hh-lgw{animation:hh-lgwd %s cubic-bezier(.16,1,.3,1) %s both;transform-box:fill-box}' % (f(a['w'][1]), f(a['w'][0]))
    name, d, du, ease = a['t']
    s += '.hh-lgT{animation:%s %s %s %s both}' % (name, f(du), ease, f(d))
    # returning visitors / skip: jump straight to the end
    s += '.hh-skip .hh-lgT,.hh-skip .hh-lgB,.hh-skip .hh-lgB .hh-lgk,.hh-skip .hh-lgB .hh-lgp,.hh-skip .hh-lgB .hh-lgw{animation-delay:-60s !important}'
    if IV == 'B':
        s += '.hh-crownE{display:none !important}'
    s += '@media (prefers-reduced-motion:reduce){.hh-lgT,.hh-lgB,.hh-lgB .hh-lgk,.hh-lgB .hh-lgp,.hh-lgB .hh-lgw{animation-delay:-60s !important}}'
    return s


JS = r'''
  ilMeasure() {
    try {
      const T = document.querySelector('.hh-lgT'), A = document.querySelector('.hh-lgA'), C = document.querySelector('.hh-lgC');
      if (!T || !A || !C) return;
      const box = A.parentElement; let hk = parseFloat(getComputedStyle(box).getPropertyValue('--hk')); if (!hk || isNaN(hk)) hk = 1;
      const a = A.getBoundingClientRect(); const ax = a.left, ay = a.top;
      const iv = '__IV__';
      let tgt = null, sy = 0;
      if (iv === 'B') tgt = document.querySelector('.hh-crown');
      else if (iv === 'C') tgt = document.querySelector('#top h1');
      else { tgt = document.querySelector('nav [aria-label="Webbo"], nav .hh-navlogo');
        const nav = tgt && tgt.closest('nav'); if (nav) { const tf = getComputedStyle(nav).transform; if (tf && tf !== 'none') { try { sy = new DOMMatrix(tf).m42; } catch (e) {} } } }
      if (!tgt) return;
      const r = tgt.getBoundingClientRect(); const w0 = C.offsetWidth || 1;
      let ls = (r.width / w0) / hk;
      if (iv === 'B') ls = (r.height / (C.offsetHeight || 1)) / hk;
      if (iv === 'C') ls = Math.min(r.width * 1.08 / w0, 3.2) / hk;
      const cx = r.left + r.width / 2, cy = r.top + r.height / 2 - sy;
      T.style.setProperty('--lx', ((cx - ax) / hk).toFixed(1) + 'px'); T.style.setProperty('--ly', ((cy - ay) / hk).toFixed(1) + 'px'); T.style.setProperty('--ls', ls.toFixed(4));
    } catch (e) {}
  }
  ilMount() {
    try {
      if (!document.getElementById('hh-lgf')) {
        const NS = 'http://www.w3.org/2000/svg', v = document.createElementNS(NS, 'svg'), fl = document.createElementNS(NS, 'filter'), bl = document.createElementNS(NS, 'feGaussianBlur');
        v.setAttribute('aria-hidden', 'true'); v.setAttribute('width', '0'); v.setAttribute('height', '0'); v.style.cssText = 'position:absolute;width:0;height:0;overflow:hidden';
        fl.setAttribute('id', 'hh-lgf'); fl.setAttribute('x', '-60%'); fl.setAttribute('y', '-60%'); fl.setAttribute('width', '220%'); fl.setAttribute('height', '220%');
        bl.setAttribute('stdDeviation', '26'); fl.appendChild(bl); v.appendChild(fl); document.body.appendChild(v);
      }
    } catch (e) {}
    this.ilM = () => this.ilMeasure();
    this.ilM(); setTimeout(this.ilM, 300); try { document.fonts && document.fonts.ready.then(this.ilM); } catch (e) {}
    window.addEventListener('resize', this.ilM);
  }
'''


def logo_node(phone):
    hp = 64 if phone else 150
    if IV == 'E':
        inner = big_letters(hp); sh = 0
    elif LOGO == 'switch':
        svg, w, h = big_switch(hp)
        inner = svg; sh = shift_switch(hp)
    else:
        inner = big_dot(hp); sh = -hp * 1.45  # the dot sits about this far right of the wordmark's centre
    return ('<div class="hh-lgA"></div><div class="hh-lgT" aria-hidden="true"><div class="hh-lgC"><div class="hh-lgB" style="--sh: %.1fpx">' % sh + inner + '</div></div></div>')


def drop_for(t, key):
    tag = '<sc-for list="{{ ' + key + ' }}"'
    i = t.index(tag); j = i; depth = 0
    while True:
        o = t.find('<sc-for', j); c = t.find('</sc-for>', j)
        if o != -1 and o < c: depth += 1; j = o + 7
        else:
            depth -= 1; j = c + len('</sc-for>')
            if depth == 0: break
    return t[:i], t[j:]


OLD_DOT = {'Main.dc.html': ['webbo<span style="width: 10px; height: 10px; border-radius: 50%; background: #C8FF3D; margin-top: 12px"></span>',
                            'webbo<span style="width: 7px; height: 7px; border-radius: 50%; background: #C8FF3D; margin-top: 8px"></span>'],
           'HomePhone.dc.html': ['webbo<span style="width: 8px; height: 8px; border-radius: 50%; background: #C8FF3D; margin-top: 10px"></span>'] * 2}


def patch(name, phone):
    p = OUT + name
    s = open(p).read()
    assert 'ilMeasure' not in s, name + ' already patched'
    # 1) no more hero cards: the logo takes their place in the blast
    a, b = drop_for(s, 'hh.cards')
    s = a + logo_node(phone) + b
    # 2) styles
    s = s.replace('</style>\n</helmet>', css() + '\n</style>\n</helmet>', 1)
    # 3) the old dot logo in the header and footer, if that's the one being tried
    if LOGO == 'dot':
        pat = re.compile(r'<svg viewBox="[^"]*" width="[\d.]+" height="[\d.]+" role="img" aria-label="Webbo" style="display: block">.*?</svg>', re.S)
        olds = iter(OLD_DOT[name])
        s, n = pat.subn(lambda m: next(olds), s)
        assert n == 2, (name, n)
        # the nav logo is now text: mark it so the intro can find where to land
        k = s.index('<nav class="hh-nav'); e = s.index(OLD_DOT[name][0], k)
        s = s[:e] + '<span class="hh-navlogo" style="display: inline-flex; align-items: center; gap: inherit">' + OLD_DOT[name][0] + '</span>' + s[e + len(OLD_DOT[name][0]):]
    # 4) B: the logo settles above the headline, in place of the small "WEB STUDIO · DHAKA" line
    if IV == 'B':
        eb = re.compile(r'(<span class="hh-up" style="animation-delay: [\d.]+s; font-size: 1[13]px; font-weight: 600; letter-spacing: \.1[68]em; color: #C8FF3D">\{\{t\.eyebrow\}\}</span>)')
        m = eb.search(s); assert m, name
        crown_h = 34 if phone else 48
        if LOGO == 'switch':
            _, w, h = big_switch(crown_h)
        else:
            w, h = crown_h * 3.25, crown_h
        crown = '<span class="hh-crown" aria-hidden="true" style="display: block; width: %.0fpx; height: %dpx%s"></span>' % (w, h, '' if not phone else '')
        s = s[:m.start()] + crown + m.group(1).replace('class="hh-up"', 'class="hh-up hh-crownE"') + s[m.end():]
        if not phone:
            s = s.replace("margin: 22px 0 0; font-family: 'Space Grotesk'", "margin: 26px 0 0; font-family: 'Space Grotesk'", 1)
    # 4b) phone: no more fixed 900px hero (the hero cards used to fill the bottom); it fits its content, and the intro may spill below it
    if phone:
        a0 = 'height: 900px; clip-path: inset(-160px 0 -90px 0)'
        assert s.count(a0) == 1, 'phone hero height'
        s = s.replace(a0, 'padding-bottom: 20px; clip-path: inset(-160px 0 -120vh 0)')
    # 5) D: the rest of the hero waits for the logo
    s = hold_reveals(s)
    # 6) script
    s = s.replace('class Component extends DCLogic {\n', 'class Component extends DCLogic {\n' + JS.replace('__IV__', IV), 1)
    s = s.replace('  componentDidMount() {\n', '  componentDidMount() {\n    this.ilMount();\n', 1)
    s = s.replace('  componentWillUnmount() { ', '  componentWillUnmount() { try { window.removeEventListener(\'resize\', this.ilM); } catch (e) {} ', 1)
    open(p, 'w').write(s)
    print(name, IV, LOGO, len(s))


if __name__ == '__main__':
    patch('Main.dc.html', False)
    patch('HomePhone.dc.html', True)
