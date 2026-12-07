# Puts the black hole hero on the real homepage (desktop Main.dc.html and phone HomePhone.dc.html).
# Base files: MainCalm.dc.html / PhoneCalm.dc.html (made by bgmock.py from orig/, calm background already in).
# Only the hero section is replaced; every other section and its animations stay exactly as they are.
OUT = '/home/claude/webbo-canvas/project/'
T = 3.45            # explosion moment (s)
E = T - .36         # shift used by the explosion parts (they were timed for an explosion at .36s)
P = 'hh-'           # prefix for every class here, so nothing clashes with the page's own classes

def f(x):
    return '%.2fs' % x

KF = {
  'orb':   ('from{transform:rotate(var(--t0))}to{transform:rotate(calc(var(--t0) + var(--dt)))}', 'animation-fill-mode:both;animation-timing-function:cubic-bezier(.62,0,.88,.5)'),
  'inr':   ('0%{transform:translateX(var(--r0)) scale(1,1);opacity:1;animation-timing-function:cubic-bezier(.3,0,.5,1)}'
            '16%{transform:translateX(calc(var(--r0) * 1.04)) scale(1,1);animation-timing-function:cubic-bezier(.55,0,.9,.55)}'
            '84%{transform:translateX(calc(var(--r0) * .16)) scale(.62,.2);opacity:.9;animation-timing-function:linear}'
            '100%{transform:translateX(0) scale(.15,.03);opacity:0}', 'animation-fill-mode:both;will-change:transform'),
  'cfi':   ('from{opacity:0;transform:translateY(16px)}to{opacity:var(--do);transform:none}', 'animation-duration:.8s;animation-fill-mode:both;animation-timing-function:cubic-bezier(.16,1,.3,1)'),
  'cap':   ('0%{opacity:0;transform:translate(-50%,-50%) translateY(10px)}20%{opacity:1;transform:translate(-50%,-50%)}66%{opacity:1;transform:translate(-50%,-50%) scale(1) rotate(0deg);animation-timing-function:cubic-bezier(.7,0,.95,.45)}100%{opacity:0;transform:translate(-50%,-50%) scale(.03,.02) rotate(60deg)}',
            'animation-duration:1.25s;animation-delay:.1s;animation-fill-mode:both'),
  'bh':    ('0%{transform:scale(0);opacity:0}6%{transform:scale(.35);opacity:1}40%{transform:scale(.86)}82%{transform:scale(1.05)}91%{transform:scale(1.13);animation-timing-function:cubic-bezier(.7,0,.9,.5)}97%{transform:scale(.18)}100%{transform:scale(0)}',
            'animation-duration:%s;animation-delay:1.2s;animation-fill-mode:both;animation-timing-function:cubic-bezier(.3,0,.4,1)' % f(T - 1.2)),
  'cam':   ('0%,30%{transform:scale(1)}94%{transform:scale(1.05)}100%{transform:scale(1)}', 'animation-duration:%s;animation-fill-mode:both;animation-timing-function:ease-in-out' % f(T)),
  'sha':   ('0%{opacity:0}35%{opacity:1}90%{opacity:1}100%{opacity:0}', 'animation-duration:%s;animation-delay:1.15s;animation-fill-mode:both' % f(T - 1.15 + .3)),
  # the intro's own dark sky: holds until the blast, then fades to show the page background
  'bd':    ('0%%,%d%%{opacity:1}100%%{opacity:0}' % int(100 * T / (T + 1.4)), 'animation-duration:%s;animation-fill-mode:both;animation-timing-function:ease-out' % f(T + 1.4)),
  'flash': ('0%{opacity:0}8%{opacity:.95}100%{opacity:0}', 'animation-duration:1.1s;animation-delay:%s;animation-fill-mode:both;animation-timing-function:ease-out' % f(E + .34)),
  'ring':  ('0%{transform:scale(.2);opacity:0}1%{opacity:.95}100%{transform:scale(26);opacity:0}', 'animation-duration:1.5s;animation-fill-mode:both;animation-timing-function:cubic-bezier(.1,.8,.3,1)'),
  'sh':    ('0%{transform:translate(-50%,-50%) scale(.1) rotate(0deg);opacity:0}5%{opacity:1}100%{transform:translate(calc(-50% + var(--dx)),calc(-50% + var(--dy))) rotate(var(--r)) scale(1);opacity:1}',
            'position:absolute;animation-duration:1.7s;animation-fill-mode:both;animation-timing-function:cubic-bezier(.06,.85,.18,1);will-change:transform'),
  'spk':   ('0%{transform:rotate(var(--a)) translateX(0) scaleX(.3);opacity:0}6%{opacity:1}30%{transform:rotate(var(--a)) translateX(calc(var(--d) * .6)) scaleX(1);opacity:1}100%{transform:rotate(var(--a)) translateX(var(--d)) scaleX(.15);opacity:0}',
            'position:absolute;transform-origin:0 50%;animation-fill-mode:both;animation-timing-function:cubic-bezier(.12,.75,.25,1);will-change:transform'),
  'shake': ('0%,100%{transform:none}12%{transform:translate(-9px,6px)}24%{transform:translate(8px,-7px)}38%{transform:translate(-6px,-3px)}52%{transform:translate(4px,4px)}70%{transform:translate(-2px,1px)}',
            'animation-duration:.55s;animation-delay:%s;animation-fill-mode:both' % f(E + .37)),
  'slam':  ('0%{opacity:0;transform:scale(2.1);filter:blur(14px)}55%{opacity:1;transform:scale(.95);filter:blur(0)}100%{opacity:1;transform:none;filter:blur(0)}',
            'display:inline-block;animation-duration:.75s;animation-fill-mode:both;animation-timing-function:cubic-bezier(.2,1.2,.4,1)'),
  'up':    ('from{opacity:0;transform:translateY(22px)}to{opacity:1;transform:none}', 'animation-duration:.9s;animation-fill-mode:both;animation-timing-function:cubic-bezier(.16,1,.3,1)'),
  'fab':   ('from{opacity:0;transform:scale(.6)}to{opacity:1;transform:none}', 'animation-duration:.6s;animation-delay:%s;animation-fill-mode:both;animation-timing-function:cubic-bezier(.34,1.56,.64,1)' % f(E + 2.3)),
  'nav':   ('from{opacity:0;transform:translateY(-10px)}to{opacity:1;transform:none}', 'animation-duration:.8s;animation-delay:%s;animation-fill-mode:both;animation-timing-function:cubic-bezier(.16,1,.3,1)' % f(E + 1.7)),
}
ONCE = ['orb', 'inr', 'cfi', 'cap', 'bh', 'cam', 'sha', 'bd', 'flash', 'ring', 'sh', 'spk', 'shake', 'slam', 'up', 'nav', 'fab']

