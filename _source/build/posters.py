"""Webbo launch posters: 3 posters x 2 formats (9:16 story, 1:1 square).
Writes standalone HTML pages (for stills + videos) and canvas boards (live, animated)."""
import os, sys
sys.path.insert(0, '/home/claude/webbo-build')
import logos

OUT = '/home/claude/posters/'
CANVAS = '/home/claude/webbo-canvas/project/'
os.makedirs(OUT, exist_ok=True)
IMG_LOCAL = {'shop': '/home/claude/webbo-site/assets/img/osthir-desk.jpg', 'rest': '/home/claude/webbo-site/assets/img/kaash-desk.jpg',
             'event': '/home/claude/webbo-site/assets/img/tno-tix-full.jpg', 'creator': '/home/claude/webbo-site/assets/img/anon-full.jpg'}
IMG_BLOB = {'shop': '/_blob/fa3925a2595738e27ac536018d6dd8bc', 'rest': '/_blob/f2324d4f890b744d8c10facab54aa06b',
            'event': '/_blob/1f4bf8d4d5b5906ff1874154d27d4513', 'creator': '/_blob/cdec1e2e63cdb892a36d6d44623510f9'}

inner, vb = logos.lockup('L0', '#F4F4F0', '#C8FF3D', False)
LOGO = logos.svg(inner, vb, style='height:var(--logo);width:auto;display:block')

ICON = {
    'phone': '<rect x="7" y="2.5" width="10" height="19" rx="2.5"/><path d="M11 18.5h2"/>',
    'lang': '<path d="M4 5h9M8.5 3v2M6 5c0 4 3 7 7 8M11 5c-.5 3.5-3 6.5-7 8"/><path d="M13 21l4-9 4 9M14.5 18h5"/>',
    'pay': '<rect x="2.5" y="5.5" width="19" height="13" rx="2.5"/><path d="M2.5 10h19M6.5 15h3"/>',
    'sys': '<rect x="3" y="3" width="7" height="7" rx="1.5"/><rect x="14" y="3" width="7" height="7" rx="1.5"/><rect x="3" y="14" width="7" height="7" rx="1.5"/><path d="M14 17.5h7M17.5 14v7"/>',
    'chat': '<path d="M20 11.5a8 8 0 0 1-11.8 7L4 20l1.5-4A8 8 0 1 1 20 11.5z"/>',
    'eye': '<path d="M2 12s3.6-7 10-7 10 7 10 7-3.6 7-10 7-10-7-10-7z"/><circle cx="12" cy="12" r="3"/>',
    'build': '<path d="M14.5 6.5l3 3M4 20l3.5-.8L19 7.7a2.1 2.1 0 0 0-3-3L4.5 16.2z"/>',
    'rocket': '<path d="M5 15c-1.5 1.5-2 5-2 5s3.5-.5 5-2M9 15l-3-3c1.5-5 6-9 13-9 0 7-4 11.5-9 13z"/><circle cx="14.5" cy="9.5" r="1.8"/>',
}


def ic(k, cls=''):
    return f'<svg class="{cls}" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.7" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">{ICON[k]}</svg>'


