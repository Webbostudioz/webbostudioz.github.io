# Generates the four new hero mockup boards for the Webbo canvas.
import re, os
OUT = '/home/claude/webbo-canvas/project/'
GRAIN = '''.grain{background-image:url("data:image/svg+xml;utf8,<svg xmlns='http://www.w3.org/2000/svg' width='180' height='180'><filter id='n'><feTurbulence type='fractalNoise' baseFrequency='.9' numOctaves='2' stitchTiles='stitch'/><feColorMatrix values='0 0 0 0 1  0 0 0 0 1  0 0 0 0 1  0 0 0 .9 0'/></filter><rect width='100%' height='100%' filter='url(%23n)'/></svg>");background-size:180px 180px}'''
IMG = ('.f1{background-image:url(/_blob/cdec1e2e63cdb892a36d6d44623510f9)}.f2{background-image:url(/_blob/f19dd3d010331b01636842fcd573bddb)}'
       '.f3{background-image:url(/_blob/05ae1f1ea83498f8cf99d9f03b08c58d)}.f4{background-image:url(/_blob/c96da20a7351ce7971a387be4d758819)}'
       '.m1{background-image:url(/_blob/86eb0040a5660c9521ea2d6dcc344da2)}.m3{background-image:url(/_blob/3ebf2eb1741220d1c4c6e2ed9ae12929)}.m4{background-image:url(/_blob/bf254643b719b10f312aafe4fe921ac5)}'
       '.full{background-size:100% auto;background-position:50% 0;background-repeat:no-repeat;background-color:#141419;animation:pan 12s ease-in-out .6s infinite alternate}'
       '@keyframes pan{from{background-position:50% 0}to{background-position:50% 100%}}')
BASE = ('body{margin:0;background:#09090B}*{box-sizing:border-box}a{color:#F4F4F0}a:hover{color:#C8FF3D}' + GRAIN + IMG +
        '.pl{display:inline-flex;align-items:center;gap:8px;min-height:44px;padding:0 18px;border-radius:999px;border:1px solid #2E2E36;background:rgba(20,20,25,.6);color:#C9C9CF;font:500 15px Inter,sans-serif;cursor:pointer;transition:border-color .3s,color .3s,background .3s}'
        '.pl:hover{border-color:#4A4A55;color:#F4F4F0}.pl[aria-pressed="true"]{border-color:#C8FF3D;color:#F4F4F0;background:rgba(200,255,61,.08)}'
        '.cta{display:inline-flex;align-items:center;gap:8px;min-height:56px;padding:0 28px;border-radius:999px;background:#C8FF3D;color:#0B0B0E !important;text-decoration:none;font:600 16px Inter,sans-serif;box-shadow:0 10px 40px rgba(200,255,61,.18);transition:transform .3s}'
        '.cta:hover{transform:translateY(-2px)}'
        '.rp{position:absolute;z-index:9;display:inline-flex;align-items:center;gap:8px;min-height:40px;padding:0 16px;border-radius:999px;border:1px solid #2E2E36;background:rgba(14,14,18,.85);color:#C9C9CF;font:500 13px Inter,sans-serif;cursor:pointer}'
        '.rp:hover{color:#F4F4F0;border-color:#4A4A55}'
        '@media (prefers-reduced-motion: reduce){*{animation-duration:.01ms !important;animation-delay:0s !important;transition:none !important}}')
FONTS = '<link rel="preconnect" href="https://fonts.googleapis.com">\n<link href="https://fonts.googleapis.com/css2?family=Space+Grotesk:wght@500;600;700&family=Inter:wght@400;500;600&family=Anton&family=Fraunces:ital,wght@1,600&display=swap" rel="stylesheet">'

NAV = '''<nav aria-label="Main" class="nv" style="position: relative; z-index: 6; padding: 28px 56px; display: flex; align-items: center; justify-content: space-between; gap: 24px">
    <a href="#top" style="display: inline-flex; align-items: center; gap: 2px; text-decoration: none; font-family: 'Space Grotesk', sans-serif; font-size: 30px; font-weight: 700; letter-spacing: -.04em">webbo<span style="width: 9px; height: 9px; border-radius: 50%; background: #C8FF3D; margin-top: 12px"></span></a>
    <div style="display: flex; align-items: center; gap: 30px">
      <a href="#work" style="font-size: 15px; color: #C9C9CF; text-decoration: none">Work</a>
      <a href="#services" style="font-size: 15px; color: #C9C9CF; text-decoration: none">Services</a>
      <a href="#process" style="font-size: 15px; color: #C9C9CF; text-decoration: none">Process</a>
      <a href="#faq" style="font-size: 15px; color: #C9C9CF; text-decoration: none">FAQ</a>
      <span style="display: inline-flex; padding: 3px; border-radius: 999px; border: 1px solid #2A2A33; background: #111116"><span style="padding: 8px 14px; border-radius: 999px; background: #F4F4F0; color: #0B0B0E; font-size: 13px; font-weight: 600">EN</span><span style="padding: 8px 14px; color: #9A9AA3; font-size: 13px; font-weight: 600">বাং</span></span>
      <a href="https://wa.me/8801998076384" class="cta" style="min-height: 48px; padding: 0 22px; font-size: 15px; box-shadow: none">Chat on WhatsApp</a>
    </div>
  </nav>'''

def dup(kfs):
    """kfs: {cls: (keyframes body, extra css for the class)} -> css with p1/p2 copies so a class swap replays them."""
    css = ''
    for c, (body, extra) in kfs.items():
        css += '.%s{%s}' % (c, extra)
        for n in (1, 2):
            css += '@keyframes %s%d{%s}.p%d .%s{animation-name:%s%d}' % (c, n, body, n, c, c, n)
    return css

def page(title, css, body, script, w=1440, h=860):
    return f'''<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<title>{title}</title>
<script src="./support.js"></script>
</head>
<body>
<x-dc>
<helmet>
{FONTS}
<style>
{BASE}
{css}
</style>
</helmet>
{body}
</x-dc>
<script type="text/x-dc" data-dc-script data-props='{{"$preview":{{"width":{w},"height":{h}}}}}'>
{script}
</script>
</body>
</html>
'''

PICKS_JS = '''    const B = [
      { k: 'shop', label: 'A shop', line: 'An online shop with bKash, Nagad, card and cash on delivery.' },
      { k: 'cafe', label: 'A café', line: 'A menu people can order from, with table booking.' },
      { k: 'event', label: 'An event', line: 'Tickets, access codes and QR check-in at the door.' },
      { k: 'creator', label: "I'm a creator", line: 'A portfolio that shows your Reels and stats to brands.' }
    ];'''

# ---------------------------------------------------------------- 1. Explosion
burst_css = dup({
  'spk':   ('0%{transform:rotate(var(--a)) translateX(0) scaleX(.3);opacity:0}6%{opacity:1}30%{transform:rotate(var(--a)) translateX(calc(var(--d) * .6)) scaleX(1);opacity:1}100%{transform:rotate(var(--a)) translateX(var(--d)) scaleX(.15);opacity:0}',
            'position:absolute;transform-origin:0 50%;animation-fill-mode:both;animation-timing-function:cubic-bezier(.12,.75,.25,1);will-change:transform'),
  'emb':   ('0%{opacity:0;transform:translateY(0)}20%{opacity:var(--o)}80%{opacity:var(--o)}100%{opacity:0;transform:translateY(-46px)}',
            'animation-iteration-count:infinite;animation-fill-mode:both;animation-timing-function:ease-in-out'),
  'core':  ('0%{transform:scale(0);opacity:0}12%{transform:scale(1);opacity:1}26%{transform:scale(.55)}34%{transform:scale(4);opacity:1}46%,100%{transform:scale(0);opacity:0}',
            'animation-duration:1.1s;animation-fill-mode:both;animation-timing-function:ease-in'),
  'flash': ('0%,28%{opacity:0}34%{opacity:.9}100%{opacity:0}', 'animation-duration:1.4s;animation-fill-mode:both;animation-timing-function:ease-out'),
  'ring':  ('from{transform:scale(.2);opacity:.95}to{transform:scale(26);opacity:0}', 'animation-duration:1.5s;animation-fill-mode:both;animation-timing-function:cubic-bezier(.1,.8,.3,1)'),
  'sh':    ('0%{transform:translate(-50%,-50%) scale(.1) rotate(0deg);opacity:0}5%{opacity:1}100%{transform:translate(calc(-50% + var(--dx)),calc(-50% + var(--dy))) rotate(var(--r)) scale(1);opacity:var(--o)}',
            'position:absolute;animation-duration:1.7s;animation-fill-mode:both;animation-timing-function:cubic-bezier(.06,.85,.18,1);will-change:transform'),
  'shake': ('0%,100%{transform:none}12%{transform:translate(-9px,6px)}24%{transform:translate(8px,-7px)}38%{transform:translate(-6px,-3px)}52%{transform:translate(4px,4px)}70%{transform:translate(-2px,1px)}',
            'animation-duration:.55s;animation-delay:.37s;animation-fill-mode:both'),
  'slam':  ('0%{opacity:0;transform:scale(2.1);filter:blur(14px)}55%{opacity:1;transform:scale(.95);filter:blur(0)}100%{opacity:1;transform:none;filter:blur(0)}',
            'display:inline-block;animation-duration:.75s;animation-fill-mode:both;animation-timing-function:cubic-bezier(.2,1.2,.4,1)'),
  'up':    ('from{opacity:0;transform:translateY(22px)}to{opacity:1;transform:none}', 'animation-duration:.9s;animation-fill-mode:both;animation-timing-function:cubic-bezier(.16,1,.3,1)'),
  'nv':    ('from{opacity:0;transform:translateY(-10px)}to{opacity:1;transform:none}', 'animation-duration:.8s;animation-delay:1.7s;animation-fill-mode:both;animation-timing-function:cubic-bezier(.16,1,.3,1)'),
}) + ('.dr{animation:dr var(--fd) ease-in-out 2s infinite alternate}@keyframes dr{from{transform:translate(0,0)}to{transform:translate(var(--fx),var(--fy))}}'
      '.ln{animation:ln .5s cubic-bezier(.16,1,.3,1) both}@keyframes ln{from{opacity:0;transform:translateY(8px)}to{opacity:1;transform:none}}'
      '.ln2{animation:ln2 .5s cubic-bezier(.16,1,.3,1) both}@keyframes ln2{from{opacity:0;transform:translateY(8px)}to{opacity:1;transform:none}}')