def css():
    s = ''
    for k, (body, extra) in KF.items():
        s += '@keyframes %s%s{%s}.%s%s{animation-name:%s%s;%s}' % (P, k, body, P, k, P, k, extra)
    s += ('.hh-dr{animation:hh-dr var(--fd) ease-in-out 2s infinite alternate}@keyframes hh-dr{from{transform:translate(0,0)}to{transform:translate(var(--fx),var(--fy))}}'
          '.hh-bob{animation:hh-bob var(--bd) ease-in-out infinite alternate}@keyframes hh-bob{from{transform:translateY(-5px)}to{transform:translateY(5px)}}'
          '.hh-emb{animation:hh-emb var(--du) ease-in-out var(--de) infinite both}@keyframes hh-emb{0%{opacity:0;transform:translateY(0)}20%{opacity:var(--o)}80%{opacity:var(--o)}100%{opacity:0;transform:translateY(-46px)}}'
          '@keyframes hh-spin{to{transform:rotate(360deg)}}.hh-dsk{animation:hh-spin 2.2s linear infinite}'
          '.hh-line{animation:hh-line .5s cubic-bezier(.16,1,.3,1) both}.hh-line2{animation:hh-line2 .5s cubic-bezier(.16,1,.3,1) both}'
          '@keyframes hh-line{from{opacity:0;transform:translateY(8px)}to{opacity:1;transform:none}}@keyframes hh-line2{from{opacity:0;transform:translateY(8px)}to{opacity:1;transform:none}}'
          '.hh-pl{display:inline-flex;align-items:center;gap:8px;min-height:44px;padding:0 18px;border-radius:999px;border:1px solid #2E2E36;background:rgba(20,20,25,.6);color:#C9C9CF;font:500 15px Inter,"Hind Siliguri",sans-serif;cursor:pointer;transition:border-color .3s,color .3s,background .3s}'
          '.hh-pl:hover{border-color:#4A4A55;color:#F4F4F0}.hh-pl[aria-pressed="true"]{border-color:#C8FF3D;color:#F4F4F0;background:rgba(200,255,61,.08)}'
          '.hh-full{background-size:100% auto;background-position:50% 0;background-repeat:no-repeat;background-color:#141419;animation:hh-pan 12s ease-in-out .6s infinite alternate}'
          '@keyframes hh-pan{from{background-position:50% 0}to{background-position:50% 100%}}')
    # returning visitors, a click / scroll / key during the intro, or reduce motion: jump straight to the end
    s += ''.join('.hh-skip .%s%s,.hh-skip.%s%s{animation-delay:-60s !important}' % (P, k, P, k) for k in ONCE)
    s += '.hh-skip .hh-intro{display:none}'
    return s

# ------------------------------------------------------------------ shared pieces of markup
RING = '-webkit-mask: radial-gradient(circle, transparent 21%, #000 23.5%, #000 34%, transparent 58%); mask: radial-gradient(circle, transparent 21%, #000 23.5%, #000 34%, transparent 58%)'
def disk(extra=''):
    L = lambda bg: '<div style="position: absolute; inset: 0; border-radius: 50%; background: ' + bg + '; ' + RING + '"></div>'
    return ('<div style="position: absolute; left: -340px; top: -340px; width: 680px; height: 680px' + extra + '"><div style="position: absolute; left: 0; top: 0; width: 680px; height: 680px; transform: rotateX(79deg)">'
            + L('radial-gradient(circle, rgba(255,255,240,.85) 23%, rgba(232,255,165,.7) 26%, rgba(200,255,61,.38) 32%, rgba(200,255,61,.1) 44%, rgba(200,255,61,0) 57%)')
            + L('conic-gradient(from 100deg, rgba(9,9,11,0), rgba(9,9,11,.5) 40%, rgba(9,9,11,.55) 55%, rgba(9,9,11,0) 90%)')
            + '</div></div>')

CARD = ('<div style="position: absolute; left: 0; top: 0; box-sizing: border-box; transform: translate(-50%,-50%) rotate(calc({{c.tl}} - {{c.t0}})) scale({{c.s}}); width: {{c.w}}; min-height: {{c.h}}; padding: {{c.pad}}; '
        'background: {{c.bg}}; color: {{c.fg}}; border: {{c.bd2}}; border-radius: {{c.rad}}; box-shadow: 0 24px 50px rgba(0,0,0,.5), 0 2px 6px rgba(0,0,0,.3); font: 500 12px Inter, \'Hind Siliguri\', sans-serif; line-height: 1.4">'
        '<div style="font-size: 10px; font-weight: 700; letter-spacing: .05em; color: {{c.l1c}}">{{c.l1}}</div><div style="font: {{c.f2}}; line-height: 1.3">{{c.l2}}</div>'
        '<div style="margin-top: 4px; font-size: 10.5px; opacity: .6">{{c.l3}}</div></div>')

