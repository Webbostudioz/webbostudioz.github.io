# ---------------------------------------------------------------- 6. Black hole: the business mess gets pulled in, then explodes into the site
T2 = 3.42; E2 = T2 - .36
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
  'cap': ('0%{opacity:0;transform:translate(-50%,-50%) translateY(10px)}22%{opacity:1;transform:translate(-50%,-50%)}62%{opacity:1;transform:translate(-50%,-50%) scale(1) rotate(0deg);animation-timing-function:cubic-bezier(.6,0,.9,.4)}100%{opacity:0;transform:translate(-50%,-50%) scale(.05,.02) rotate(70deg)}',
          'animation-duration:1.75s;animation-delay:.2s;animation-fill-mode:both'),
  'bh':  ('0%{transform:scale(0);opacity:0}8%{transform:scale(.3);opacity:1}40%{transform:scale(.84)}80%{transform:scale(1.04)}90%{transform:scale(1.12);animation-timing-function:cubic-bezier(.7,0,.9,.5)}97%{transform:scale(.2)}100%{transform:scale(0)}',
          'animation-duration:%.2fs;animation-delay:.95s;animation-fill-mode:both;animation-timing-function:cubic-bezier(.3,0,.4,1)' % (T2 - .95)),
  'cam': ('0%,30%{transform:scale(1)}94%{transform:scale(1.05)}100%{transform:scale(1)}', 'animation-duration:%.2fs;animation-fill-mode:both;animation-timing-function:ease-in-out;transform-origin:50%% 52%%' % T2),
  'sha': ('0%{opacity:0}35%{opacity:1}90%{opacity:1}100%{opacity:0}', 'animation-duration:%.2fs;animation-delay:.9s;animation-fill-mode:both' % (T2 - .9 + .3)),
  'stf': ('0%,90%{opacity:1}100%{opacity:0}', 'animation-duration:%.2fs;animation-fill-mode:both' % (T2 + .4)),
})
hole_css = (dup(hole_kf) + burst_css[burst_css.index('.dr{'):] +
  '@keyframes dsk{to{transform:rotate(360deg)}}.dsk{animation:dsk 2.2s linear infinite}.dsk2{animation:dsk 3.4s linear infinite reverse}'
  '.bob{animation:bob var(--bd) ease-in-out infinite alternate}@keyframes bob{from{transform:translateY(-5px)}to{transform:translateY(5px)}}')

RING = '-webkit-mask: radial-gradient(circle, transparent 25%, #000 27.5%, #000 33%, transparent 49%); mask: radial-gradient(circle, transparent 25%, #000 27.5%, #000 33%, transparent 49%)'
def disk(extra=''):
    return ('<div style="position: absolute; left: -270px; top: -270px; width: 540px; height: 540px; transform: rotateX(78deg) rotateZ(-12deg)' + extra + '">'
      '<div style="position: absolute; inset: 0; border-radius: 50%; background: radial-gradient(circle, rgba(255,255,240,1) 26%, rgba(226,255,140,.95) 29%, rgba(200,255,61,.55) 35%, rgba(200,255,61,.12) 44%, rgba(200,255,61,0) 50%); ' + RING + '"></div>'
      '<div class="dsk" style="position: absolute; inset: 0; border-radius: 50%; background: repeating-conic-gradient(rgba(255,255,255,.22) 0deg 1.5deg, rgba(255,255,255,0) 1.5deg 7deg, rgba(0,0,0,.18) 7deg 9deg, rgba(0,0,0,0) 9deg 13deg); ' + RING + '"></div>'
      '<div style="position: absolute; inset: 0; border-radius: 50%; background: conic-gradient(from 100deg, rgba(9,9,11,0), rgba(9,9,11,.62) 40%, rgba(9,9,11,.7) 55%, rgba(9,9,11,0) 90%); ' + RING + '"></div>'
      '</div>')

CARD = ('<div style="position: absolute; left: 0; top: 0; box-sizing: border-box; transform: translate(-50%,-50%) rotate(calc({{c.tl}} - {{c.t0}})) scale({{c.s}}); width: {{c.w}}; min-height: {{c.h}}; padding: {{c.pad}}; '
        'background: {{c.bg}}; color: {{c.fg}}; border: {{c.bd2}}; border-radius: {{c.rad}}; box-shadow: 0 24px 50px rgba(0,0,0,.5), 0 2px 6px rgba(0,0,0,.3); font: 500 12px Inter, sans-serif; line-height: 1.4">'
        '<div style="font-size: 10px; font-weight: 700; letter-spacing: .05em; color: {{c.l1c}}">{{c.l1}}</div><div style="font: {{c.f2}}; line-height: 1.3">{{c.l2}}</div>'
        '<div style="margin-top: 4px; font-size: 10.5px; opacity: .6">{{c.l3}}</div></div>')