burst_body = '''<div class="{{ph}}" style="position: relative; height: 860px; background: #09090B; color: #F4F4F0; font-family: Inter, system-ui, sans-serif; overflow: hidden">
  <div aria-hidden="true" class="grain" style="position: absolute; inset: 0; opacity: .05; pointer-events: none"></div>
  <div aria-hidden="true" style="position: absolute; left: 50%; top: 52%; width: 1300px; height: 820px; margin: -410px 0 0 -650px; background: radial-gradient(closest-side, rgba(200,255,61,.11), rgba(200,255,61,0)); pointer-events: none"></div>
  ''' + NAV + '''
  <div class="shake" aria-hidden="true" style="position: absolute; inset: 0; pointer-events: none">
    <div class="flash" style="position: absolute; inset: 0; background: radial-gradient(circle at 50% 52%, rgba(244,255,214,.95), rgba(200,255,61,.28) 26%, rgba(9,9,11,0) 62%)"></div>
    <sc-for list="{{ rings }}" as="r" hint-placeholder-count="3"><div class="ring" style="position: absolute; left: 50%; top: 52%; width: 60px; height: 60px; margin: -30px; border-radius: 50%; border: 1px solid {{r.c}}; animation-delay: {{r.d}}"></div></sc-for>
    <div class="core" style="position: absolute; left: 50%; top: 52%; width: 18px; height: 18px; margin: -9px; border-radius: 50%; background: #F4FFD6; box-shadow: 0 0 30px 12px rgba(200,255,61,.8)"></div>
    <sc-for list="{{ embers }}" as="e" hint-placeholder-count="20"><i class="emb" style="position: absolute; left: {{e.x}}; top: {{e.y}}; width: {{e.z}}; height: {{e.z}}; border-radius: 50%; background: {{e.c}}; box-shadow: 0 0 10px {{e.c}}; --o: {{e.o}}; animation-delay: {{e.t}}; animation-duration: {{e.du}}"></i></sc-for>
    <sc-for list="{{ cards }}" as="c" hint-placeholder-count="4"><div class="sh" style="left: 50%; top: 52%; --dx: {{c.dx}}; --dy: {{c.dy}}; --r: {{c.r}}; --o: 1; animation-delay: .4s"><div class="dr" style="--fx: {{c.fx}}; --fy: {{c.fy}}; --fd: 7s"><div style="width: 250px; height: 168px; border-radius: 14px; overflow: hidden; background: #141419; border: 1px solid #2E2E36; box-shadow: 0 30px 70px rgba(0,0,0,.6)"><div style="height: 20px; display: flex; align-items: center; gap: 5px; padding: 0 9px; background: #1C1C22"><i style="width: 6px; height: 6px; border-radius: 50%; background: #FF5F57"></i><i style="width: 6px; height: 6px; border-radius: 50%; background: #FEBC2E"></i><i style="width: 6px; height: 6px; border-radius: 50%; background: #28C840"></i></div><div class="full {{c.cls}}" style="height: 148px"></div></div></div></div></sc-for>
    <sc-for list="{{ sparks }}" as="p" hint-placeholder-count="40"><i class="spk" style="left: 50%; top: 52%; width: {{p.w}}; height: {{p.h}}; margin-top: -1px; border-radius: 2px; background: {{p.c}}; --a: {{p.a}}; --d: {{p.d}}; animation-delay: {{p.t}}; animation-duration: {{p.du}}"></i></sc-for>
    <sc-for list="{{ chips }}" as="c" hint-placeholder-count="4"><div class="sh" style="left: 50%; top: 52%; --dx: {{c.dx}}; --dy: {{c.dy}}; --r: 0deg; --o: 1; animation-delay: {{c.d}}"><div class="dr" style="--fx: {{c.fx}}; --fy: {{c.fy}}; --fd: 7s"><span style="display: inline-flex; align-items: center; gap: 8px; white-space: nowrap; padding: 8px 14px 8px 11px; border-radius: 999px; background: rgba(18,18,23,.9); border: 1px solid #30303A; font: 600 13px Inter, sans-serif; color: #EDEDE8; box-shadow: 0 14px 34px rgba(0,0,0,.5)"><i style="width: 7px; height: 7px; border-radius: 50%; background: #C8FF3D; box-shadow: 0 0 8px rgba(200,255,61,.8)"></i>{{c.t}}</span></div></div></sc-for>
  </div>
  <div style="position: absolute; left: 0; right: 0; top: 238px; z-index: 4; display: flex; flex-direction: column; align-items: center; text-align: center">
    <span class="up" style="animation-delay: 1.05s; font-size: 13px; font-weight: 600; letter-spacing: .18em; color: #C8FF3D">WEB STUDIO · DHAKA</span>
    <h1 style="margin: 22px 0 0; font-family: 'Space Grotesk', sans-serif; font-size: 84px; font-weight: 700; letter-spacing: -.05em; line-height: 1.02">
      <span style="display: block"><sc-for list="{{ l1 }}" as="w" hint-placeholder-count="4"><span class="slam" style="animation-delay: {{w.d}}; margin: 0 .11em">{{w.t}}</span></sc-for></span>
      <span style="display: block; color: #8A8A93"><sc-for list="{{ l2 }}" as="w" hint-placeholder-count="5"><span class="slam" style="animation-delay: {{w.d}}; margin: 0 .11em; color: {{w.c}}">{{w.t}}</span></sc-for></span>
    </h1>
    <div class="up" role="radiogroup" aria-label="What do you run?" style="animation-delay: 1.85s; margin-top: 38px; display: flex; gap: 10px">
      <sc-for list="{{ picks }}" as="p" hint-placeholder-count="4"><button type="button" class="pl" aria-pressed="{{p.on}}" onClick="{{p.pick}}">{{p.label}}</button></sc-for>
    </div>
    <div class="up" style="animation-delay: 1.95s; min-height: 47px">
    <sc-if value="{{ la }}" hint-placeholder-val="{{ true }}"><p class="ln" style="margin: 20px 0 0; font-size: 17px; color: #9A9AA3">{{line}}</p></sc-if>
    <sc-if value="{{ lb }}" hint-placeholder-val="{{ false }}"><p class="ln2" style="margin: 20px 0 0; font-size: 17px; color: #9A9AA3">{{line}}</p></sc-if>
    </div>
    <a href="#mockup" class="cta up" style="animation-delay: 2.05s; margin-top: 26px">Get a free mockup →</a>
  </div>
  <button type="button" class="rp" onClick="{{ replay }}" style="left: 50%; bottom: 28px; transform: translateX(-50%)">↻ Replay the explosion</button>
</div>'''

burst_js = '''class Component extends DCLogic {
  constructor(props) {
    super(props);
    this.state = { ph: 'p1', b: 0, lk: 0 };
    const T = 0.36;  // the moment of the explosion
    let s = 11; const rnd = () => { s = (s * 16807) % 2147483647; return (s - 1) / 2147483646; };
    const SP = [];
    for (let i = 0; i < 56; i++) {
      const lime = rnd() < .62;
      SP.push({ a: ((i / 56) * 360 + (rnd() - .5) * 7).toFixed(1) + 'deg', d: (300 + rnd() * 520).toFixed(0) + 'px', w: (28 + rnd() * 58).toFixed(0) + 'px', h: rnd() < .3 ? '3px' : '2px',
        c: lime ? 'linear-gradient(90deg, rgba(200,255,61,0), #C8FF3D)' : 'linear-gradient(90deg, rgba(244,244,240,0), #F4F4F0)',
        t: (T + rnd() * .05).toFixed(2) + 's', du: (0.8 + rnd() * .55).toFixed(2) + 's' });
    }
    this.sparks = SP;
    const EM = [];
    for (let i = 0; i < 24; i++) {
      let x = 0, y = 0, tries = 0;
      do { x = 24 + rnd() * 1392; y = 120 + rnd() * 710; tries++; } while (tries < 100 && x > 190 && x < 1250 && y > 215 && y < 725);
      const lime = rnd() < .5;
      EM.push({ x: x.toFixed(0) + 'px', y: y.toFixed(0) + 'px', z: rnd() < .3 ? '3px' : '2px', o: (.4 + rnd() * .45).toFixed(2), c: lime ? '#C8FF3D' : '#F4F4F0',
        t: (T + 0.9 + rnd() * 1.6).toFixed(2) + 's', du: (6 + rnd() * 6).toFixed(1) + 's' });
    }
    this.embers = EM;
    this.chips = [
      { t: 'New order · ৳1,450', dx: '-432px', dy: '-322px', fx: '-8px', fy: '10px' },
      { t: 'Table booked', dx: '446px', dy: '-314px', fx: '10px', fy: '-8px' },
      { t: '1.7M views', dx: '-452px', dy: '352px', fx: '8px', fy: '-10px' },
      { t: 'QR check-in', dx: '456px', dy: '358px', fx: '-10px', fy: '8px' }
    ].map((c) => Object.assign(c, { d: (T + .07).toFixed(2) + 's' }));
  }
  renderVals() {
''' + PICKS_JS + '''
    const st = this.state;
    let n = 0; const w = (t, c) => ({ t, c: c || 'inherit', d: (1.0 + (n++) * 0.09).toFixed(2) + 's' });
    const l1 = ['What', 'do', 'you', 'run?'].map((t) => w(t));
    const l2 = [w('We’ll'), w('show'), w('you'), w('its'), w('website.', '#C8FF3D')];
    return {
      ph: st.ph, sparks: this.sparks, embers: this.embers, chips: this.chips, l1, l2, line: B[st.b].line, la: st.lk % 2 === 0, lb: st.lk % 2 === 1,
      rings: [{ d: '.36s', c: '#C8FF3D' }, { d: '.46s', c: 'rgba(244,244,240,.7)' }, { d: '.6s', c: 'rgba(200,255,61,.5)' }],
      cards: [
        { cls: 'f3', dx: '-540px', dy: '-232px', r: '-9deg', fx: '-8px', fy: '10px' },
        { cls: 'f4', dx: '545px', dy: '-226px', r: '8deg', fx: '10px', fy: '-8px' },
        { cls: 'f1', dx: '-548px', dy: '262px', r: '7deg', fx: '8px', fy: '-10px' },
        { cls: 'f2', dx: '552px', dy: '268px', r: '-7deg', fx: '-10px', fy: '8px' }
      ],
      picks: B.map((x, i) => ({ label: x.label, on: i === st.b ? 'true' : 'false', pick: () => this.setState({ b: i, lk: st.lk + 1 }) })),
      replay: () => this.setState({ ph: st.ph === 'p1' ? 'p2' : 'p1' })
    };
  }
}'''

# ---------------------------------------------------------------- 2. Particles into a box -> Webbo
forge_css = dup({
  'pt':   ('0%{transform:translate(var(--sx),var(--sy)) scale(1);opacity:0}12%{opacity:1}78%{transform:translate(var(--tx),var(--ty)) scale(.9);opacity:1}100%{transform:translate(var(--tx),var(--ty)) scale(0);opacity:0}',
           'position:absolute;left:0;top:0;animation-duration:1.7s;animation-fill-mode:both;animation-timing-function:cubic-bezier(.55,0,.25,1);will-change:transform'),
  'cpop': ('0%{transform:scale(.4);opacity:0}10%{transform:scale(1);opacity:1}78%{transform:scale(1);opacity:1}86%{transform:scale(.82);opacity:1}100%{transform:scale(2.6);opacity:0}',
           'animation-duration:3.1s;animation-fill-mode:both;animation-timing-function:cubic-bezier(.5,0,.3,1)'),
  'cube': ('from{transform:rotateX(-24deg) rotateY(0deg)}to{transform:rotateX(-24deg) rotateY(540deg)}',
           'animation-duration:3.1s;animation-fill-mode:both;animation-timing-function:cubic-bezier(.4,0,.6,1)'),
  'fill': ('0%,20%{background:rgba(200,255,61,.02);box-shadow:inset 0 0 0 rgba(200,255,61,0)}85%,100%{background:rgba(200,255,61,.5);box-shadow:inset 0 0 50px rgba(200,255,61,.7)}',
           'animation-duration:3.1s;animation-fill-mode:both'),
  'bang': ('0%,75%{transform:scale(.2);opacity:0}80%{opacity:1}100%{transform:scale(16);opacity:0}', 'animation-duration:3.6s;animation-fill-mode:both;animation-timing-function:ease-out'),
  'wl':   ('0%{opacity:0;transform:translateY(40px) scale(.3);filter:blur(16px)}100%{opacity:1;transform:none;filter:blur(0)}',
           'display:inline-block;animation-duration:.9s;animation-fill-mode:both;animation-timing-function:cubic-bezier(.2,1.3,.4,1)'),
  'wdot': ('0%{transform:scale(0)}70%{transform:scale(1.5)}100%{transform:scale(1)}', 'animation-duration:.6s;animation-delay:3.5s;animation-fill-mode:both;animation-timing-function:cubic-bezier(.3,1.6,.5,1)'),
  'wmv':  ('0%,55%{transform:translateY(62px) scale(1.25)}100%{transform:none}', 'animation-duration:4.6s;animation-fill-mode:both;animation-timing-function:cubic-bezier(.65,0,.25,1)'),
  'up':   ('from{opacity:0;transform:translateY(22px)}to{opacity:1;transform:none}', 'animation-duration:.9s;animation-fill-mode:both;animation-timing-function:cubic-bezier(.16,1,.3,1)'),
  'nv':   ('from{opacity:0;transform:translateY(-10px)}to{opacity:1;transform:none}', 'animation-duration:.8s;animation-delay:4.4s;animation-fill-mode:both'),
  'glw':  ('0%,80%{opacity:0}100%{opacity:1}', 'animation-duration:4.4s;animation-fill-mode:both'),
}) + '.fc{position:absolute;inset:0;border:1.5px solid rgba(200,255,61,.85);border-radius:6px}'