def intro(cy, hole_scale, cap_size):
    """The mess, the black hole and the blast. The centre is --hcy, set from the visible screen height."""
    c = 'var(--hcy, ' + str(cy) + 'px)'
    return '''    <div aria-hidden="true" class="hh-intro hh-cam" style="position: absolute; inset: 0; pointer-events: none; transform-origin: 50% ''' + c + '''">
      <div class="hh-sha" style="position: absolute; left: 50%; top: ''' + c + '''; width: 1300px; height: 1300px; margin: -650px 0 0 -650px; border-radius: 50%; background: radial-gradient(circle, rgba(0,0,0,.55) 0%, rgba(0,0,0,.25) 30%, rgba(0,0,0,0) 60%)"></div>
      <div style="position: absolute; left: 50%; top: ''' + c + '''; width: 0; height: 0; transform: scale(var(--hk, 1))">
        <sc-for list="{{ hh.clutter }}" as="c" hint-placeholder-count="12"><div class="hh-orb" style="position: absolute; left: 0; top: 0; width: 0; height: 0; --t0: {{c.t0}}; --dt: {{c.dt}}; animation-delay: {{c.d}}; animation-duration: {{c.du}}"><div class="hh-inr" style="position: absolute; left: 0; top: 0; --r0: {{c.r0}}; animation-delay: {{c.d}}; animation-duration: {{c.du}}"><div class="hh-cfi" style="position: absolute; left: 0; top: 0; --do: {{c.o}}; animation-delay: {{c.fi}}"><div class="hh-bob" style="position: absolute; left: 0; top: 0; --bd: {{c.bd}}">''' + CARD + '''</div></div></div></div></sc-for>
        <span class="hh-cap" style="position: absolute; left: 0; top: 0; white-space: nowrap; font-family: 'Space Grotesk', 'Hind Siliguri', sans-serif; font-size: ''' + cap_size + '''; font-weight: 600; letter-spacing: -.035em; color: #F4F4F0">{{hh.capA}} <span style="color: #C8FF3D">{{hh.capB}}</span></span>
        <div class="hh-bh" style="position: absolute; left: 0; top: 0; width: 0; height: 0"><div style="position: absolute; left: 0; top: 0; transform: rotate(-8deg) scale(''' + hole_scale + ''')">
          <div style="position: absolute; left: -440px; top: -440px; width: 880px; height: 880px; border-radius: 50%; background: radial-gradient(circle, rgba(220,255,150,.18), rgba(200,255,61,.06) 32%, rgba(200,255,61,0) 62%)"></div>
          ''' + disk() + '''
          <div id="hh-back" style="position: absolute; left: 0; top: 0"></div>
          <div style="position: absolute; left: -116px; top: -116px; width: 232px; height: 232px; border-radius: 50%; background: linear-gradient(180deg, rgba(255,255,240,1) 0%, rgba(230,255,160,.85) 20%, rgba(200,255,61,.18) 48%, rgba(200,255,61,.22) 68%, rgba(240,255,200,.62) 100%); -webkit-mask: radial-gradient(circle closest-side, transparent 62%, #000 64.5%, #000 72%, transparent 96%); mask: radial-gradient(circle closest-side, transparent 62%, #000 64.5%, #000 72%, transparent 96%); filter: blur(1.6px)"></div>
          <div style="position: absolute; left: -74px; top: -74px; width: 148px; height: 148px; border-radius: 50%; background: #000; box-shadow: 0 0 0 1.5px rgba(255,255,236,.95), 0 0 18px 3px rgba(220,255,140,.6), 0 0 70px 22px rgba(0,0,0,.9)"></div>
          ''' + disk('; -webkit-mask-image: linear-gradient(to bottom, transparent 50.5%, #000 54%); mask-image: linear-gradient(to bottom, transparent 50.5%, #000 54%)') + '''
          <div id="hh-front" style="position: absolute; left: 0; top: 0"></div>
        </div></div>
      </div>
    </div>
    <div aria-hidden="true" class="hh-shake" style="position: absolute; inset: 0; pointer-events: none">
      <div class="hh-flash hh-intro" style="position: absolute; left: 0; right: 0; top: -160px; bottom: -90px; background: radial-gradient(circle at 50% calc(''' + c + ''' + 160px), rgba(244,255,214,.95), rgba(200,255,61,.28) 26%, rgba(9,9,11,0) 62%)"></div>
      <sc-for list="{{ hh.rings }}" as="r" hint-placeholder-count="3"><div class="hh-ring hh-intro" style="position: absolute; left: 50%; top: ''' + c + '''; width: 60px; height: 60px; margin: -30px; border-radius: 50%; border: 1px solid {{r.c}}; animation-delay: {{r.d}}"></div></sc-for>
      <sc-for list="{{ hh.embers }}" as="e" hint-placeholder-count="16"><i class="hh-emb" style="position: absolute; left: {{e.x}}; top: {{e.y}}; width: {{e.z}}; height: {{e.z}}; border-radius: 50%; background: {{e.c}}; box-shadow: 0 0 10px {{e.c}}; --o: {{e.o}}; --de: {{e.t}}; --du: {{e.du}}"></i></sc-for>
      <div style="position: absolute; left: 50%; top: ''' + c + '''; width: 0; height: 0; transform: scale(var(--hk, 1))">
        <sc-for list="{{ hh.cards }}" as="c" hint-placeholder-count="4"><div class="hh-sh" style="left: 0; top: 0; --dx: {{c.dx}}; --dy: {{c.dy}}; --r: {{c.r}}; animation-delay: {{c.d}}"><div class="hh-dr" style="--fx: {{c.fx}}; --fy: {{c.fy}}; --fd: 7s"><div style="width: {{c.w}}; height: {{c.h}}; border-radius: 14px; overflow: hidden; background: #141419; border: 1px solid #2E2E36; box-shadow: 0 30px 70px rgba(0,0,0,.6)"><div style="height: 20px; display: flex; align-items: center; gap: 5px; padding: 0 9px; background: #1C1C22"><i style="width: 6px; height: 6px; border-radius: 50%; background: #FF5F57"></i><i style="width: 6px; height: 6px; border-radius: 50%; background: #FEBC2E"></i><i style="width: 6px; height: 6px; border-radius: 50%; background: #28C840"></i></div><div class="hh-full {{c.cls}}" style="height: calc(100% - 20px)"></div></div></div></div></sc-for>
        <sc-for list="{{ hh.sparks }}" as="p" hint-placeholder-count="30"><i class="hh-spk hh-intro" style="left: 0; top: 0; width: {{p.w}}; height: {{p.h}}; margin-top: -1px; border-radius: 2px; background: {{p.c}}; --a: {{p.a}}; --d: {{p.d}}; animation-delay: {{p.t}}; animation-duration: {{p.du}}"></i></sc-for>
        <sc-for list="{{ hh.chips }}" as="c" hint-placeholder-count="4"><div class="hh-sh" style="left: 0; top: 0; --dx: {{c.dx}}; --dy: {{c.dy}}; --r: 0deg; animation-delay: {{c.d}}"><div class="hh-dr" style="--fx: {{c.fx}}; --fy: {{c.fy}}; --fd: 7s"><span style="display: inline-flex; align-items: center; gap: 8px; white-space: nowrap; padding: 8px 14px 8px 11px; border-radius: 999px; background: rgba(18,18,23,.9); border: 1px solid #30303A; font: 600 13px Inter, 'Hind Siliguri', sans-serif; color: #EDEDE8; box-shadow: 0 14px 34px rgba(0,0,0,.5)"><i style="width: 7px; height: 7px; border-radius: 50%; background: #C8FF3D; box-shadow: 0 0 8px rgba(200,255,61,.8)"></i>{{c.t}}</span></div></div></sc-for>
      </div>
    </div>
'''