CSS = r'''
*{box-sizing:border-box;margin:0}
.pp{position:relative;width:var(--W);height:var(--H);overflow:hidden;background:#09090B;color:#F4F4F0;font-family:Inter,sans-serif;-webkit-font-smoothing:antialiased;isolation:isolate}
.pp .bg{position:absolute;inset:-20%;z-index:-2;background:radial-gradient(42% 32% at 78% 18%,rgba(140,175,60,.55),transparent 70%),radial-gradient(40% 34% at 10% 86%,rgba(100,130,40,.38),transparent 70%),radial-gradient(30% 24% at 60% 70%,rgba(200,255,61,.10),transparent 70%);animation:drift 8s ease-in-out infinite alternate}
@keyframes drift{to{transform:translate(-3%,2%) scale(1.05)}}
.pp .grain{position:absolute;inset:0;z-index:-1;opacity:.07;background-image:url("data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' width='160' height='160'%3E%3Cfilter id='n'%3E%3CfeTurbulence type='fractalNoise' baseFrequency='.85' numOctaves='2'/%3E%3C/filter%3E%3Crect width='160' height='160' filter='url(%23n)'/%3E%3C/svg%3E")}
.pp .loop{position:absolute;inset:0;animation:loopfade 8s linear infinite both}
@keyframes loopfade{0%{opacity:0}5%{opacity:1}93%{opacity:1}100%{opacity:0}}
.top{position:absolute;left:var(--pad);right:var(--pad);top:var(--pad);display:flex;justify-content:space-between;align-items:center}
.eb{font:600 var(--eb)/1 Inter,sans-serif;letter-spacing:.18em;color:#C8FF3D}
.up{opacity:0;transform:translateY(40px);animation:up 1s cubic-bezier(.16,1,.3,1) both}
@keyframes up{to{opacity:1;transform:none}}
.pop{opacity:0;transform:scale(.85);animation:pop .9s cubic-bezier(.34,1.56,.64,1) both}
@keyframes pop{to{opacity:1;transform:none}}
.h{font-family:"Space Grotesk",sans-serif;font-weight:700;letter-spacing:-.05em;line-height:.98}
.h .ln{display:block;overflow:hidden;padding-bottom:.06em}
.h .ln>span{display:inline-block;transform:translateY(110%);animation:rise 1s cubic-bezier(.16,1,.3,1) both}
@keyframes rise{to{transform:none}}
.lime{color:#C8FF3D}
.box{display:inline-block;padding:0 .18em .04em;border-radius:.16em;background:#C8FF3D;color:#0B0B0E}
.mute{color:#8A8A93}
.sub{font:400 var(--sub)/1.45 Inter,sans-serif;color:#C9C9CF}
.chip{display:inline-flex;align-items:center;gap:.6em;padding:.55em 1em;border-radius:999px;border:1px solid rgba(244,244,240,.14);background:rgba(255,255,255,.04);font:600 var(--eb) Inter,sans-serif;letter-spacing:.14em}
.chip i{width:.6em;height:.6em;border-radius:50%;background:#C8FF3D;box-shadow:0 0 .8em #C8FF3D;animation:blink 1.6s ease-in-out infinite}
@keyframes blink{50%{opacity:.3}}
.cta{position:absolute;left:var(--pad);right:var(--pad);bottom:var(--pad);display:flex;align-items:center;justify-content:space-between;gap:20px;padding:var(--ctap);border-radius:999px;background:#C8FF3D;color:#0B0B0E;box-shadow:0 20px 60px rgba(200,255,61,.25)}
.cta b{font:700 var(--ctaf) "Space Grotesk",sans-serif;letter-spacing:-.02em}
.cta span{display:flex;align-items:center;gap:.5em;font:600 var(--ctas) Inter,sans-serif}
.cta svg{width:1.3em;height:1.3em}
.url{position:absolute;left:0;right:0;bottom:calc(var(--pad) * .35);text-align:center;font:500 var(--eb) Inter,sans-serif;color:#8A8A93;letter-spacing:.06em}
/* poster 1: orbit */
.orb{position:absolute;left:50%;width:var(--orb);height:var(--orb);margin-left:calc(var(--orb) / -2)}
.orb .hole{position:absolute;left:50%;top:50%;width:26%;height:26%;margin:-13% 0 0 -13%;border-radius:50%;background:#000;box-shadow:0 0 0 2px rgba(200,255,61,.5),0 0 80px 20px rgba(200,255,61,.28),inset 0 0 40px rgba(200,255,61,.25)}
.orb .ring{position:absolute;inset:6%;border-radius:50%;border:1.5px solid rgba(200,255,61,.28);transform:rotateX(68deg)}
.orb .ring2{inset:20%;border-color:rgba(244,244,240,.12)}
.orb .spin{position:absolute;inset:0;animation:spin 16s linear infinite}
@keyframes spin{to{transform:rotate(360deg)}}
.orb .card{position:absolute;width:34%;aspect-ratio:4/3;margin:-12.75% 0 0 -17%}
.orb .card .im{height:calc(100% - 26px);border-radius:8px;background-size:100% auto;background-position:50% 0;background-repeat:no-repeat;background-color:#141419;animation:pan 8s ease-in-out infinite alternate}
@keyframes pan{to{background-position:50% 40%}}
.orb .card .lb{display:flex;align-items:center;gap:6px;height:26px;padding:0 4px;font:600 calc(var(--orb) * .024) "Space Grotesk",sans-serif;white-space:nowrap}
.orb .card .lb:before{content:"";width:6px;height:6px;border-radius:50%;background:#C8FF3D}
.orb .card .c{height:100%;border-radius:12px;padding:5px 5px 0;background:#101013;box-shadow:0 20px 50px rgba(0,0,0,.6),0 0 0 1px rgba(200,255,61,.35)}
@keyframes counter{to{transform:rotate(-360deg)}}
/* poster 2: tiles */
.tiles{position:absolute;left:var(--pad);right:var(--pad);display:grid;grid-template-columns:1fr 1fr;gap:var(--gap)}
.tile{position:relative;border-radius:var(--rad);padding:var(--tp);background:#111114;border:1px solid rgba(244,244,240,.09);overflow:hidden;isolation:isolate}
.tile:after{content:"";position:absolute;inset:0;border-radius:inherit;padding:1.5px;background:conic-gradient(from var(--a,0deg),transparent 0 70%,rgba(200,255,61,.95) 82%,transparent 92%);-webkit-mask:linear-gradient(#000 0 0) content-box,linear-gradient(#000 0 0);-webkit-mask-composite:xor;mask:linear-gradient(#000 0 0) content-box exclude,linear-gradient(#000 0 0);animation:edge 4s linear infinite}
@property --a{syntax:"<angle>";inherits:false;initial-value:0deg}
@keyframes edge{to{--a:360deg}}
.tile .ti{width:var(--ti);height:var(--ti);border-radius:28%;background:#C8FF3D;color:#0B0B0E;display:grid;place-items:center}
.tile .ti svg{width:56%;height:56%}
.tile b{display:block;margin-top:var(--tgap);font:700 var(--tt)/1.1 "Space Grotesk",sans-serif;letter-spacing:-.03em}
.tile small{display:block;margin-top:.5em;font:400 var(--ts)/1.4 Inter,sans-serif;color:#A6A6AE}
.tile.lime{background:#C8FF3D;color:#0B0B0E}.tile.lime small{color:rgba(11,11,14,.7)}.tile.lime .ti{background:#0B0B0E;color:#C8FF3D}
/* poster 3: steps */
.steps{position:absolute;left:var(--pad);right:var(--pad)}
.steps .rail{position:absolute;left:calc(var(--dot) / 2 - 1.5px);top:calc(var(--dot) / 2);bottom:calc(var(--dot) / 2);width:3px;background:rgba(244,244,240,.1);border-radius:3px}
.steps .rail i{position:absolute;left:0;right:0;top:0;height:100%;background:#C8FF3D;border-radius:3px;transform-origin:top;transform:scaleY(0);animation:grow 2.4s cubic-bezier(.65,0,.35,1) 1.3s both;box-shadow:0 0 12px rgba(200,255,61,.6)}
@keyframes grow{to{transform:scaleY(1)}}
.st{position:relative;display:grid;grid-template-columns:var(--dot) 1fr;gap:var(--sgap);align-items:start;margin-bottom:var(--smb)}
.st:last-child{margin-bottom:0}
.st .dot{width:var(--dot);height:var(--dot);border-radius:50%;background:#111114;border:1.5px solid rgba(244,244,240,.18);display:grid;place-items:center;color:#C8FF3D;position:relative;z-index:1}
.st .dot svg{width:46%;height:46%}
.st .dot.on{background:#C8FF3D;color:#0B0B0E;border-color:#C8FF3D;animation:lit .5s ease both}
@keyframes lit{from{background:#111114;color:#C8FF3D;border-color:rgba(244,244,240,.18)}}
.st .n{font:700 var(--eb) Inter,sans-serif;letter-spacing:.16em;color:#C8FF3D}
.st b{display:block;margin-top:.3em;font:700 var(--stt)/1.08 "Space Grotesk",sans-serif;letter-spacing:-.03em}
.st small{display:block;margin-top:.35em;font:400 var(--sts)/1.4 Inter,sans-serif;color:#A6A6AE}
.grid4{position:absolute;left:var(--pad);right:var(--pad);display:grid;grid-template-columns:1fr 1fr;gap:var(--gap)}
.grid4 .sq{border-radius:var(--rad);padding:var(--tp);background:#111114;border:1px solid rgba(244,244,240,.09)}
.grid4 .sq .n{font:700 var(--sqn)/1 "Space Grotesk",sans-serif;color:#C8FF3D;letter-spacing:-.04em}
.grid4 .sq b{display:block;margin-top:.5em;font:700 var(--tt)/1.1 "Space Grotesk",sans-serif;letter-spacing:-.03em}
.grid4 .sq small{display:block;margin-top:.4em;font:400 var(--ts)/1.4 Inter,sans-serif;color:#A6A6AE}
'''