forge_body = '''<div class="{{ph}}" style="position: relative; height: 860px; background: #09090B; color: #F4F4F0; font-family: Inter, system-ui, sans-serif; overflow: hidden">
  <div aria-hidden="true" class="grain" style="position: absolute; inset: 0; opacity: .05; pointer-events: none"></div>
  <div aria-hidden="true" class="glw" style="position: absolute; left: 50%; top: 40%; width: 1100px; height: 640px; margin: -320px 0 0 -550px; background: radial-gradient(closest-side, rgba(200,255,61,.13), rgba(200,255,61,0)); pointer-events: none"></div>
  ''' + NAV + '''
  <div aria-hidden="true" style="position: absolute; left: 50%; top: 404px; width: 0; height: 0; pointer-events: none">
    <sc-for list="{{ parts }}" as="p" hint-placeholder-count="60"><i class="pt" style="--sx: {{p.sx}}; --sy: {{p.sy}}; --tx: {{p.tx}}; --ty: {{p.ty}}; width: {{p.z}}; height: {{p.z}}; margin: {{p.m}}; border-radius: {{p.br}}; background: {{p.bg}}; animation-delay: {{p.d}}"></i></sc-for>
    <div class="cpop" style="position: absolute; left: -95px; top: -95px; width: 190px; height: 190px; perspective: 900px">
      <div class="cube" style="position: absolute; inset: 0; transform-style: preserve-3d">
        <sc-for list="{{ faces }}" as="f" hint-placeholder-count="6"><div class="fc fill" style="transform: {{f}}"></div></sc-for>
      </div>
    </div>
    <div class="bang" style="position: absolute; left: -40px; top: -40px; width: 80px; height: 80px; border-radius: 50%; background: radial-gradient(circle, rgba(244,255,214,.9), rgba(200,255,61,.35) 45%, rgba(200,255,61,0) 70%)"></div>
  </div>
  <div style="position: absolute; left: 0; right: 0; top: 232px; z-index: 4; display: flex; flex-direction: column; align-items: center; text-align: center">
    <span class="up" style="animation-delay: 4.1s; font-size: 13px; font-weight: 600; letter-spacing: .18em; color: #C8FF3D">WEB STUDIO · DHAKA</span>
    <div class="wmv" style="margin-top: 8px">
      <h1 aria-label="webbo" style="margin: 0; display: inline-flex; align-items: flex-end; font-family: 'Space Grotesk', sans-serif; font-size: 190px; font-weight: 700; letter-spacing: -.06em; line-height: 1">
        <sc-for list="{{ letters }}" as="l" hint-placeholder-count="5"><span class="wl" aria-hidden="true" style="animation-delay: {{l.d}}">{{l.t}}</span></sc-for><span class="wdot" aria-hidden="true" style="display: inline-block; width: 34px; height: 34px; margin: 0 0 30px 6px; border-radius: 50%; background: #C8FF3D; box-shadow: 0 0 40px rgba(200,255,61,.6)"></span>
      </h1>
    </div>
    <p class="up" style="animation-delay: 4.2s; margin: 18px 0 0; font-family: 'Space Grotesk', sans-serif; font-size: 40px; font-weight: 600; letter-spacing: -.03em; line-height: 1.1">What do you run? <span style="color: #8A8A93">We’ll show you its</span> <span style="color: #C8FF3D">website.</span></p>
    <div class="up" role="radiogroup" aria-label="What do you run?" style="animation-delay: 4.35s; margin-top: 34px; display: flex; gap: 10px">
      <sc-for list="{{ picks }}" as="p" hint-placeholder-count="4"><button type="button" class="pl" aria-pressed="{{p.on}}" onClick="{{p.pick}}">{{p.label}}</button></sc-for>
    </div>
    <a href="#mockup" class="cta up" style="animation-delay: 4.5s; margin-top: 30px">Get a free mockup →</a>
  </div>
  <button type="button" class="rp" onClick="{{ replay }}" style="right: 56px; bottom: 36px">↻ Replay</button>
</div>'''

forge_js = '''class Component extends DCLogic {
  constructor(props) {
    super(props);
    this.state = { ph: 'p1', b: 0 };
    let s = 29; const rnd = () => { s = (s * 16807) % 2147483647; return (s - 1) / 2147483646; };
    const P = [];
    for (let i = 0; i < 170; i++) {
      const a = rnd() * Math.PI * 2, r = 560 + rnd() * 420;
      const z = rnd() < .2 ? 7 : 2 + Math.round(rnd() * 3);
      const lime = rnd() < .55;
      P.push({ sx: (Math.cos(a) * r * 1.3).toFixed(0) + 'px', sy: (Math.sin(a) * r * .75).toFixed(0) + 'px',
        tx: ((rnd() - .5) * 150).toFixed(0) + 'px', ty: ((rnd() - .5) * 150).toFixed(0) + 'px',
        z: z + 'px', m: '-' + (z / 2) + 'px 0 0 -' + (z / 2) + 'px', br: z > 6 ? '2px' : '50%',
        bg: lime ? '#C8FF3D' : 'rgba(244,244,240,.85)', d: (rnd() * 1.05).toFixed(2) + 's' });
    }
    this.parts = P;
  }
  renderVals() {
''' + PICKS_JS + '''
    const st = this.state;
    return {
      ph: st.ph, parts: this.parts,
      faces: ['rotateY(0deg) translateZ(95px)', 'rotateY(90deg) translateZ(95px)', 'rotateY(180deg) translateZ(95px)', 'rotateY(-90deg) translateZ(95px)', 'rotateX(90deg) translateZ(95px)', 'rotateX(-90deg) translateZ(95px)'],
      letters: 'webbo'.split('').map((t, i) => ({ t, d: (2.95 + i * 0.07).toFixed(2) + 's' })),
      picks: B.map((x, i) => ({ label: x.label, on: i === st.b ? 'true' : 'false', pick: () => this.setState({ b: i }) })),
      replay: () => this.setState({ ph: st.ph === 'p1' ? 'p2' : 'p1' })
    };
  }
}'''

# ---------------------------------------------------------------- 3. Scroll
SC = {  # class: keyframes (progress 0..100% of the scroll)
  'bar': 'from{transform:scaleX(0)}to{transform:scaleX(1)}',
  'hint': '0%{opacity:1;transform:none}8%,100%{opacity:0;transform:translateY(12px)}',
  'hd': '0%{transform:none}34%,100%{transform:translate(-378px,-24px) scale(.6)}',
  'stk': '0%{transform:translate(0,70px) scale(.92)}34%,100%{transform:translate(370px,-118px) rotateY(-24deg) rotateX(9deg) scale(1)}',
  'ly3': '0%,30%{transform:translate3d(0,0,0)}64%,100%{transform:translate3d(-190px,-190px,-240px)}',
  'ly2': '0%,30%{transform:translate3d(0,0,0)}64%,100%{transform:translate3d(-95px,-95px,-120px)}',
  'tg': '0%,48%{opacity:0;transform:translateY(8px)}62%,100%{opacity:1;transform:none}',
  'ph': '0%,46%{transform:translateY(0) rotate(10deg)}78%,100%{transform:translateY(-478px) rotate(-5deg)}',
  'glo': '0%{transform:translate(0,0);opacity:.5}100%{transform:translate(340px,-60px);opacity:1}',
  'rv': '0%,80%{opacity:0;transform:translateY(24px)}94%,100%{opacity:1;transform:none}',
  'chip': '0%,72%{opacity:0;transform:translateY(16px) scale(.9)}86%,100%{opacity:1;transform:none}',
}
for i in range(5):
    a = 52 + i * 5; b = a + 10
    SC['w%d' % i] = '0%%,%d%%{opacity:0;transform:translateY(40px);filter:blur(8px)}%d%%,100%%{opacity:1;transform:none;filter:blur(0)}' % (a, b)
scroll_css = ''
for c, body in SC.items():
    scroll_css += ('@keyframes %s{%s}.%s{animation-name:%s;animation-fill-mode:both;animation-timing-function:linear;animation-duration:1ms;animation-duration:auto;animation-timeline:--hs}'
                   '.auto .%s{animation-timeline:auto;animation-duration:9s;animation-iteration-count:infinite;animation-direction:alternate;animation-timing-function:ease-in-out}') % (c, body, c, c, c)
scroll_css += '.sc{scrollbar-width:none;scroll-timeline:--hs block}.sc::-webkit-scrollbar{display:none}.mv{display:inline-block}'

scroll_body = '''<div style="position: relative; height: 860px; background: #09090B; color: #F4F4F0; font-family: Inter, system-ui, sans-serif; overflow: hidden">
  <div class="sc {{mode}}" style="position: absolute; inset: 0; overflow-y: auto; overscroll-behavior: contain">
    <div style="height: 2900px">
      <div style="position: sticky; top: 0; height: 860px; overflow: hidden; perspective: 1700px">
        <div aria-hidden="true" class="grain" style="position: absolute; inset: 0; opacity: .05; pointer-events: none"></div>
        <div aria-hidden="true" class="glo" style="position: absolute; left: 50%; top: 58%; width: 1000px; height: 640px; margin: -320px 0 0 -500px; background: radial-gradient(closest-side, rgba(200,255,61,.12), rgba(200,255,61,0)); pointer-events: none"></div>
        <div aria-hidden="true" style="position: absolute; left: 0; right: 0; top: 0; height: 2px; background: #1C1C22; z-index: 7"><div class="bar" style="height: 100%; background: #C8FF3D; transform-origin: left center"></div></div>
        ''' + NAV + '''
        <span style="position: absolute; left: 56px; top: 150px; font-size: 13px; font-weight: 600; letter-spacing: .18em; color: #C8FF3D">WEB STUDIO · DHAKA</span>
        <h1 class="hd" style="position: absolute; left: 0; right: 0; top: 196px; margin: 0; text-align: center; transform-origin: 50% 0; font-family: 'Space Grotesk', sans-serif; font-size: 124px; font-weight: 700; letter-spacing: -.055em; line-height: 1">What do you run?</h1>
        <p style="position: absolute; left: 56px; top: 290px; width: 640px; margin: 0; font-family: 'Space Grotesk', sans-serif; font-size: 66px; font-weight: 700; letter-spacing: -.05em; line-height: 1.02; color: #8A8A93">
          <span class="mv w0">We’ll</span> <span class="mv w1">show</span> <span class="mv w2">you</span> <span class="mv w3">its</span> <span class="mv w4" style="color: #C8FF3D">website.</span>
        </p>
        <div class="rv" style="position: absolute; left: 56px; top: 460px; display: flex; flex-direction: column; align-items: flex-start; gap: 26px">
          <div role="radiogroup" aria-label="What do you run?" style="display: flex; gap: 10px; flex-wrap: wrap">
            <sc-for list="{{ picks }}" as="p" hint-placeholder-count="4"><button type="button" class="pl" aria-pressed="{{p.on}}" onClick="{{p.pick}}">{{p.label}}</button></sc-for>
          </div>
          <a href="#mockup" class="cta">Get a free mockup →</a>
        </div>
        <div class="stk" style="position: absolute; left: 420px; top: 470px; width: 600px; height: 380px; transform-style: preserve-3d">
          <sc-for list="{{ layers }}" as="l" hint-placeholder-count="3">
            <div class="{{l.cls}}" style="position: absolute; inset: 0; transform-style: preserve-3d">
              <div style="position: absolute; inset: 0; border-radius: 16px; overflow: hidden; background: #141419; border: 1px solid #2E2E36; box-shadow: 0 40px 90px rgba(0,0,0,.6)">
                <div style="height: 28px; display: flex; align-items: center; gap: 6px; padding: 0 12px; background: #1C1C22"><i style="width: 8px; height: 8px; border-radius: 50%; background: #FF5F57"></i><i style="width: 8px; height: 8px; border-radius: 50%; background: #FEBC2E"></i><i style="width: 8px; height: 8px; border-radius: 50%; background: #28C840"></i><span style="margin-left: 10px; font-size: 11px; color: #8A8A93">{{l.url}}</span></div>
                <div class="full {{l.img}}" style="height: 352px"></div>
              </div>
              <span class="tg" style="position: absolute; left: 14px; top: -34px; padding: 6px 12px; border-radius: 999px; background: rgba(20,20,25,.92); border: 1px solid #2E2E36; font-size: 12px; font-weight: 600; color: #E4E4E0; white-space: nowrap">{{l.tag}}</span>
            </div>
          </sc-for>
        </div>
        <div class="ph" style="position: absolute; left: 1170px; top: 870px; width: 196px; height: 404px; border-radius: 34px; padding: 8px; background: #1A1A20; border: 1px solid #34343C; box-shadow: 0 40px 90px rgba(0,0,0,.65); z-index: 3">
          <div class="full m3" style="width: 100%; height: 100%; border-radius: 27px"></div>
        </div>
        <span class="chip" style="position: absolute; left: 790px; top: 760px; z-index: 4; padding: 9px 14px; border-radius: 999px; background: #C8FF3D; color: #0B0B0E; font-size: 13px; font-weight: 600">Order #2041 · Paid with bKash ✓</span>
        <span class="hint" style="position: absolute; left: 50%; bottom: 34px; margin-left: -70px; width: 140px; text-align: center; font-size: 13px; color: #9A9AA3; z-index: 5">Scroll ↓</span>
      </div>
      <div style="height: 2040px"></div>
    </div>
  </div>
  <sc-if value="{{ canScroll }}" hint-placeholder-val="{{ true }}"><button type="button" class="rp" onClick="{{ toggle }}" style="right: 56px; bottom: 30px">{{modeLabel}}</button></sc-if>
</div>'''