def headline(size, lh):
    return ('''<h1 aria-label="{{hh.h1}}" style="margin: 22px 0 0; font-family: 'Space Grotesk', 'Hind Siliguri', sans-serif; font-size: ''' + size + '''; font-weight: 700; letter-spacing: -.05em; line-height: ''' + lh + '''">
        <span aria-hidden="true" style="display: block"><sc-for list="{{ hh.l1 }}" as="w" hint-placeholder-count="4"><span class="hh-slam" style="animation-delay: {{w.d}}; margin: 0 .11em">{{w.t}}</span></sc-for></span>
        <span aria-hidden="true" style="display: block; color: #8A8A93"><sc-for list="{{ hh.l2 }}" as="w" hint-placeholder-count="5"><span class="hh-slam" style="animation-delay: {{w.d}}; margin: 0 .11em; color: {{w.c}}">{{w.t}}</span></sc-for></span>
      </h1>''')

def line(fs):
    return ('''<div class="hh-up" style="animation-delay: ''' + f(E + 1.95) + '''; min-height: 54px; max-width: 640px">
        <sc-if value="{{ ka }}" hint-placeholder-val="{{ true }}"><p class="hh-line" style="margin: 18px 0 0; font-size: ''' + fs + '''; line-height: 1.55; color: #A6A6AE">{{cur.line}}</p></sc-if>
        <sc-if value="{{ kb }}" hint-placeholder-val="{{ false }}"><p class="hh-line2" style="margin: 18px 0 0; font-size: ''' + fs + '''; line-height: 1.55; color: #A6A6AE">{{cur.line}}</p></sc-if>
      </div>''')

HERO_D = ('''  <div aria-hidden="true" class="hh-bd {{hh.skip}}" style="position: fixed; inset: 0; z-index: -1; background: #09090B; pointer-events: none">
    <sc-for list="{{ hh.stars }}" as="t" hint-placeholder-count="30"><i style="position: absolute; left: {{t.x}}; top: {{t.y}}; width: {{t.z}}; height: {{t.z}}; border-radius: 50%; background: #F4F4F0; opacity: {{t.o}}"></i></sc-for>
  </div>
  <section id="top" class="{{hh.skip}}" style="position: relative; height: 760px; clip-path: inset(-160px 0 -90px 0); --hcy: {{hh.cy}}">
''' + intro(380, '1', '34px') + '''    <div style="position: absolute; left: 0; right: 0; top: 171px; z-index: 4; display: flex; flex-direction: column; align-items: center; text-align: center; padding: 0 40px">
      <span class="hh-up" style="animation-delay: ''' + f(E + 1.05) + '''; font-size: 13px; font-weight: 600; letter-spacing: .18em; color: #C8FF3D">{{t.eyebrow}}</span>
      ''' + headline('84px', '1.02') + '''
      <div class="hh-up" role="group" aria-label="{{t.pickLabel}}" style="animation-delay: ''' + f(E + 1.85) + '''; margin-top: 36px; display: flex; flex-wrap: wrap; justify-content: center; gap: 10px">
        <sc-for list="{{ opts }}" as="o" hint-placeholder-count="4"><button type="button" class="hh-pl" aria-pressed="{{o.on}}" onClick="{{o.pick}}">{{o.label}}</button></sc-for>
      </div>
      ''' + line('17px') + '''
      <a href="#mockup" class="hh-up" style="animation-delay: ''' + f(E + 2.05) + '''; margin-top: 18px; display: inline-flex; align-items: center; gap: 10px; min-height: 58px; padding: 0 28px; border-radius: 999px; background: #C8FF3D; color: #0B0B0E; text-decoration: none; font-size: 16px; font-weight: 600; box-shadow: 0 10px 40px rgba(200,255,61,.18)">{{cur.cta}} →</a>
    </div>
  </section>''')