FMT = {
    'story': {'W': 1080, 'H': 1920, 'pad': '80px', 'logo': '46px', 'eb': '22px', 'sub': '34px', 'ctap': '30px 30px 30px 44px', 'ctaf': '40px', 'ctas': '26px',
              'orb': '780px', 'gap': '22px', 'rad': '34px', 'tp': '40px', 'ti': '84px', 'tgap': '34px', 'tt': '40px', 'ts': '25px',
              'dot': '86px', 'sgap': '34px', 'smb': '56px', 'stt': '46px', 'sts': '27px', 'sqn': '64px'},
    'square': {'W': 1080, 'H': 1080, 'pad': '64px', 'logo': '38px', 'eb': '18px', 'sub': '26px', 'ctap': '22px 22px 22px 34px', 'ctaf': '30px', 'ctas': '20px',
               'orb': '480px', 'gap': '16px', 'rad': '26px', 'tp': '26px', 'ti': '58px', 'tgap': '20px', 'tt': '29px', 'ts': '18.5px',
               'dot': '58px', 'sgap': '22px', 'smb': '22px', 'stt': '30px', 'sts': '19px', 'sqn': '46px'},
}


def d(t):
    return f'animation-delay:{t:.2f}s'


def head(f):
    return f'''<div class="top up" style="{d(.15)}">{LOGO}<span class="eb">WEB STUDIO · DHAKA</span></div>'''