scroll_js = '''class Component extends DCLogic {
  constructor(props) { super(props); this.state = { b: 0, auto: true, canScroll: false }; }
  componentDidMount() {
    let ok = false; try { ok = !!(window.CSS && CSS.supports('animation-timeline: scroll()')); } catch (e) {}
    this.setState({ canScroll: ok });
  }
  renderVals() {
''' + PICKS_JS + '''
    const st = this.state;
    return {
      mode: st.auto || !st.canScroll ? 'auto' : '', canScroll: st.canScroll,
      modeLabel: st.auto ? '⇅ Turn off auto-play and scroll it yourself' : '▶ Back to auto-play',
      toggle: () => this.setState({ auto: !st.auto }),
      layers: [
        { cls: 'ly3', img: 'f3', url: 'osthir.com', tag: 'Shop · checkout' },
        { cls: 'ly2', img: 'f4', url: 'moyna.cafe', tag: 'Café · order ahead' },
        { cls: '', img: 'f1', url: 'private client site', tag: 'Creator · real client' }
      ],
      picks: B.map((x, i) => ({ label: x.label, on: i === st.b ? 'true' : 'false', pick: () => this.setState({ b: i }) }))
    };
  }
}'''

# ---------------------------------------------------------------- 4. My pick: type your name
type_css = ('.lp{display:inline-block;animation:lp .45s cubic-bezier(.2,1.5,.4,1) both}@keyframes lp{from{opacity:0;transform:translateY(.4em) scale(.6)}to{opacity:1;transform:none}}'
            '.swp{animation:swp .6s cubic-bezier(.16,1,.3,1) both}@keyframes swp{from{opacity:0;transform:translateY(14px) scale(.985)}to{opacity:1;transform:none}}'
            '.car{display:inline-block;width:2px;height:1em;margin-left:2px;vertical-align:-.12em;background:#C8FF3D;animation:car 1s steps(1) infinite}@keyframes car{50%{opacity:0}}'
            '.pair{transition:transform .5s cubic-bezier(.16,1,.3,1)}'
            '.flo{animation:flo 6s ease-in-out infinite alternate}@keyframes flo{from{transform:translateZ(70px) translateY(0)}to{transform:translateZ(70px) translateY(-12px)}}'
            '.rise{animation:rise .9s cubic-bezier(.16,1,.3,1) both}@keyframes rise{from{opacity:0;transform:translateY(22px)}to{opacity:1;transform:none}}'
            '.nm{width:100%;height:66px;padding:0 22px;border-radius:18px;border:1px solid #2E2E36;background:#111116;color:#F4F4F0;font:600 22px "Space Grotesk",sans-serif;letter-spacing:-.02em;outline:none;transition:border-color .3s,box-shadow .3s}'
            '.nm:focus{border-color:#C8FF3D;box-shadow:0 0 0 4px rgba(200,255,61,.14)}.nm::placeholder{color:#55555E}'
            '.prod{border-radius:10px;height:92px}')

def letters(style=''):
    return '<sc-for list="{{ ltr }}" as="c" hint-placeholder-count="7"><span class="lp"%s>{{c}}</span></sc-for>' % (' style="%s"' % style if style else '')