HERO_P = ('''  <div aria-hidden="true" class="hh-bd {{hh.skip}}" style="position: fixed; inset: 0; z-index: -1; background: #09090B; pointer-events: none">
    <sc-for list="{{ hh.stars }}" as="t" hint-placeholder-count="30"><i style="position: absolute; left: {{t.x}}; top: {{t.y}}; width: {{t.z}}; height: {{t.z}}; border-radius: 50%; background: #F4F4F0; opacity: {{t.o}}"></i></sc-for>
  </div>
  <section id="top" class="{{hh.skip}}" style="position: relative; height: 900px; clip-path: inset(-160px 0 -90px 0); --hcy: {{hh.cy}}">
''' + intro(400, '.42', '22px') + '''    <div style="position: relative; z-index: 4; padding: 40px 18px 0; display: flex; flex-direction: column; gap: 0">
      <span class="hh-up" style="animation-delay: ''' + f(E + 1.05) + '''; font-size: 11px; font-weight: 600; letter-spacing: .16em; color: #C8FF3D">{{t.eyebrow}}</span>
      ''' + headline('42px', '1.04').replace('margin: 0 .11em', 'margin: 0 .2em 0 0').replace('margin: 22px 0 0', 'margin: 16px 0 0') + '''
      <div class="hh-up" role="group" aria-label="{{t.pickLabel}}" style="animation-delay: ''' + f(E + 1.85) + '''; margin-top: 22px; display: grid; grid-template-columns: repeat(2, minmax(0, 1fr)); gap: 8px"><sc-for list="{{ opts }}" as="o" hint-placeholder-count="4"><button type="button" aria-pressed="{{o.on}}" onClick="{{o.pick}}" style="display: flex; align-items: center; gap: 10px; min-height: 54px; padding: 0 12px; border-radius: 14px; border: 1.5px solid {{o.bd}}; background: {{o.bg}}; color: {{o.fg}}; font: 600 14px Inter, 'Hind Siliguri', sans-serif; text-align: left; cursor: pointer; transition: background .3s ease, border-color .3s ease, color .3s ease"><span aria-hidden="true" style="width: 30px; height: 30px; border-radius: 9px; background: {{o.ib}}; display: flex; align-items: center; justify-content: center; flex-shrink: 0"><svg width="16" height="16" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"><path d="{{o.icon}}"></path></svg></span>{{o.label}}</button></sc-for></div>
      ''' + line('16px').replace('max-width: 640px', 'max-width: none') + '''
      <a href="#mockup" class="hh-up" style="animation-delay: ''' + f(E + 2.05) + '''; margin-top: 10px; display: inline-flex; align-items: center; justify-content: center; min-height: 54px; border-radius: 999px; background: #C8FF3D; color: #0B0B0E; text-decoration: none; font-size: 15px; font-weight: 600">{{cur.cta}} →</a>
    </div>
  </section>''')