hole_block = ('''  <div aria-hidden="true" class="cam" style="position: absolute; inset: 0; pointer-events: none; z-index: 1">
    <div class="stf" style="position: absolute; inset: 0"><sc-for list="{{ stars }}" as="t" hint-placeholder-count="40"><i style="position: absolute; left: {{t.x}}; top: {{t.y}}; width: {{t.z}}; height: {{t.z}}; border-radius: 50%; background: #F4F4F0; opacity: {{t.o}}"></i></sc-for></div>
    <div class="sha" style="position: absolute; left: 50%; top: 447px; width: 1300px; height: 1300px; margin: -650px 0 0 -650px; border-radius: 50%; background: radial-gradient(circle, rgba(0,0,0,.55) 0%, rgba(0,0,0,.25) 30%, rgba(0,0,0,0) 60%)"></div>
    <sc-for list="{{ clutter }}" as="c" hint-placeholder-count="15"><div class="orb" style="position: absolute; left: 50%; top: 447px; width: 0; height: 0; --t0: {{c.t0}}; --dt: {{c.dt}}; animation-delay: {{c.d}}; animation-duration: {{c.du}}"><div class="inr" style="position: absolute; left: 0; top: 0; --r0: {{c.r0}}; animation-delay: {{c.d}}; animation-duration: {{c.du}}"><div class="cfi" style="position: absolute; left: 0; top: 0; --do: {{c.o}}; animation-delay: {{c.fi}}"><div class="bob" style="position: absolute; left: 0; top: 0; --bd: {{c.bd}}">''' + CARD + '''</div></div></div></div></sc-for>
    <span class="cap" style="position: absolute; left: 50%; top: 447px; white-space: nowrap; font-family: 'Space Grotesk', sans-serif; font-size: 34px; font-weight: 600; letter-spacing: -.035em; color: #F4F4F0">Your business is <span style="color: #C8FF3D">everywhere.</span></span>
    <div class="bh" style="position: absolute; left: 50%; top: 447px; width: 0; height: 0">
      <div style="position: absolute; left: -360px; top: -360px; width: 720px; height: 720px; border-radius: 50%; background: radial-gradient(circle, rgba(220,255,150,.16), rgba(200,255,61,.06) 32%, rgba(200,255,61,0) 62%)"></div>
      ''' + disk() + '''
      <div class="dsk2" style="position: absolute; left: -92px; top: -92px; width: 184px; height: 184px; border-radius: 50%; background: linear-gradient(180deg, rgba(255,255,240,.95), rgba(220,255,140,.5) 30%, rgba(200,255,61,.08) 52%, rgba(200,255,61,.35) 80%, rgba(240,255,200,.7)); -webkit-mask: radial-gradient(circle, transparent 63%, #000 67%, #000 72%, transparent 86%); mask: radial-gradient(circle, transparent 63%, #000 67%, #000 72%, transparent 86%); filter: blur(1.2px)"></div>
      <div style="position: absolute; left: -60px; top: -60px; width: 120px; height: 120px; border-radius: 50%; background: #000; box-shadow: 0 0 0 1.5px rgba(255,255,236,.95), 0 0 14px 2px rgba(220,255,140,.6), 0 0 60px 18px rgba(0,0,0,.9)"></div>
      ''' + disk('; clip-path: inset(50% 0 0 0)') + '''
    </div>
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
        dt: (150 + rnd() * 70).toFixed(0) + 'deg', d: (1.2 + (r0 / 720) * .7 + rnd() * .06).toFixed(2) + 's', du: (1.25 + rnd() * .2).toFixed(2) + 's',
        fi: (0.05 + i * 0.045).toFixed(2) + 's', bd: (3.6 + rnd() * 2).toFixed(1) + 's' });
    });
    this.stars = Array.from({ length: 70 }, () => ({ x: (rnd() * 1440).toFixed(0) + 'px', y: (rnd() * 860).toFixed(0) + 'px', z: rnd() < .2 ? '2px' : '1px', o: (.08 + rnd() * .28).toFixed(2) }));
"""
hj = burst_js
for a, b in [("const T = 0.36;", "const T = %.2f;" % T2),
             ("d: (1.0 + (n++) * 0.09)", "d: (%.2f + (n++) * 0.09)" % (E2 + .98)),
             ("rings: [{ d: '.36s', c: '#C8FF3D' }, { d: '.46s', c: 'rgba(244,244,240,.7)' }, { d: '.6s', c: 'rgba(200,255,61,.5)' }],",
              "rings: [{ d: '%.2fs', c: '#C8FF3D' }, { d: '%.2fs', c: 'rgba(244,244,240,.7)' }, { d: '%.2fs', c: 'rgba(200,255,61,.5)' }]," % (E2 + .36, E2 + .46, E2 + .6)),
             ("    this.embers = EM;\n", "    this.embers = EM;\n" + CLUTTER_JS),
             ("      ph: st.ph, sparks: this.sparks,", "      ph: st.ph, sparks: this.sparks, clutter: this.clutter, stars: this.stars,")]:
    assert a in hj, a[:40]; hj = hj.replace(a, b)
open(OUT + 'HeroHole.dc.html', 'w').write(page('Webbo hero · Black hole', hole_css, hb, hj))
print('HeroHole.dc.html')