type_body = '''<div onMouseMove="{{ move }}" onMouseLeave="{{ leave }}" style="position: relative; height: 860px; background: #09090B; color: #F4F4F0; font-family: Inter, system-ui, sans-serif; overflow: hidden">
  <div aria-hidden="true" class="grain" style="position: absolute; inset: 0; opacity: .05; pointer-events: none"></div>
  <div aria-hidden="true" style="position: absolute; left: 1050px; top: 470px; width: 900px; height: 700px; margin: -350px 0 0 -450px; background: radial-gradient(closest-side, {{glow}}, rgba(0,0,0,0)); transition: background .8s; pointer-events: none"></div>
  ''' + NAV + '''
  <div style="position: absolute; left: 56px; top: 186px; width: 660px; z-index: 4">
    <span class="rise" style="display: block; font-size: 13px; font-weight: 600; letter-spacing: .18em; color: #C8FF3D">WEB STUDIO · DHAKA</span>
    <h1 class="rise" style="animation-delay: .08s; margin: 20px 0 0; font-family: 'Space Grotesk', sans-serif; font-size: 82px; font-weight: 700; letter-spacing: -.055em; line-height: .98">Type your name.<br><span style="color: #8A8A93">See your </span><span style="color: #C8FF3D">website.</span></h1>
    <label class="rise" for="bizname" style="animation-delay: .16s; display: block; margin: 40px 0 10px; font-size: 13px; font-weight: 600; letter-spacing: .08em; color: #9A9AA3">YOUR BUSINESS NAME</label>
    <div class="rise" style="animation-delay: .2s; position: relative; width: 560px">
      <input id="bizname" class="nm" type="text" maxlength="22" autocomplete="off" value="{{field}}" placeholder="e.g. Cha Adda" onInput="{{ typed }}" onClick="{{ takeOver }}">
      <sc-if value="{{ demo }}" hint-placeholder-val="{{ true }}"><span style="position: absolute; right: 18px; top: 50%; transform: translateY(-50%); padding: 5px 10px; border-radius: 999px; background: #1C1C22; color: #9A9AA3; font-size: 12px; pointer-events: none">Demo typing · click to try yours</span></sc-if>
    </div>
    <div class="rise" role="radiogroup" aria-label="What do you run?" style="animation-delay: .26s; margin-top: 18px; display: flex; gap: 10px">
      <sc-for list="{{ picks }}" as="p" hint-placeholder-count="4"><button type="button" class="pl" aria-pressed="{{p.on}}" onClick="{{p.pick}}">{{p.label}}</button></sc-for>
    </div>
    <div class="rise" style="animation-delay: .32s; margin-top: 34px; display: flex; align-items: center; gap: 18px">
      <a href="{{waHref}}" target="_blank" rel="noopener" class="cta">Get this as a free mockup →</a>
      <span style="font-size: 14px; color: #8A8A93; line-height: 1.45">Free. No sign-up.<br>We reply on WhatsApp.</span>
    </div>
  </div>

  <div aria-hidden="true" style="position: absolute; left: 760px; top: 130px; width: 680px; height: 720px; perspective: 1700px">
    <div class="pair" style="position: absolute; inset: 0; transform-style: preserve-3d; transform: rotateY({{ry}}deg) rotateX({{rx}}deg)">
      <div style="position: absolute; left: 70px; top: 560px; width: 560px; height: 60px; border-radius: 50%; background: rgba(0,0,0,.7); filter: blur(30px); transform: translateZ(-60px)"></div>
      <div style="position: absolute; left: 30px; top: 110px; width: 580px; height: 380px; border-radius: 16px; overflow: hidden; background: #141419; border: 1px solid #2E2E36; box-shadow: 0 50px 100px rgba(0,0,0,.6)">
        <div style="height: 28px; display: flex; align-items: center; gap: 6px; padding: 0 12px; background: #1C1C22"><i style="width: 8px; height: 8px; border-radius: 50%; background: #FF5F57"></i><i style="width: 8px; height: 8px; border-radius: 50%; background: #FEBC2E"></i><i style="width: 8px; height: 8px; border-radius: 50%; background: #28C840"></i><span style="margin-left: 10px; font-size: 11px; color: #8A8A93">{{url}}</span></div>
        <div style="position: relative; height: 352px; overflow: hidden">
          <sc-if value="{{ isShop }}" hint-placeholder-val="{{ true }}"><div class="swp" style="position: absolute; inset: 0; background: #121212; color: #F2EFE9; padding: 16px 22px">
            <div style="display: flex; justify-content: space-between; align-items: center; font: 400 17px Anton, sans-serif; letter-spacing: .04em; text-transform: uppercase"><span>''' + letters() + '''</span><span style="font: 600 11px Inter, sans-serif; letter-spacing: 0; padding: 6px 10px; border-radius: 999px; background: #FF5A1F; color: #121212">Bag · 2</span></div>
            <div style="margin-top: 18px; display: flex; gap: 18px; align-items: flex-end">
              <div style="flex: 1"><div style="font: 600 10px Inter, sans-serif; letter-spacing: .16em; color: #FF5A1F">NEW DROP · MONSOON</div><div style="margin-top: 6px; font: 400 54px/0.95 Anton, sans-serif; text-transform: uppercase; letter-spacing: .01em; word-break: break-word">''' + letters() + '''</div><div style="margin-top: 10px; font-size: 11px; color: #A9A49C">Free delivery inside Dhaka · Cash on delivery</div><div style="margin-top: 12px; display: inline-block; padding: 8px 14px; border-radius: 999px; background: #FF5A1F; color: #121212; font-size: 11px; font-weight: 600">Shop the drop</div></div>
            </div>
            <div style="position: absolute; left: 22px; right: 22px; bottom: 16px; display: grid; grid-template-columns: repeat(3, 1fr); gap: 10px">
              <div><div class="prod" style="background: linear-gradient(160deg, #2A2622, #3B332B)"></div><div style="margin-top: 6px; display: flex; justify-content: space-between; font-size: 10px"><span>Monsoon Tee</span><span style="color: #FF5A1F">৳1,450</span></div></div>
              <div><div class="prod" style="background: linear-gradient(160deg, #1F2A22, #33402F)"></div><div style="margin-top: 6px; display: flex; justify-content: space-between; font-size: 10px"><span>Rain Hoodie</span><span style="color: #FF5A1F">৳2,900</span></div></div>
              <div><div class="prod" style="background: linear-gradient(160deg, #2B2030, #43304A)"></div><div style="margin-top: 6px; display: flex; justify-content: space-between; font-size: 10px"><span>Cargo Pant</span><span style="color: #FF5A1F">৳2,200</span></div></div>
            </div>
          </div></sc-if>
          <sc-if value="{{ isCafe }}" hint-placeholder-val="{{ false }}"><div class="swp" style="position: absolute; inset: 0; background: #F3EBDD; color: #2B2118; padding: 16px 24px">
            <div style="display: flex; justify-content: space-between; align-items: center"><span style="font: italic 600 18px Fraunces, serif">''' + letters() + '''</span><span style="font-size: 10px; color: #6E5E4E">Menu · Visit · Book</span></div>
            <div style="margin-top: 26px; font: italic 600 50px/1 Fraunces, serif; letter-spacing: -.02em">''' + letters() + '''</div>
            <div style="margin-top: 8px; font-size: 11px; color: #6E5E4E">Fresh coffee, cakes and quiet corners · Open 8am–11pm</div>
            <div style="margin-top: 14px; display: flex; gap: 8px"><span style="padding: 8px 14px; border-radius: 999px; background: #2F5D46; color: #F3EBDD; font-size: 11px; font-weight: 600">Order ahead</span><span style="padding: 8px 14px; border-radius: 999px; border: 1px solid #2B2118; font-size: 11px; font-weight: 600">Book a table</span></div>
            <div style="position: absolute; left: 24px; right: 24px; bottom: 18px; display: flex; flex-direction: column; gap: 8px; font-size: 11px">
              <div style="display: flex; gap: 8px"><span>Mango lassi</span><span style="flex: 1; border-bottom: 1px dotted #B5A58F"></span><span>৳180</span></div>
              <div style="display: flex; gap: 8px"><span>Iced latte</span><span style="flex: 1; border-bottom: 1px dotted #B5A58F"></span><span>৳240</span></div>
              <div style="display: flex; gap: 8px"><span>Chocolate fudge cake</span><span style="flex: 1; border-bottom: 1px dotted #B5A58F"></span><span>৳220</span></div>
            </div>
          </div></sc-if>
          <sc-if value="{{ isEvent }}" hint-placeholder-val="{{ false }}"><div class="swp" style="position: absolute; inset: 0; background: radial-gradient(120% 90% at 80% 0%, #3A1D6E, #0E0A1F 60%); color: #F4F0FF; padding: 16px 24px">
            <div style="display: flex; justify-content: space-between; align-items: center; font: 700 13px 'Space Grotesk', sans-serif"><span>''' + letters() + '''</span><span style="font: 600 10px Inter, sans-serif; padding: 6px 10px; border-radius: 999px; background: #C8FF3D; color: #0E0A1F">Get tickets</span></div>
            <div style="margin-top: 22px; font: 600 10px Inter, sans-serif; letter-spacing: .16em; color: #B78CFF">27 DECEMBER · DHAKA</div>
            <div style="margin-top: 6px; font: 700 48px/0.98 'Space Grotesk', sans-serif; letter-spacing: -.04em; text-transform: uppercase">''' + letters() + '''</div>
            <div style="margin-top: 14px; display: flex; gap: 8px"><sc-for list="{{ cd }}" as="c" hint-placeholder-count="4"><div style="width: 52px; padding: 7px 0; border-radius: 10px; background: rgba(255,255,255,.08); text-align: center"><div style="font: 700 18px 'Space Grotesk', sans-serif">{{c.v}}</div><div style="font-size: 8px; color: #B9AEDB">{{c.l}}</div></div></sc-for></div>
            <div style="position: absolute; left: 24px; right: 24px; bottom: 18px; display: grid; grid-template-columns: 1fr 1fr 90px; gap: 10px; font-size: 11px">
              <div style="padding: 10px 12px; border-radius: 12px; border: 1px solid rgba(255,255,255,.15)">Regular<div style="font: 700 16px 'Space Grotesk', sans-serif">৳800</div></div>
              <div style="padding: 10px 12px; border-radius: 12px; border: 1px solid #C8FF3D">VIP<div style="font: 700 16px 'Space Grotesk', sans-serif; color: #C8FF3D">৳2,000</div></div>
              <div style="border-radius: 12px; background: #F4F0FF; display: grid; place-items: center; color: #0E0A1F; font-size: 9px; font-weight: 600"><div style="width: 34px; height: 34px; background: repeating-conic-gradient(#0E0A1F 0 25%, #F4F0FF 0 50%) 0 0 / 8px 8px"></div>QR entry</div>
            </div>
          </div></sc-if>
          <sc-if value="{{ isCreator }}" hint-placeholder-val="{{ false }}"><div class="swp" style="position: absolute; inset: 0; background: #0B0B0B; color: #F4F4F0; padding: 16px 24px">
            <div style="display: flex; justify-content: space-between; align-items: center; font: 700 14px 'Space Grotesk', sans-serif"><span>''' + letters() + '''</span><span style="font: 600 10px Inter, sans-serif; padding: 6px 10px; border-radius: 999px; background: #F4F4F0; color: #0B0B0B">Work with me</span></div>
            <div style="margin-top: 18px"><div style="font: 700 46px/0.98 'Space Grotesk', sans-serif; letter-spacing: -.045em">''' + letters() + '''</div><div style="margin-top: 8px; display: flex; gap: 16px; align-items: baseline; font-size: 11px; color: #9A9AA3"><span>Reels · Brand deals · UGC</span><span><b style="font: 700 15px 'Space Grotesk', sans-serif; color: #F4F4F0">1.2M</b> best Reel</span><span><b style="font: 700 15px 'Space Grotesk', sans-serif; color: #F4F4F0">40+</b> brands</span></div></div>
            <div style="position: absolute; left: 24px; right: 24px; bottom: 16px; display: grid; grid-template-columns: repeat(5, 1fr); gap: 8px">
              <sc-for list="{{ reels }}" as="r" hint-placeholder-count="5"><div style="height: 150px; border-radius: 10px; background: {{r}}; position: relative"><span style="position: absolute; left: 8px; bottom: 8px; width: 0; height: 0; border-left: 9px solid #F4F4F0; border-top: 6px solid transparent; border-bottom: 6px solid transparent"></span></div></sc-for>
            </div>
          </div></sc-if>
        </div>
      </div>
      <div class="flo" style="position: absolute; left: 470px; top: 250px; width: 180px; height: 370px; transform-style: preserve-3d">
        <div style="position: absolute; inset: 0; border-radius: 32px; padding: 7px; background: #1A1A20; border: 1px solid #34343C; box-shadow: 0 40px 80px rgba(0,0,0,.65)">
          <div class="swp" style="position: relative; height: 100%; border-radius: 26px; overflow: hidden; background: {{pbg}}; color: {{pfg}}; padding: 26px 14px 14px">
            <div style="position: absolute; left: 50%; top: 7px; width: 56px; height: 14px; margin-left: -28px; border-radius: 8px; background: #000"></div>
            <div style="font: {{pfont}}; line-height: 1; word-break: break-word">''' + letters() + '''</div>
            <div style="margin-top: 8px; font-size: 9px; opacity: .7">{{ptag}}</div>
            <div style="margin-top: 12px; height: 96px; border-radius: 12px; background: {{pimg}}"></div>
            <div style="margin-top: 10px; display: flex; flex-direction: column; gap: 6px"><sc-for list="{{ prow }}" as="r" hint-placeholder-count="3"><div style="display: flex; justify-content: space-between; font-size: 9px; padding: 7px 9px; border-radius: 9px; background: {{pcard}}"><span>{{r.a}}</span><span style="font-weight: 600">{{r.b}}</span></div></sc-for></div>
            <div style="position: absolute; left: 14px; right: 14px; bottom: 14px; padding: 9px 0; border-radius: 999px; text-align: center; font-size: 10px; font-weight: 600; background: {{pacc}}; color: {{pacf}}">{{pcta}}</div>
          </div>
        </div>
      </div>
    </div>
  </div>
</div>'''

type_js = '''class Component extends DCLogic {
  constructor(props) {
    super(props);
    this.ex = [{ n: 'Kapor Ghor', c: 0 }, { n: 'Cha Adda', c: 1 }, { n: 'Dhaka Beats Fest', c: 2 }, { n: 'Nusrat Films', c: 3 }];
    this.state = { user: false, name: '', b: 0, i: 0, pos: 0, ph: 'type', hold: 0, rx: 4, ry: -14, sec: 4 * 86400 + 6 * 3600 + 22 * 60 + 41 };
  }
  componentDidMount() {
    this.t = setInterval(() => this.tick(), 85);
    this.t2 = setInterval(() => this.setState({ sec: Math.max(0, this.state.sec - 1) }), 1000);
  }
  componentWillUnmount() { clearInterval(this.t); clearInterval(this.t2); }
  tick() {
    const st = this.state; if (st.user) return;
    const ex = this.ex[st.i];
    if (st.ph === 'type') { if (st.pos < ex.n.length) this.setState({ pos: st.pos + 1 }); else this.setState({ ph: 'hold', hold: 0 }); }
    else if (st.ph === 'hold') { if (st.hold < 26) this.setState({ hold: st.hold + 1 }); else this.setState({ ph: 'del' }); }
    else { if (st.pos > 0) this.setState({ pos: Math.max(0, st.pos - 2) }); else { const i = (st.i + 1) % this.ex.length; this.setState({ i, b: this.ex[i].c, ph: 'type' }); } }
  }
  renderVals() {
    const st = this.state;
    const C = [
      { label: 'A shop', k: 'shop', url: 'shop', glow: 'rgba(255,90,31,.16)', tag: 'New drop · Free delivery in Dhaka', bg: '#121212', fg: '#F2EFE9', font: "400 30px Anton, sans-serif", img: 'linear-gradient(160deg,#2A2622,#4A3B2E)', card: 'rgba(255,255,255,.06)', acc: '#FF5A1F', acf: '#121212', cta: 'Pay with bKash', rows: [['Monsoon Tee', '৳1,450'], ['Rain Hoodie', '৳2,900'], ['Cargo Pant', '৳2,200']] },
      { label: 'A café', k: 'cafe', url: 'cafe', glow: 'rgba(243,235,221,.10)', tag: 'Open 8am–11pm · Dhanmondi', bg: '#F3EBDD', fg: '#2B2118', font: "italic 600 28px Fraunces, serif", img: 'linear-gradient(160deg,#C9A27A,#7A5638)', card: 'rgba(43,33,24,.07)', acc: '#2F5D46', acf: '#F3EBDD', cta: 'Order ahead', rows: [['Mango lassi', '৳180'], ['Iced latte', '৳240'], ['Fudge cake', '৳220']] },
      { label: 'An event', k: 'event', url: 'tickets', glow: 'rgba(183,140,255,.16)', tag: '27 December · Dhaka', bg: '#120C26', fg: '#F4F0FF', font: "700 26px 'Space Grotesk', sans-serif", img: 'radial-gradient(circle at 70% 20%,#7B4DD8,#1B1238 70%)', card: 'rgba(255,255,255,.08)', acc: '#C8FF3D', acf: '#120C26', cta: 'Get tickets', rows: [['Regular', '৳800'], ['VIP', '৳2,000'], ['QR entry', '✓']] },
      { label: "I'm a creator", k: 'creator', url: 'creator', glow: 'rgba(200,255,61,.13)', tag: 'Reels · Brand deals · UGC', bg: '#0B0B0B', fg: '#F4F4F0', font: "700 26px 'Space Grotesk', sans-serif", img: 'linear-gradient(160deg,#3A3A44,#16161B)', card: 'rgba(255,255,255,.07)', acc: '#F4F4F0', acf: '#0B0B0B', cta: 'Work with me', rows: [['Best Reel', '1.2M'], ['Brands', '40+'], ['Edits', 'Short-form']] }
    ];
    const c = C[st.b];
    const shown = st.user ? st.name : this.ex[st.i].n.slice(0, st.pos);
    const nm = shown.trim() ? shown : (st.user ? 'Your brand' : '');
    const slug = (nm || 'yourbrand').toLowerCase().replace(/[^a-z0-9]+/g, '') || 'yourbrand';
    const tld = { shop: '.com', cafe: '.cafe', event: '.live', creator: '.me' }[c.k];
    const s = st.sec, pad = (v) => String(v).padStart(2, '0');
    const msg = 'Hi Webbo! I would like a free mockup.\\nBusiness: ' + c.label.replace("I'm a ", 'A ') + (st.user && st.name.trim() ? '\\nName: ' + st.name.trim() : '');
    return {
      field: shown, demo: !st.user, ltr: (nm || '\\u00a0').split('').map((ch) => ch === ' ' ? '\\u00a0' : ch),
      url: slug + tld, glow: c.glow, isShop: st.b === 0, isCafe: st.b === 1, isEvent: st.b === 2, isCreator: st.b === 3,
      cd: [{ v: pad(Math.floor(s / 86400)), l: 'DAYS' }, { v: pad(Math.floor(s / 3600) % 24), l: 'HRS' }, { v: pad(Math.floor(s / 60) % 60), l: 'MIN' }, { v: pad(s % 60), l: 'SEC' }],
      reels: ['linear-gradient(160deg,#3D3D48,#18181D)', 'linear-gradient(160deg,#4A3A2A,#1B1712)', 'linear-gradient(160deg,#2A3A4A,#12171B)', 'linear-gradient(160deg,#3A2A44,#16121B)', 'linear-gradient(160deg,#2F4A2A,#121B12)'],
      pbg: c.bg, pfg: c.fg, pfont: c.font, ptag: c.tag, pimg: c.img, pcard: c.card, pacc: c.acc, pacf: c.acf, pcta: c.cta,
      prow: c.rows.map((r) => ({ a: r[0], b: r[1] })),
      rx: st.rx.toFixed(2), ry: st.ry.toFixed(2),
      waHref: 'https://wa.me/8801998076384?text=' + encodeURIComponent(msg),
      picks: C.map((x, i) => ({ label: x.label, on: i === st.b ? 'true' : 'false', pick: () => this.setState({ b: i }) })),
      typed: (e) => {
        let v = e.currentTarget.value;
        if (!this.state.user) { const d = this.ex[this.state.i].n.slice(0, this.state.pos); if (v.indexOf(d) === 0) v = v.slice(d.length); }
        this.setState({ user: true, name: v.slice(0, 22) });
      },
      takeOver: (e) => { if (!this.state.user) { try { e.currentTarget.value = ''; } catch (x) {} this.setState({ user: true, name: '' }); } },
      move: (e) => { const r = e.currentTarget.getBoundingClientRect(); if (!r.width) return; const px = (e.clientX - r.left) / r.width, py = (e.clientY - r.top) / r.height; this.setState({ ry: -14 + (px - .5) * 14, rx: 4 - (py - .5) * 8 }); },
      leave: () => this.setState({ rx: 4, ry: -14 })
    };
  }
}'''