# ------------------------------------------------------------------ script: data, Bangla text, intro control, gas streams
JS = r'''
  // ---- black hole hero ----
  hhSetup(ph) {
    const T = __T__;
    let s = 11; const rnd = () => { s = (s * 16807) % 2147483647; return (s - 1) / 2147483646; };
    const W = ph ? 390 : 1440, CY = ph ? 400 : 447;  // CY: centre the positions below were drawn around
    // where the action happens: the middle of what the visitor can actually see (under the menu bar)
    let vh = 900; try { vh = window.innerHeight || 900; } catch (e) {}
    const cy = ph ? Math.max(250, Math.min(400, Math.round((vh - 64) * .5))) : Math.max(300, Math.min(380, Math.round((vh - 104) * .5)));
    const base = ph ? 400 : 380, vk = ph ? Math.min(1, cy / 400) : 1;
    const sparks = [];
    for (let i = 0, n = ph ? 34 : 56; i < n; i++) { const lime = rnd() < .62;
      sparks.push({ a: ((i / n) * 360 + (rnd() - .5) * 7).toFixed(1) + 'deg', d: ((ph ? 160 : 300) + rnd() * (ph ? 260 : 520)).toFixed(0) + 'px', w: (28 + rnd() * 58).toFixed(0) + 'px', h: rnd() < .3 ? '3px' : '2px',
        c: lime ? 'linear-gradient(90deg, rgba(200,255,61,0), #C8FF3D)' : 'linear-gradient(90deg, rgba(244,244,240,0), #F4F4F0)', t: (T + rnd() * .05).toFixed(2) + 's', du: (0.8 + rnd() * .55).toFixed(2) + 's' }); }
    const embers = [];
    for (let i = 0, n = ph ? 12 : 24; i < n; i++) { let x = 0, y = 0, k = 0;
      do { x = 12 + rnd() * (W - 24); y = (ph ? 60 : 53) + rnd() * (ph ? 820 : 700); k++; } while (k < 100 && (ph ? (y > 40 && y < 600) : (x > 190 && x < 1250 && y > 148 && y < 658)));
      const lime = rnd() < .5; embers.push({ x: x.toFixed(0) + 'px', y: y.toFixed(0) + 'px', z: rnd() < .3 ? '3px' : '2px', o: (.4 + rnd() * .45).toFixed(2), c: lime ? '#C8FF3D' : '#F4F4F0', t: (T + .9 + rnd() * 1.6).toFixed(2) + 's', du: (6 + rnd() * 6).toFixed(1) + 's' }); }
    const stars = Array.from({ length: ph ? 40 : 70 }, () => ({ x: (rnd() * W).toFixed(0) + 'px', y: (rnd() * (ph ? 900 : 760)).toFixed(0) + 'px', z: rnd() < .2 ? '2px' : '1px', o: (.08 + rnd() * .28).toFixed(2) }));
    const cd = (T + .4).toFixed(2) + 's';
    const cards = ph
      ? [['f3', -88, 300, -7, 150, 100], ['f4', 92, 292, 6, 150, 100], ['f1', -84, 405, 5, 150, 100], ['f2', 90, 412, -5, 150, 100]]
      : [['f3', -540, -232, -9, 250, 168], ['f4', 545, -226, 8, 250, 168], ['f1', -548, 262, 7, 250, 168], ['f2', 552, 268, -7, 250, 168]];
    // the mess: [kind, x, y, depth, tilt]; text comes from hhText() so it follows the language switch
    const D = ph
      ? [['price', 92, 110, 'n', -4], ['sticky1', 300, 118, 'm', -7], ['tee', 306, 262, 'n', 6], ['book', 84, 292, 'm', 2], ['bkash', 112, 630, 'n', 3], ['note', 284, 640, 'n', -3], ['msgr', 300, 520, 'm', -3], ['missed', 92, 500, 'f', 2], ['stock', 196, 770, 'f', -2]]
      : [['price', 250, 178, 'n', -4], ['size', 1160, 150, 'm', 3], ['bkash', 300, 650, 'n', 3], ['sticky1', 565, 150, 'm', -7], ['note', 1105, 652, 'n', -3], ['tee', 905, 178, 'n', 6], ['fb', 170, 428, 'm', -2], ['book', 1275, 420, 'm', 2],
         ['msgr', 890, 735, 'f', -3], ['missed', 555, 768, 'f', 2], ['stock', 1300, 272, 'f', -2], ['nagad', 405, 318, 'f', 2], ['sticky2', 1030, 332, 'f', 6], ['delivery', 735, 262, 'f', -2], ['insta', 712, 652, 'f', 2]];
    const DEP = ph ? { n: [.66, 1], m: [.6, .9], f: [.55, .65] } : { n: [1.06, 1], m: [.92, .9], f: [.8, .62] };
    const CX = W / 2, scaleR = ph ? 1 : 1;
    this.hhD = {
      ph, sparks, embers, stars,
      rings: [{ d: (T).toFixed(2) + 's', c: '#C8FF3D' }, { d: (T + .1).toFixed(2) + 's', c: 'rgba(244,244,240,.7)' }, { d: (T + .24).toFixed(2) + 's', c: 'rgba(200,255,61,.5)' }],
      cy: cy + 'px',
      cards: cards.map(([cls, dx, dy, r, w, h], i) => ({ cls, dx: dx + 'px', dy: (dy + base - cy) + 'px', r: r + 'deg', w: w + 'px', h: h + 'px', d: cd, fx: (i % 2 ? 10 : -8) + 'px', fy: (i % 2 ? -8 : 10) + 'px' })),
      chipPos: ph ? [] : [[-432, -322, -8, 10], [446, -314, 10, -8], [-452, 352, 8, -10], [456, 358, -10, 8]],
      clutter: D.map(([k, x, y, dp, tl], i) => { const dx = (x - CX) * scaleR, dy = (y - CY) * scaleR * vk, r0 = Math.hypot(dx, dy), t0 = Math.atan2(dy, dx) * 180 / Math.PI;
        return { k, t0: t0.toFixed(1) + 'deg', r0: r0.toFixed(0) + 'px', tl: tl + 'deg', s: DEP[dp][0], o: DEP[dp][1], dt: (150 + rnd() * 70).toFixed(0) + 'deg',
          d: (1.38 + (r0 / (ph ? 420 : 720)) * .62 + rnd() * .05).toFixed(2) + 's', du: (1.15 + rnd() * .18).toFixed(2) + 's', fi: (0.05 + i * 0.045).toFixed(2) + 's', bd: (3.6 + rnd() * 2).toFixed(1) + 's' }; })
    };
  }
  hhText(L) {
    const it = (o) => Object.assign({ w: '180px', h: '0px', pad: '11px 14px', bg: '#1A1A20', fg: '#ECECE8', bd2: '1px solid #2C2C34', rad: '14px', l1: '', l1c: '#9A9AA3', l2: '', f2: "500 14px Inter, 'Hind Siliguri', sans-serif", l3: '' }, o);
    const cin = (t, tm, w) => it({ w, bg: '#202C33', fg: '#E9EDEF', bd2: 'none', rad: '14px 14px 14px 4px', l2: t, l3: tm });
    const cout = (t, tm, w) => it({ w, bg: '#005C4B', fg: '#E9EDEF', bd2: 'none', rad: '14px 14px 4px 14px', l2: t, l3: tm + ' ✓✓' });
    const sticky = (t, c) => it({ w: '138px', h: '112px', pad: '15px', bg: c, fg: '#2B2410', bd2: 'none', rad: '3px', l2: t, f2: "italic 600 18px Fraunces, 'Hind Siliguri', serif" });
    return {
      price: cin(L('Price koto?', 'দাম কত?'), L('10:42 pm', 'রাত ১০:৪২'), '148px'),
      size: cout(L('Size M ache, apu?', 'M সাইজ আছে, আপু?'), L('10:43 pm', 'রাত ১০:৪৩'), '184px'),
      bkash: it({ w: '236px', l1: 'bKash', l1c: '#E2136E', l2: 'Received Tk 1,450 from 01X•••••21', f2: "500 13px Inter, sans-serif", l3: 'TrxID 9KD3XQ2L' }),
      sticky1: sticky(L('Restock black tees!!', 'কালো টি-শার্ট রিস্টক!!'), '#F5E07A'),
      note: it({ w: '214px', h: '70px', bg: 'repeating-linear-gradient(#EFE9DC 0 21px, #D9CFBC 21px 22px)', fg: '#2B2118', bd2: 'none', rad: '4px', l2: L('Rahim, 2 tees, COD', 'রহিম, ২টা টি-শার্ট, COD'), f2: "italic 600 15px Fraunces, 'Hind Siliguri', serif", l3: L('Nila, 1 hoodie, paid', 'নীলা, ১টা হুডি, পেইড') }),
      tee: it({ w: '104px', bg: '#F4F4F0', fg: '#0B0B0E', bd2: 'none', rad: '10px', l1: L('TEE', 'টি-শার্ট'), l1c: '#6A6A72', l2: '৳1,450', f2: "700 21px 'Space Grotesk', sans-serif" }),
      fb: it({ w: '232px', bg: '#242526', fg: '#E4E6EB', bd2: '1px solid #3A3B3C', l1: 'Kapor Ghor · 2h', l1c: '#B0B3B8', l2: L('New drop! Inbox to order', 'নতুন ড্রপ! অর্ডার করতে ইনবক্স করুন'), l3: L('128 likes · 46 comments', '১২৮ লাইক · ৪৬ কমেন্ট') }),
      book: it({ w: '180px', l1: L('SAT · 8:00 PM', 'শনি · রাত ৮টা'), l1c: '#C8FF3D', l2: L('Table for 4', '৪ জনের টেবিল'), f2: "600 16px 'Space Grotesk', 'Hind Siliguri', sans-serif", l3: 'Rafi · 01X•••••90' }),
      msgr: it({ w: '176px', bg: '#0A7CFF', fg: '#FFFFFF', bd2: 'none', rad: '16px 16px 16px 4px', l2: L('Menu ta pathan?', 'মেনুটা পাঠান?'), l3: 'Messenger' }),
      missed: it({ w: '196px', l1: L('MISSED CALL', 'মিসড কল'), l1c: '#FF5F57', l2: '01X•••••44 (3)', f2: "600 15px Inter, sans-serif", l3: L('Yesterday', 'গতকাল') }),
      stock: it({ w: '190px', l1: L('LOW STOCK', 'স্টক কম'), l1c: '#FF7A59', l2: L('Rain Hoodie · 3 left', 'রেইন হুডি · ৩টা বাকি'), f2: "600 14px Inter, 'Hind Siliguri', sans-serif", l3: L('Last checked: ?', 'শেষ চেক: ?') }),
      nagad: it({ w: '222px', l1: 'Nagad', l1c: '#F6921E', l2: 'Cash in Tk 800 from 01X•••••07', f2: "500 13px Inter, sans-serif", l3: 'TxnID 7H2MQ81' }),
      sticky2: sticky(L('Who paid?? check SMS', 'কে পে করেছে?? SMS দেখো'), '#F7B2C4'),
      delivery: cin(L('Delivery charge koto?', 'ডেলিভারি চার্জ কত?'), L('10:44 pm', 'রাত ১০:৪৪'), '184px'),
      insta: it({ w: '160px', l1: 'INSTAGRAM', l1c: '#F77737', l2: L('1.7M views', '১৭ লাখ ভিউ'), f2: "700 18px 'Space Grotesk', 'Hind Siliguri', sans-serif", l3: L('Reel · 3 days ago', 'রিল · ৩ দিন আগে') })
    };
  }
  hhVals(L) {
    let ph = false; try { ph = !!(window.matchMedia && matchMedia('(max-width: 767px)').matches); } catch (e) {}
    this.hhPhone = ph;
    if (!this.hhD || this.hhD.ph !== ph) this.hhSetup(ph);
    if (this.hhSeen === undefined) {
      let seen = false;
      try { seen = localStorage.getItem('webbo-intro-seen') === '1'; } catch (e) {}
      try { if (window.matchMedia && matchMedia('(prefers-reduced-motion: reduce)').matches) seen = true; } catch (e) {}
      this.hhSeen = seen;
    }
    const D = this.hhD, X = this.hhText(L), T = __T__;
    let n = 0; const w = (t, c) => ({ t, c: c || 'inherit', d: (T + .62 + (n++) * 0.09).toFixed(2) + 's' });
    const l1 = L('What do you run?', 'আপনার কিসের ব্যবসা?').split(' ').map((t) => w(t));
    const p2 = L("We'll show you its website.", 'আমরা দেখাব তার ওয়েবসাইট।').split(' ');
    const l2 = p2.map((t, i) => w(t, i === p2.length - 1 ? '#C8FF3D' : ''));
    const chipT = [L('New order · ৳1,450', 'নতুন অর্ডার · ৳১,৪৫০'), L('Table booked', 'টেবিল বুকড'), L('1.7M views', '১৭ লাখ ভিউ'), L('QR check-in', 'QR চেক-ইন')];
    return {
      skip: this.hhSeen || this.state.hhSkip ? 'hh-skip' : '',
      stars: D.stars, sparks: D.sparks, embers: D.embers, rings: D.rings, cards: D.cards, l1, l2,
      cy: D.cy,
      chips: D.chipPos.map(([dx, dy, fx, fy], i) => ({ t: chipT[i], dx: dx + 'px', dy: (dy + 380 - parseInt(D.cy, 10)) + 'px', fx: fx + 'px', fy: fy + 'px', d: (T + .07).toFixed(2) + 's' })),
      clutter: D.clutter.map((c) => Object.assign({}, X[c.k], c)),
      h1: L("What do you run? We'll show you its website.", 'আপনার কিসের ব্যবসা? আমরা দেখাব তার ওয়েবসাইট।'),
      capA: L('Your business is', 'আপনার ব্যবসা এখন'), capB: L('everywhere.', 'সব জায়গায়।')
    };
  }
  hhMount() {
    // first visit only: mark the intro as seen; a click, scroll, swipe or key skips to the end
    try { if (!this.hhSeen) localStorage.setItem('webbo-intro-seen', '1'); } catch (e) {}
    const fit = () => { try { const k = Math.min(1, window.innerWidth / (this.hhPhone ? 390 : 1440)); const el = document.getElementById('top'); if (el) el.style.setProperty('--hk', String(this.hhPhone ? Math.min(1.12, window.innerWidth / 390) : k)); } catch (e) {} };
    fit(); window.addEventListener('resize', fit); this.hhFit = fit;
    if (!this.hhSeen && !this.state.hhSkip) {
      const skip = () => { this.hhStop(); if (!this.state.hhSkip) this.setState({ hhSkip: true }); };
      this.hhSkipFn = skip;
      ['wheel', 'touchstart', 'keydown', 'pointerdown'].forEach((ev) => window.addEventListener(ev, skip, { passive: true }));
      this.hhOff = setTimeout(() => this.hhStop(), (__T__ + 3) * 1000);
      this.hhStreams();
    }
  }
  hhStop() {
    if (this.hhSkipFn) ['wheel', 'touchstart', 'keydown', 'pointerdown'].forEach((ev) => window.removeEventListener(ev, this.hhSkipFn));
    this.hhSkipFn = null; clearTimeout(this.hhOff); cancelAnimationFrame(this.hhRaf);
  }
  hhUnmount() { this.hhStop(); if (this.hhFit) window.removeEventListener('resize', this.hhFit); }
  hhStreams() {
    // the disk's gas: thin streams that wave and ripple where each piece falls in
    const NS = 'http://www.w3.org/2000/svg', T = __T__;
    const mk = () => { const v = document.createElementNS(NS, 'svg'); v.setAttribute('viewBox', '-400 -200 800 400'); v.setAttribute('width', '800'); v.setAttribute('height', '400'); v.setAttribute('aria-hidden', 'true');
      v.style.cssText = 'position:absolute;left:-400px;top:-200px;overflow:visible;filter:drop-shadow(0 0 6px rgba(200,255,61,.8))'; return v; };
    const lite = this.hhPhone || (navigator.hardwareConcurrency || 4) <= 4;
    const R = []; for (let i = 0, n = lite ? 9 : 15; i < n; i++) R.push(88 + i * (lite ? 26 : 17) + (i % 2) * 4);
    const sv = [mk(), mk()], paths = [[], []];
    for (let h = 0; h < 2; h++) for (let i = 0; i < R.length; i++) {
      const p = document.createElementNS(NS, 'path'); p.setAttribute('fill', 'none'); p.setAttribute('stroke', i < 4 ? '#F6FFE0' : '#C8FF3D'); p.setAttribute('stroke-linecap', 'round');
      p.setAttribute('stroke-width', Math.max(.7, 1.7 - i * .07).toFixed(2)); p.setAttribute('opacity', Math.max(.18, .85 - i * .048).toFixed(2));
      if (i % 3 === 1) p.setAttribute('stroke-dasharray', (30 + i * 4) + ' ' + (14 + i * 2));
      sv[h].appendChild(p); paths[h].push(p);
    }
    const kicks = this.hhD.clutter.map((c) => { const a = (parseFloat(c.t0) + parseFloat(c.dt) + 8) * Math.PI / 180; return { ta: parseFloat(c.d) + parseFloat(c.du) * .9, ang: Math.atan2(Math.sin(a) / .2, Math.cos(a)) }; });
    const t0 = performance.now(), N = lite ? 40 : 64, gap = lite ? 1000 / 30 : 0; let last = 0;
    const loop = (now) => {
      this.hhRaf = requestAnimationFrame(loop);
      const t = (now - t0) / 1000;
      if (t > T + .15) { cancelAnimationFrame(this.hhRaf); return; }
      if (t < 1.05 || document.hidden || (gap && now - last < gap - 2)) return;
      last = now;
      const back = document.getElementById('hh-back'), front = document.getElementById('hh-front'); if (!back || !front) return;
      if (sv[0].parentNode !== back) back.appendChild(sv[0]); if (sv[1].parentNode !== front) front.appendChild(sv[1]);
      let energy = 0; const act = [];
      for (const k of kicks) { const d = t - k.ta; if (d >= 0 && d < 1.4) { const e = Math.exp(-d / .38); energy += e; act.push([k.ang + d * 2.4, e]); } }
      for (let i = 0; i < R.length; i++) {
        const amp = 1.4 + i * .5, ph = t * (2.4 - i * .08) + i * .8;
        for (let h = 0; h < 2; h++) {
          let d = '';
          for (let j = 0; j <= N; j++) {
            const th = (h === 0 ? Math.PI : 0) + Math.PI * j / N;
            let r = R[i] + 3.5 * Math.sin(4 * th + ph * .7 + i);
            let w = amp * Math.sin(3 * th - ph) + amp * .55 * Math.sin(5 * th + ph * 1.3 + i);
            for (const [a, e] of act) { const dd = Math.atan2(Math.sin(th - a), Math.cos(th - a)); const g = Math.exp(-(dd * dd) / .55) * e; w += 13 * g * Math.sin(dd * 3.5 - t * 8 + i * .25) * (1 - i * .035); r += 7 * g; }
            d += (j ? 'L' : 'M') + (r * Math.cos(th)).toFixed(1) + ' ' + (r * .2 * Math.sin(th) + w).toFixed(1);
          }
          paths[h][i].setAttribute('d', d);
          if (i % 3 === 1) paths[h][i].setAttribute('stroke-dashoffset', (-t * 140).toFixed(1));
        }
      }
      sv[0].style.opacity = sv[1].style.opacity = String(Math.min(1, .72 + energy * .28));
    };
    this.hhRaf = requestAnimationFrame(loop);
  }
'''.replace('__T__', '%.2f' % T)