def cta(f, line):
    return f'''<div class="cta up" style="{d(2.3)}"><b>{line}</b><span>{ic('chat')}01998 076 384</span></div><div class="url up" style="{d(2.5)}">webbostudioz.github.io</div>'''


def poster1(f, img):
    s = f == 'story'
    cards = [('shop', 'Online shop', 0), ('rest', 'Restaurant', 90), ('event', 'Event', 180), ('creator', 'Creator', 270)]
    import math
    cs = ''.join(f'<div class="card pop" style="left:{50 + 41 * math.cos(math.radians(a)):.1f}%;top:{50 + 41 * math.sin(math.radians(a)):.1f}%;{d(1.4 + i * .15)}"><div class="c" style="animation:counter 16s linear infinite"><div class="im" style="background-image:url({img[k]})"></div><div class="lb">{n}</div></div></div>'
                 for i, (k, n, a) in enumerate(cards))
    if s:
        txt = f'''<div style="position:absolute;left:var(--pad);right:var(--pad);top:220px">
      <span class="chip up" style="{d(.3)}"><i></i>NOW OPEN</span>
      <h1 class="h" style="font-size:150px;margin-top:40px"><span class="ln"><span style="{d(.45)}">We're</span></span><span class="ln"><span style="{d(.55)}"><span class="box">open.</span></span></span></h1>
      <p class="sub up" style="{d(.9)};margin-top:34px;max-width:860px">Websites for Dhaka shops, restaurants, events and creators. In Bangla and English.</p></div>
      <div class="orb pop" style="top:860px;{d(1.1)}"><div class="ring"></div><div class="ring ring2"></div><div class="hole"></div><div class="spin">{cs}</div></div>'''
    else:
        txt = f'''<div style="position:absolute;left:var(--pad);width:430px;top:170px">
      <span class="chip up" style="{d(.3)}"><i></i>NOW OPEN</span>
      <h1 class="h" style="font-size:104px;margin-top:28px"><span class="ln"><span style="{d(.45)}">We're</span></span><span class="ln"><span style="{d(.55)}"><span class="box">open.</span></span></span></h1>
      <p class="sub up" style="{d(.9)};margin-top:24px">Websites for Dhaka shops, restaurants, events and creators. In Bangla and English.</p></div>
      <div class="orb pop" style="left:auto;right:100px;margin:0;top:230px;{d(1.1)}"><div class="ring"></div><div class="ring ring2"></div><div class="hole"></div><div class="spin">{cs}</div></div>'''
    return txt + cta(f, 'Get a free mockup →')


def poster2(f, img):
    s = f == 'story'
    T = [('phone', 'Made for phones', 'Fast and easy on any phone, where your customers are.', ''),
         ('lang', 'Bangla + English', 'Every page in both, with one tap to switch.', ''),
         ('pay', 'bKash, Nagad & card', 'Take orders and payments right on your site.', ''),
         ('sys', 'The system behind it', 'Orders, bookings, stock and your own dashboard.', 'lime')]
    tiles = ''.join(f'<div class="tile pop {c}" style="{d(1.1 + i * .16)}"><div class="ti">{ic(k)}</div><b>{t}</b><small>{x}</small></div>' for i, (k, t, x, c) in enumerate(T))
    if s:
        return f'''<div style="position:absolute;left:var(--pad);right:var(--pad);top:210px">
      <span class="eb up" style="{d(.3)}">WHAT WE'RE ABOUT</span>
      <h1 class="h" style="font-size:112px;margin-top:30px"><span class="ln"><span style="{d(.45)}">Websites that</span></span><span class="ln"><span style="{d(.55)}" class="lime">sell, book</span></span><span class="ln"><span style="{d(.65)}">and get paid.</span></span></h1></div>
      <div class="tiles" style="top:840px">{tiles}</div>''' + cta(f, 'Get a free mockup →')
    return f'''<div style="position:absolute;left:var(--pad);right:var(--pad);top:150px">
      <span class="eb up" style="{d(.3)}">WHAT WE'RE ABOUT</span>
      <h1 class="h" style="font-size:72px;margin-top:20px"><span class="ln"><span style="{d(.45)}">Websites that <span class="lime">sell, book</span></span></span><span class="ln"><span style="{d(.55)}">and get paid.</span></span></h1></div>
      <div class="tiles" style="top:410px">{tiles}</div>''' + cta(f, 'Get a free mockup →')