files = {
  'HeroBurst.dc.html': page('Webbo hero · Explosion', burst_css, burst_body, burst_js),
  'HeroForge.dc.html': page('Webbo hero · Particles build Webbo', forge_css, forge_body, forge_js),
  'HeroScroll.dc.html': page('Webbo hero · Scroll animation', scroll_css, scroll_body, scroll_js),
  'HeroType.dc.html': page('Webbo hero · Type your name', type_css, type_body, type_js),
}
for n, s in files.items():
    open(OUT + n, 'w').write(s)
    print(n, len(s))

# ---------------------------------------------------------------- 5. Combo: particles fill the cube, the cube explodes
E = 2.39  # shift: the explosion happens when the cube bursts (about 2.75s) instead of at .36s
combo_kf = {
  'spk':   ('0%{transform:rotate(var(--a)) translateX(0) scaleX(.3);opacity:0}6%{opacity:1}30%{transform:rotate(var(--a)) translateX(calc(var(--d) * .6)) scaleX(1);opacity:1}100%{transform:rotate(var(--a)) translateX(var(--d)) scaleX(.15);opacity:0}',
            'position:absolute;transform-origin:0 50%;animation-fill-mode:both;animation-timing-function:cubic-bezier(.12,.75,.25,1);will-change:transform'),
  'emb':   ('0%{opacity:0;transform:translateY(0)}20%{opacity:var(--o)}80%{opacity:var(--o)}100%{opacity:0;transform:translateY(-46px)}',
            'animation-iteration-count:infinite;animation-fill-mode:both;animation-timing-function:ease-in-out'),
  'pt':   ('0%{transform:translate(var(--sx),var(--sy)) scale(1);opacity:0}12%{opacity:1}78%{transform:translate(var(--tx),var(--ty)) scale(.9);opacity:1}100%{transform:translate(var(--tx),var(--ty)) scale(0);opacity:0}',
           'position:absolute;left:0;top:0;animation-duration:1.7s;animation-fill-mode:both;animation-timing-function:cubic-bezier(.55,0,.25,1);will-change:transform'),
  'cpop': ('0%{transform:scale(.4);opacity:0}10%{transform:scale(1);opacity:1}78%{transform:scale(1);opacity:1}84%{transform:scale(.7);opacity:1}88%{transform:scale(1.3);opacity:.7}92%,100%{transform:scale(1.8);opacity:0}',
           'animation-duration:3.2s;animation-fill-mode:both;animation-timing-function:cubic-bezier(.5,0,.3,1)'),
  'cube': ('from{transform:rotateX(-24deg) rotateY(0deg)}to{transform:rotateX(-24deg) rotateY(600deg)}',
           'animation-duration:3.2s;animation-fill-mode:both;animation-timing-function:cubic-bezier(.4,0,.7,1)'),
  'fill': ('0%,20%{background:rgba(200,255,61,.02);box-shadow:inset 0 0 0 rgba(200,255,61,0)}85%,100%{background:rgba(200,255,61,.55);box-shadow:inset 0 0 60px rgba(200,255,61,.8)}',
           'animation-duration:3.2s;animation-fill-mode:both'),
  'flash': ('0%{opacity:0}8%{opacity:.95}100%{opacity:0}', 'animation-duration:1.1s;animation-delay:%.2fs;animation-fill-mode:both;animation-timing-function:ease-out' % (E + .34)),
  'ring':  ('from{transform:scale(.2);opacity:.95}to{transform:scale(26);opacity:0}', 'animation-duration:1.5s;animation-fill-mode:both;animation-timing-function:cubic-bezier(.1,.8,.3,1)'),
  'sh':    ('0%{transform:translate(-50%,-50%) scale(.1) rotate(0deg);opacity:0}5%{opacity:1}100%{transform:translate(calc(-50% + var(--dx)),calc(-50% + var(--dy))) rotate(var(--r)) scale(1);opacity:var(--o)}',
            'position:absolute;animation-duration:1.7s;animation-fill-mode:both;animation-timing-function:cubic-bezier(.06,.85,.18,1);will-change:transform'),
  'shake': ('0%,100%{transform:none}12%{transform:translate(-9px,6px)}24%{transform:translate(8px,-7px)}38%{transform:translate(-6px,-3px)}52%{transform:translate(4px,4px)}70%{transform:translate(-2px,1px)}',
            'animation-duration:.55s;animation-delay:%.2fs;animation-fill-mode:both' % (E + .37)),
  'slam':  ('0%{opacity:0;transform:scale(2.1);filter:blur(14px)}55%{opacity:1;transform:scale(.95);filter:blur(0)}100%{opacity:1;transform:none;filter:blur(0)}',
            'display:inline-block;animation-duration:.75s;animation-fill-mode:both;animation-timing-function:cubic-bezier(.2,1.2,.4,1)'),
  'up':    ('from{opacity:0;transform:translateY(22px)}to{opacity:1;transform:none}', 'animation-duration:.9s;animation-fill-mode:both;animation-timing-function:cubic-bezier(.16,1,.3,1)'),
  'nv':    ('from{opacity:0;transform:translateY(-10px)}to{opacity:1;transform:none}', 'animation-duration:.8s;animation-delay:%.2fs;animation-fill-mode:both;animation-timing-function:cubic-bezier(.16,1,.3,1)' % (E + 1.7)),
}
combo_css = dup(combo_kf) + '.fc{position:absolute;inset:0;border:1.5px solid rgba(200,255,61,.85);border-radius:6px}' + burst_css[burst_css.index('.dr{'):]

cube_block = '''  <div aria-hidden="true" style="position: absolute; left: 50%; top: 447px; width: 0; height: 0; pointer-events: none; z-index: 1">
    <sc-for list="{{ parts }}" as="p" hint-placeholder-count="60"><i class="pt" style="--sx: {{p.sx}}; --sy: {{p.sy}}; --tx: {{p.tx}}; --ty: {{p.ty}}; width: {{p.z}}; height: {{p.z}}; margin: {{p.m}}; border-radius: {{p.br}}; background: {{p.bg}}; animation-delay: {{p.d}}"></i></sc-for>
    <div class="cpop" style="position: absolute; left: -90px; top: -90px; width: 180px; height: 180px; perspective: 900px">
      <div class="cube" style="position: absolute; inset: 0; transform-style: preserve-3d">
        <sc-for list="{{ faces }}" as="f" hint-placeholder-count="6"><div class="fc fill" style="transform: {{f}}"></div></sc-for>
      </div>
    </div>
  </div>
'''
cb = burst_body
cb = cb.replace('''    <div class="core" style="position: absolute; left: 50%; top: 52%; width: 18px; height: 18px; margin: -9px; border-radius: 50%; background: #F4FFD6; box-shadow: 0 0 30px 12px rgba(200,255,61,.8)"></div>\n''', '')
cb = cb.replace('  <div class="shake" aria-hidden="true"', cube_block + '  <div class="shake" aria-hidden="true"', 1)
for a, b in [('animation-delay: 1.05s', 'animation-delay: %.2fs' % (E + 1.05)), ('animation-delay: 1.85s', 'animation-delay: %.2fs' % (E + 1.85)),
             ('animation-delay: 2.05s', 'animation-delay: %.2fs' % (E + 2.05)), ('animation-delay: .4s"', 'animation-delay: %.2fs"' % (E + .4)),
             ('animation-delay: 1.95s', 'animation-delay: %.2fs' % (E + 1.95)), ('↻ Replay the explosion', '↻ Replay')]:
    assert a in cb, a; cb = cb.replace(a, b)

cj = burst_js
for a, b in [("const T = 0.36;", "const T = %.2f;" % (E + .36)),
             ("d: (1.0 + (n++) * 0.09)", "d: (%.2f + (n++) * 0.09)" % (E + .98)),
             ("rings: [{ d: '.36s', c: '#C8FF3D' }, { d: '.46s', c: 'rgba(244,244,240,.7)' }, { d: '.6s', c: 'rgba(200,255,61,.5)' }],",
              "rings: [{ d: '%.2fs', c: '#C8FF3D' }, { d: '%.2fs', c: 'rgba(244,244,240,.7)' }, { d: '%.2fs', c: 'rgba(200,255,61,.5)' }]," % (E + .36, E + .46, E + .6)),
             ("    this.embers = EM;\n", "    this.embers = EM;\n" + forge_js[forge_js.index('    let s = 29;'):forge_js.index('    this.parts = P;')] .replace('let s = 29; const rnd = () => { s = (s * 16807) % 2147483647; return (s - 1) / 2147483646; };', 's = 29;') + "    this.parts = P;\n"),
             ("      ph: st.ph, sparks: this.sparks,", "      ph: st.ph, sparks: this.sparks, parts: this.parts,\n      faces: ['rotateY(0deg) translateZ(90px)', 'rotateY(90deg) translateZ(90px)', 'rotateY(180deg) translateZ(90px)', 'rotateY(-90deg) translateZ(90px)', 'rotateX(90deg) translateZ(90px)', 'rotateX(-90deg) translateZ(90px)'],")]:
    assert a in cj, a[:40]; cj = cj.replace(a, b)