def build(base, out, hero, phone):
    s = open(OUT + base).read()
    i = s.index('<section id="top"'); i = s.rindex('\n', 0, i) + 1
    j = s.index('  </section>', i) + len('  </section>')
    s = s[:i] + hero + s[j:]
    s = s.replace('</style>\n</helmet>', css() + '\n</style>\n</helmet>', 1)
    # nav fades in when the intro lands (skipped visitors see it at once)
    fab = 'class="wafab"'; assert s.count(fab) == 1; s = s.replace(fab, 'class="wafab hh-fab {{hh.skip}}"')
    # the moving strip under the hero also waits for the intro, so nothing peeks in at the bottom
    strip = s.index('<div aria-hidden="true" style="overflow: hidden; padding: ', s.index('<section id="top"'))
    s = s[:strip] + '<div aria-hidden="true" class="hh-nav {{hh.skip}}" style="overflow: hidden; padding: ' + s[strip + len('<div aria-hidden="true" style="overflow: hidden; padding: '):]
    nav = s.index('<nav aria-label="Main" '); s = s[:nav] + '<nav class="hh-nav {{hh.skip}}" aria-label="Main" ' + s[nav + len('<nav aria-label="Main" '):]
    s = s.replace('class Component extends DCLogic {\n', 'class Component extends DCLogic {\n' + JS, 1)
    s = s.replace('  componentDidMount() {\n', '  componentDidMount() {\n    this.hhMount();\n', 1)
    s = s.replace('  componentWillUnmount() { ', '  componentWillUnmount() { this.hhUnmount(); ', 1)
    if phone:
        a = "  renderVals() {\n    const R = this.baseVals(), st = this.state, bn = st.lang === 'bn';\n"
        assert a in s; s = s.replace(a, "  renderVals() {\n    const R = this.baseVals(), st = this.state, bn = st.lang === 'bn';\n    R.hh = this.hhVals((en, b) => (bn ? b : en));\n", 1)
    else:
        k = s.index('  renderVals() {'); r = s.index('    return R;', k)
        s = s[:r] + "    R.hh = this.hhVals((en, b) => (this.state.lang === 'bn' ? b : en));\n" + s[r:]
    open(OUT + out, 'w').write(s)
    print(out, len(s))

build('MainCalm.dc.html', 'Main.dc.html', HERO_D, False)
build('PhoneCalm.dc.html', 'HomePhone.dc.html', HERO_P, True)