def poster3(f, img):
    s = f == 'story'
    S = [('chat', 'Message us', 'Tell us about your business on WhatsApp.'),
         ('eye', 'Free mockup', 'See how your site could look. No payment, no commitment.'),
         ('build', 'We build it', 'About 10–15 days, with a written agreement.'),
         ('rocket', 'You go live', 'Plus 3 rounds of changes and 1 month of free fixes.')]
    if s:
        steps = ''.join(f'<div class="st up" style="{d(1.0 + i * .18)}"><div class="dot{" on" if True else ""}" style="animation-delay:{1.3 + i * .78:.2f}s">{ic(k)}</div><div><span class="n">STEP 0{i + 1}</span><b>{t}</b><small>{x}</small></div></div>' for i, (k, t, x) in enumerate(S))
        return f'''<div style="position:absolute;left:var(--pad);right:var(--pad);top:210px">
      <span class="eb up" style="{d(.3)}">HOW IT WORKS</span>
      <h1 class="h" style="font-size:104px;margin-top:30px"><span class="ln"><span style="{d(.45)}">From a message</span></span><span class="ln"><span style="{d(.55)}">to a <span class="box">live site.</span></span></span></h1></div>
      <div class="steps" style="top:760px"><div class="rail"><i></i></div>{steps}</div>''' + cta(f, 'Start with step 01 →')
    sq = ''.join(f'<div class="sq pop" style="{d(1.0 + i * .16)}"><div class="n">0{i + 1}</div><b>{t}</b><small>{x}</small></div>' for i, (k, t, x) in enumerate(S))
    return f'''<div style="position:absolute;left:var(--pad);right:var(--pad);top:150px">
      <span class="eb up" style="{d(.3)}">HOW IT WORKS</span>
      <h1 class="h" style="font-size:70px;margin-top:20px"><span class="ln"><span style="{d(.45)}">From a message to a</span></span><span class="ln"><span style="{d(.55)}"><span class="box">live site.</span></span></span></h1></div>
      <div class="grid4" style="top:392px">{sq}</div>''' + cta(f, 'Start with step 01 →')


POSTERS = {1: ('We\'re open', poster1), 2: ('What we\'re about', poster2), 3: ('How it works', poster3)}
FONTS = '<link rel="preconnect" href="https://fonts.googleapis.com"><link href="https://fonts.googleapis.com/css2?family=Space+Grotesk:wght@500;700&family=Inter:wght@400;500;600;700&display=swap" rel="stylesheet">'


def body(n, f, img):
    v = FMT[f]
    style = ';'.join(f'--{k}:{x}px' if isinstance(x, int) else f'--{k}:{x}' for k, x in v.items())
    return f'<div class="pp" style="{style}"><div class="bg"></div><div class="grain"></div><div class="loop">{head(f)}{POSTERS[n][1](f, img)}</div></div>'


for n in POSTERS:
    for f in FMT:
        v = FMT[f]
        page = f'<!doctype html><html lang="en"><head><meta charset="utf-8"><title>Webbo poster {n} {f}</title>{FONTS}<style>html,body{{margin:0;background:#000}}{CSS}</style></head><body>{body(n, f, IMG_LOCAL)}</body></html>'
        open(OUT + f'p{n}-{f}.html', 'w').write(page)
        board = f'''<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<title>Webbo poster · {POSTERS[n][0]} · {f}</title>
<script src="./support.js"></script>
</head>
<body>
<x-dc>
<helmet>
{FONTS}
<style>body{{margin:0;background:#09090B}}{CSS}</style>
</helmet>
{body(n, f, IMG_BLOB)}
</x-dc>
</body>
</html>
'''
        open(CANVAS + f'Poster{n}{"S" if f == "story" else "Q"}.dc.html', 'w').write(board)
print('ok')