open(OUT + 'HeroCombo.dc.html', 'w').write(page('Webbo hero · Particles, cube, explosion', combo_css, cb, cj))
print('HeroCombo.dc.html')

# ---------------------------------------------------------------- 6. Black hole: the business mess gets pulled in, then explodes into the site
T2 = 3.45; E2 = T2 - .36
def common_kf(E):
    return {
      'spk': combo_kf['spk'], 'emb': combo_kf['emb'], 'ring': combo_kf['ring'], 'sh': combo_kf['sh'], 'slam': combo_kf['slam'], 'up': combo_kf['up'],
      'flash': ('0%{opacity:0}8%{opacity:.95}100%{opacity:0}', 'animation-duration:1.1s;animation-delay:%.2fs;animation-fill-mode:both;animation-timing-function:ease-out' % (E + .34)),
      'shake': (combo_kf['shake'][0], 'animation-duration:.55s;animation-delay:%.2fs;animation-fill-mode:both' % (E + .37)),
      'nv': (combo_kf['nv'][0], 'animation-duration:.8s;animation-delay:%.2fs;animation-fill-mode:both;animation-timing-function:cubic-bezier(.16,1,.3,1)' % (E + 1.7)),
    }
hole_kf = common_kf(E2)
hole_kf.update({
  # orbit angle: barely moves at first, then whips round
  'orb': ('from{transform:rotate(var(--t0))}to{transform:rotate(calc(var(--t0) + var(--dt)))}', 'animation-fill-mode:both;animation-timing-function:cubic-bezier(.62,0,.88,.5)'),
  # radius: lean out (anticipation), then fall in faster and faster, stretching toward the hole
  'inr': ('0%{transform:translateX(var(--r0)) scale(1,1);opacity:1;animation-timing-function:cubic-bezier(.3,0,.5,1)}'
          '16%{transform:translateX(calc(var(--r0) * 1.04)) scale(1,1);animation-timing-function:cubic-bezier(.55,0,.9,.55)}'
          '84%{transform:translateX(calc(var(--r0) * .16)) scale(.62,.2);opacity:.9;animation-timing-function:linear}'
          '100%{transform:translateX(0) scale(.15,.03);opacity:0}', 'animation-fill-mode:both;will-change:transform'),
  'cfi': ('from{opacity:0;transform:translateY(16px)}to{opacity:var(--do);transform:none}', 'animation-duration:.8s;animation-fill-mode:both;animation-timing-function:cubic-bezier(.16,1,.3,1)'),
  'cap': ('0%{opacity:0;transform:translate(-50%,-50%) translateY(10px)}20%{opacity:1;transform:translate(-50%,-50%)}66%{opacity:1;transform:translate(-50%,-50%) scale(1) rotate(0deg);animation-timing-function:cubic-bezier(.7,0,.95,.45)}100%{opacity:0;transform:translate(-50%,-50%) scale(.03,.02) rotate(60deg)}',
          'animation-duration:1.25s;animation-delay:.1s;animation-fill-mode:both'),
  'bh':  ('0%{transform:scale(0);opacity:0}6%{transform:scale(.35);opacity:1}40%{transform:scale(.86)}82%{transform:scale(1.05)}91%{transform:scale(1.13);animation-timing-function:cubic-bezier(.7,0,.9,.5)}97%{transform:scale(.18)}100%{transform:scale(0)}',
          'animation-duration:%.2fs;animation-delay:1.2s;animation-fill-mode:both;animation-timing-function:cubic-bezier(.3,0,.4,1)' % (T2 - 1.2)),
  'cam': ('0%,30%{transform:scale(1)}94%{transform:scale(1.05)}100%{transform:scale(1)}', 'animation-duration:%.2fs;animation-fill-mode:both;animation-timing-function:ease-in-out;transform-origin:50%% 52%%' % T2),
  'sha': ('0%{opacity:0}35%{opacity:1}90%{opacity:1}100%{opacity:0}', 'animation-duration:%.2fs;animation-delay:1.15s;animation-fill-mode:both' % (T2 - 1.15 + .3)),
  'stf': ('0%,90%{opacity:1}100%{opacity:0}', 'animation-duration:%.2fs;animation-fill-mode:both' % (T2 + .4)),
})
hole_css = (dup(hole_kf) + burst_css[burst_css.index('.dr{'):] +
  '@keyframes dsk{to{transform:rotate(360deg)}}.dsk{animation:dsk 2.2s linear infinite}.dsk2{animation:dsk 3.4s linear infinite reverse}'
  '.bob{animation:bob var(--bd) ease-in-out infinite alternate}@keyframes bob{from{transform:translateY(-5px)}to{transform:translateY(5px)}}')

RING = '-webkit-mask: radial-gradient(circle, transparent 21%, #000 23.5%, #000 34%, transparent 58%); mask: radial-gradient(circle, transparent 21%, #000 23.5%, #000 34%, transparent 58%)'
def disk(extra=''):
    L = lambda bg: '<div style="position: absolute; inset: 0; border-radius: 50%; background: ' + bg + '; ' + RING + '"></div>'
    return ('<div style="position: absolute; left: -340px; top: -340px; width: 680px; height: 680px' + extra + '"><div style="position: absolute; left: 0; top: 0; width: 680px; height: 680px; transform: rotateX(79deg)">'
      + L('radial-gradient(circle, rgba(255,255,240,.85) 23%, rgba(232,255,165,.7) 26%, rgba(200,255,61,.38) 32%, rgba(200,255,61,.1) 44%, rgba(200,255,61,0) 57%)')
      + L('conic-gradient(from 100deg, rgba(9,9,11,0), rgba(9,9,11,.5) 40%, rgba(9,9,11,.55) 55%, rgba(9,9,11,0) 90%)')
      + '</div></div>')

CARD = ('<div style="position: absolute; left: 0; top: 0; box-sizing: border-box; transform: translate(-50%,-50%) rotate(calc({{c.tl}} - {{c.t0}})) scale({{c.s}}); width: {{c.w}}; min-height: {{c.h}}; padding: {{c.pad}}; '
        'background: {{c.bg}}; color: {{c.fg}}; border: {{c.bd2}}; border-radius: {{c.rad}}; box-shadow: 0 24px 50px rgba(0,0,0,.5), 0 2px 6px rgba(0,0,0,.3); font: 500 12px Inter, sans-serif; line-height: 1.4">'
        '<div style="font-size: 10px; font-weight: 700; letter-spacing: .05em; color: {{c.l1c}}">{{c.l1}}</div><div style="font: {{c.f2}}; line-height: 1.3">{{c.l2}}</div>'
        '<div style="margin-top: 4px; font-size: 10.5px; opacity: .6">{{c.l3}}</div></div>')

hole_block = ('''  <div aria-hidden="true" class="cam" style="position: absolute; inset: 0; pointer-events: none; z-index: 1">
    <div class="stf" style="position: absolute; inset: 0"><sc-for list="{{ stars }}" as="t" hint-placeholder-count="40"><i style="position: absolute; left: {{t.x}}; top: {{t.y}}; width: {{t.z}}; height: {{t.z}}; border-radius: 50%; background: #F4F4F0; opacity: {{t.o}}"></i></sc-for></div>
    <div class="sha" style="position: absolute; left: 50%; top: 447px; width: 1300px; height: 1300px; margin: -650px 0 0 -650px; border-radius: 50%; background: radial-gradient(circle, rgba(0,0,0,.55) 0%, rgba(0,0,0,.25) 30%, rgba(0,0,0,0) 60%)"></div>
    <sc-for list="{{ clutter }}" as="c" hint-placeholder-count="15"><div class="orb" style="position: absolute; left: 50%; top: 447px; width: 0; height: 0; --t0: {{c.t0}}; --dt: {{c.dt}}; animation-delay: {{c.d}}; animation-duration: {{c.du}}"><div class="inr" style="position: absolute; left: 0; top: 0; --r0: {{c.r0}}; animation-delay: {{c.d}}; animation-duration: {{c.du}}"><div class="cfi" style="position: absolute; left: 0; top: 0; --do: {{c.o}}; animation-delay: {{c.fi}}"><div class="bob" style="position: absolute; left: 0; top: 0; --bd: {{c.bd}}">''' + CARD + '''</div></div></div></div></sc-for>
    <span class="cap" style="position: absolute; left: 50%; top: 447px; white-space: nowrap; font-family: 'Space Grotesk', sans-serif; font-size: 34px; font-weight: 600; letter-spacing: -.035em; color: #F4F4F0">Your business is <span style="color: #C8FF3D">everywhere.</span></span>
    <div class="bh" style="position: absolute; left: 50%; top: 447px; width: 0; height: 0"><div style="position: absolute; left: 0; top: 0; transform: rotate(-8deg)">
      <div style="position: absolute; left: -440px; top: -440px; width: 880px; height: 880px; border-radius: 50%; background: radial-gradient(circle, rgba(220,255,150,.18), rgba(200,255,61,.06) 32%, rgba(200,255,61,0) 62%)"></div>
      ''' + disk() + '''
      <div id="bhs-back" style="position: absolute; left: 0; top: 0"></div>
      <div style="position: absolute; left: -116px; top: -116px; width: 232px; height: 232px; border-radius: 50%; background: linear-gradient(180deg, rgba(255,255,240,1) 0%, rgba(230,255,160,.85) 20%, rgba(200,255,61,.18) 48%, rgba(200,255,61,.22) 68%, rgba(240,255,200,.62) 100%); -webkit-mask: radial-gradient(circle closest-side, transparent 62%, #000 64.5%, #000 72%, transparent 96%); mask: radial-gradient(circle closest-side, transparent 62%, #000 64.5%, #000 72%, transparent 96%); filter: blur(1.6px)"></div>
      <div style="position: absolute; left: -74px; top: -74px; width: 148px; height: 148px; border-radius: 50%; background: #000; box-shadow: 0 0 0 1.5px rgba(255,255,236,.95), 0 0 18px 3px rgba(220,255,140,.6), 0 0 70px 22px rgba(0,0,0,.9)"></div>
      ''' + disk('; -webkit-mask-image: linear-gradient(to bottom, transparent 50.5%, #000 54%); mask-image: linear-gradient(to bottom, transparent 50.5%, #000 54%)') + '''
      <div id="bhs-front" style="position: absolute; left: 0; top: 0"></div>
    </div></div>
  </div>
''')
hb = burst_body
hb = hb.replace('    <div class="core" style="position: absolute; left: 50%; top: 52%; width: 18px; height: 18px; margin: -9px; border-radius: 50%; background: #F4FFD6; box-shadow: 0 0 30px 12px rgba(200,255,61,.8)"></div>\n', '')
hb = hb.replace('  <div class="shake" aria-hidden="true"', hole_block + '  <div class="shake" aria-hidden="true"', 1)
for a, b in [('animation-delay: 1.05s', 'animation-delay: %.2fs' % (E2 + 1.05)), ('animation-delay: 1.85s', 'animation-delay: %.2fs' % (E2 + 1.85)),
             ('animation-delay: 1.95s', 'animation-delay: %.2fs' % (E2 + 1.95)), ('animation-delay: 2.05s', 'animation-delay: %.2fs' % (E2 + 2.05)),
             ('animation-delay: .4s"', 'animation-delay: %.2fs"' % (E2 + .4)),
             ('<button type="button" class="rp" onClick="{{ replay }}" style="left: 50%; bottom: 28px; transform: translateX(-50%)">↻ Replay the explosion</button>',
              '<div class="up" style="position: absolute; left: 0; right: 0; bottom: 28px; z-index: 9; display: flex; justify-content: center; animation-delay: %.2fs"><button type="button" class="rp" onClick="{{ replay }}" style="position: relative">↻ Replay</button></div>' % (E2 + 2.4))]:
    assert a in hb, a; hb = hb.replace(a, b)

CLUTTER_JS = r"""
    const it = (o) => Object.assign({ w: '180px', h: '0px', pad: '11px 14px', bg: '#1A1A20', fg: '#ECECE8', bd2: '1px solid #2C2C34', rad: '14px', l1: '', l1c: '#9A9AA3', l2: '', f2: "500 14px Inter, sans-serif", l3: '' }, o);
    const cin = (t, tm, w) => it({ w, bg: '#202C33', fg: '#E9EDEF', bd2: 'none', rad: '14px 14px 14px 4px', l2: t, l3: tm });
    const cout = (t, tm, w) => it({ w, bg: '#005C4B', fg: '#E9EDEF', bd2: 'none', rad: '14px 14px 4px 14px', l2: t, l3: tm + ' ✓✓' });
    const sticky = (t, c) => it({ w: '138px', h: '112px', pad: '15px', bg: c, fg: '#2B2410', bd2: 'none', rad: '3px', l2: t, f2: "italic 600 18px Fraunces, serif" });
    const P = [
      [cin('Price koto?', '10:42 pm', '148px'), 250, 178, 'n', -4],
      [cout('Size M ache, apu?', '10:43 pm', '184px'), 1160, 150, 'm', 3],
      [it({ w: '236px', l1: 'bKash', l1c: '#E2136E', l2: 'Received Tk 1,450 from 01X•••••21', f2: "500 13px Inter, sans-serif", l3: 'TrxID 9KD3XQ2L' }), 300, 650, 'n', 3],
      [sticky('Restock black tees!!', '#F5E07A'), 565, 150, 'm', -7],
      [it({ w: '214px', h: '70px', bg: 'repeating-linear-gradient(#EFE9DC 0 21px, #D9CFBC 21px 22px)', fg: '#2B2118', bd2: 'none', rad: '4px', l2: 'Rahim, 2 tees, COD', f2: "italic 600 15px Fraunces, serif", l3: 'Nila, 1 hoodie, paid' }), 1105, 652, 'n', -3],
      [it({ w: '104px', bg: '#F4F4F0', fg: '#0B0B0E', bd2: 'none', rad: '10px', l1: 'TEE', l1c: '#6A6A72', l2: '৳1,450', f2: "700 21px 'Space Grotesk', sans-serif" }), 905, 178, 'n', 6],
      [it({ w: '232px', bg: '#242526', fg: '#E4E6EB', bd2: '1px solid #3A3B3C', l1: 'Kapor Ghor · 2h', l1c: '#B0B3B8', l2: 'New drop! Inbox to order', l3: '128 likes · 46 comments' }), 170, 428, 'm', -2],
      [it({ w: '180px', l1: 'SAT · 8:00 PM', l1c: '#C8FF3D', l2: 'Table for 4', f2: "600 16px 'Space Grotesk', sans-serif", l3: 'Rafi · 01X•••••90' }), 1275, 420, 'm', 2],
      [it({ w: '176px', bg: '#0A7CFF', fg: '#FFFFFF', bd2: 'none', rad: '16px 16px 16px 4px', l2: 'Menu ta pathan?', l3: 'Messenger' }), 890, 735, 'f', -3],
      [it({ w: '196px', l1: 'MISSED CALL', l1c: '#FF5F57', l2: '01X•••••44 (3)', f2: "600 15px Inter, sans-serif", l3: 'Yesterday' }), 555, 768, 'f', 2],
      [it({ w: '190px', l1: 'LOW STOCK', l1c: '#FF7A59', l2: 'Rain Hoodie · 3 left', f2: "600 14px Inter, sans-serif", l3: 'Last checked: ?' }), 1300, 272, 'f', -2],
      [it({ w: '222px', l1: 'Nagad', l1c: '#F6921E', l2: 'Cash in Tk 800 from 01X•••••07', f2: "500 13px Inter, sans-serif", l3: 'TxnID 7H2MQ81' }), 405, 318, 'f', 2],
      [sticky('Who paid?? check SMS', '#F7B2C4'), 1030, 332, 'f', 6],
      [cin('Delivery charge koto?', '10:44 pm', '184px'), 735, 262, 'f', -2],
      [it({ w: '160px', l1: 'INSTAGRAM', l1c: '#F77737', l2: '1.7M views', f2: "700 18px 'Space Grotesk', sans-serif", l3: 'Reel · 3 days ago' }), 712, 652, 'f', 2]
    ];
    const DEP = { n: [1.06, 1], m: [.92, .9], f: [.8, .62] };
    this.clutter = P.map(([k, x, y, dp, tl], i) => {
      const dx = x - 720, dy = y - 447, r0 = Math.hypot(dx, dy), t0 = Math.atan2(dy, dx) * 180 / Math.PI;
      return Object.assign({}, k, { t0: t0.toFixed(1) + 'deg', r0: r0.toFixed(0) + 'px', tl: tl + 'deg', s: DEP[dp][0], o: DEP[dp][1],
        dt: (150 + rnd() * 70).toFixed(0) + 'deg', d: (1.38 + (r0 / 720) * .62 + rnd() * .05).toFixed(2) + 's', du: (1.15 + rnd() * .18).toFixed(2) + 's',
        fi: (0.05 + i * 0.045).toFixed(2) + 's', bd: (3.6 + rnd() * 2).toFixed(1) + 's' });
    });
    this.stars = Array.from({ length: 70 }, () => ({ x: (rnd() * 1440).toFixed(0) + 'px', y: (rnd() * 860).toFixed(0) + 'px', z: rnd() < .2 ? '2px' : '1px', o: (.08 + rnd() * .28).toFixed(2) }));
"""
WARP_JS = """  componentDidMount() {
    this.t0 = performance.now();
    const NS = 'http://www.w3.org/2000/svg';
    const mk = () => { const v = document.createElementNS(NS, 'svg'); v.setAttribute('viewBox', '-400 -200 800 400'); v.setAttribute('width', '800'); v.setAttribute('height', '400'); v.setAttribute('aria-hidden', 'true');
      v.style.cssText = 'position:absolute;left:-400px;top:-200px;overflow:visible;filter:drop-shadow(0 0 6px rgba(200,255,61,.8))'; return v; };
    this.R = []; for (let i = 0; i < 15; i++) this.R.push(88 + i * 17 + (i % 2) * 4);
    this.sv = [mk(), mk()]; this.paths = [[], []];
    for (let h = 0; h < 2; h++) for (let i = 0; i < this.R.length; i++) {
      const pth = document.createElementNS(NS, 'path');
      pth.setAttribute('fill', 'none'); pth.setAttribute('stroke', i < 4 ? '#F6FFE0' : '#C8FF3D'); pth.setAttribute('stroke-linecap', 'round');
      pth.setAttribute('stroke-width', Math.max(.7, 1.7 - i * .07).toFixed(2)); pth.setAttribute('opacity', Math.max(.18, .85 - i * .048).toFixed(2));
      if (i % 3 === 1) pth.setAttribute('stroke-dasharray', (30 + i * 4) + ' ' + (14 + i * 2));
      this.sv[h].appendChild(pth); this.paths[h].push(pth);
    }
    // when and where each piece hits the disk (in the disk's own tilted frame)
    this.kicks = this.clutter.map((c) => { const a = (parseFloat(c.t0) + parseFloat(c.dt) + 8) * Math.PI / 180;
      return { ta: parseFloat(c.d) + parseFloat(c.du) * .9, ang: Math.atan2(Math.sin(a) / .2, Math.cos(a)) }; });
    const loop = (now) => { this.raf = requestAnimationFrame(loop); try { this.drawStreams(now); } catch (e) {} };
    this.raf = requestAnimationFrame(loop);
  }
  componentWillUnmount() { cancelAnimationFrame(this.raf); }
  drawStreams(now) {
    const t = (now - this.t0) / 1000;
    if (t < 1.05 || t > TEND) return;
    const back = document.getElementById('bhs-back'), front = document.getElementById('bhs-front');
    if (!back || !front) return;
    if (this.sv[0].parentNode !== back) back.appendChild(this.sv[0]);
    if (this.sv[1].parentNode !== front) front.appendChild(this.sv[1]);
    let energy = 0; const act = [];
    for (const k of this.kicks) { const d = t - k.ta; if (d >= 0 && d < 1.4) { const e = Math.exp(-d / .38); energy += e; act.push([k.ang + d * 2.4, e]); } }
    const q = .2, N = 64;
    for (let i = 0; i < this.R.length; i++) {
      const r0 = this.R[i], amp = 1.4 + i * .5, ph = t * (2.4 - i * .08) + i * .8;
      for (let h = 0; h < 2; h++) {
        let d = '';
        for (let j = 0; j <= N; j++) {
          const th = (h === 0 ? Math.PI : 0) + Math.PI * j / N;
          let r = r0 + 3.5 * Math.sin(4 * th + ph * .7 + i);
          let w = amp * Math.sin(3 * th - ph) + amp * .55 * Math.sin(5 * th + ph * 1.3 + i);
          for (const [a, e] of act) { const dd = Math.atan2(Math.sin(th - a), Math.cos(th - a)); const g = Math.exp(-(dd * dd) / .55) * e; w += 13 * g * Math.sin(dd * 3.5 - t * 8 + i * .25) * (1 - i * .035); r += 7 * g; }
          d += (j ? 'L' : 'M') + (r * Math.cos(th)).toFixed(1) + ' ' + (r * q * Math.sin(th) + w).toFixed(1);
        }
        this.paths[h][i].setAttribute('d', d);
        if (i % 3 === 1) this.paths[h][i].setAttribute('stroke-dashoffset', (-t * 140).toFixed(1));
      }
    }
    this.sv[0].style.opacity = this.sv[1].style.opacity = String(Math.min(1, .72 + energy * .28));
  }
""".replace('TEND', '%.2f' % (T2 + .15))

hj = burst_js
for a, b in [("const T = 0.36;", "const T = %.2f;" % T2),
             ("d: (1.0 + (n++) * 0.09)", "d: (%.2f + (n++) * 0.09)" % (E2 + .98)),
             ("rings: [{ d: '.36s', c: '#C8FF3D' }, { d: '.46s', c: 'rgba(244,244,240,.7)' }, { d: '.6s', c: 'rgba(200,255,61,.5)' }],",
              "rings: [{ d: '%.2fs', c: '#C8FF3D' }, { d: '%.2fs', c: 'rgba(244,244,240,.7)' }, { d: '%.2fs', c: 'rgba(200,255,61,.5)' }]," % (E2 + .36, E2 + .46, E2 + .6)),
             ("    this.embers = EM;\n", "    this.embers = EM;\n" + CLUTTER_JS),
             ("  renderVals() {", WARP_JS + "  renderVals() {"),
             ("replay: () => this.setState({ ph: st.ph === 'p1' ? 'p2' : 'p1' })", "replay: () => { this.t0 = performance.now(); this.setState({ ph: st.ph === 'p1' ? 'p2' : 'p1' }); }"),
             ("      ph: st.ph, sparks: this.sparks,", "      ph: st.ph, sparks: this.sparks, clutter: this.clutter, stars: this.stars,")]:
    assert a in hj, a[:40]; hj = hj.replace(a, b)
open(OUT + 'HeroHole.dc.html', 'w').write(page('Webbo hero · Black hole', hole_css, hb, hj))
print('HeroHole.dc.html')
