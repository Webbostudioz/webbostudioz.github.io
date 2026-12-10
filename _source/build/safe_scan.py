# Security section: terminal scan (take A). Runs after form_btn, before build. Patches Main + HomePhone in place.
import re, json
OUT = '/home/claude/webbo-canvas/project/'
MARK = 'sfMount('

JS = r'''
  sfSync(bn) {
    this._sfBn = bn;
    if (this._sfq) return;
    this._sfq = requestAnimationFrame(() => {
      this._sfq = 0;
      const host = document.getElementById('sfHost');
      if (!host) return;
      if (host.__sf) { if (host.__sf.bn !== this._sfBn) host.__sf.setLang(this._sfBn); return; }
      try { host.__sf = this.sfMount(host, this._sfBn); } catch (e) { try { console.error(e); } catch (e2) {} }
    });
  }
  sfMount(host, bn0) {
    const sh = host.attachShadow({ mode: 'open' });
    let bn = !!bn0, run = 0, played = false, io = null, running = false;
    const BND = '০১২৩৪৫৬৭৮৯', S = (en, b) => (bn ? b : en), dg = (s) => (bn ? String(s).replace(/[0-9]/g, (d) => BND[d]) : String(s));
    const CK = __CHECKS__;
    const sleep = (ms) => new Promise((r) => setTimeout(r, ms));
    const reduce = () => { try { return window.matchMedia('(prefers-reduced-motion: reduce)').matches; } catch (e) { return false; } };
    const CSS = [
      ':host{display:block;margin-top:6px}',
      '*{box-sizing:border-box}',
      '.term{width:100%;border:1px solid #2A2A33;border-radius:16px;background:#08080B;box-shadow:0 30px 80px rgba(0,0,0,.5),0 0 0 1px rgba(200,255,61,.04);overflow:hidden}',
      '.tb{display:flex;align-items:center;gap:7px;padding:11px 14px;background:#101015;border-bottom:1px solid #1D1D24}',
      '.tb i{width:11px;height:11px;border-radius:50%;flex:none}.tb i:nth-child(1){background:#FF5F57}.tb i:nth-child(2){background:#FEBC2E}.tb i:nth-child(3){background:#28C840}',
      '.tb span{margin-left:10px;font:400 12px "JetBrains Mono",ui-monospace,monospace;color:#6A6A74;white-space:nowrap;overflow:hidden;text-overflow:ellipsis;min-width:0}',
      '.rb{margin-left:auto;flex:none;white-space:nowrap;position:relative;overflow:hidden;isolation:isolate;min-height:32px;padding:0 14px;border-radius:999px;background:transparent;color:#0B0B0E;font:600 12.5px Inter,"Hind Siliguri",sans-serif;cursor:pointer;-webkit-tap-highlight-color:transparent;transition:box-shadow .35s,color .3s,scale .3s cubic-bezier(.3,1.6,.5,1)}',
      '.rb:before{content:"";position:absolute;inset:0;z-index:-1;border-radius:inherit;background:#C8FF3D;transition:transform .45s cubic-bezier(.7,0,.2,1)}',
      '.rb:hover,.rb:focus-visible{color:#C8FF3D;box-shadow:inset 0 0 0 2px #C8FF3D;outline:none}.rb:hover:before,.rb:focus-visible:before{transform:scale(0)}.rb:active{scale:.94}',
      '.body{padding:18px 18px 22px;font:400 12.5px/1.75 "JetBrains Mono","Hind Siliguri",ui-monospace,monospace;color:#B4B4BC;min-height:392px;position:relative}',
      '.l{white-space:pre-wrap;word-break:break-word;opacity:0;animation:tin .25s forwards}@keyframes tin{to{opacity:1}}',
      '.p{color:#C8FF3D}.d{color:#5A5A64}.g{color:#C8FF3D;font-weight:600}.w{color:#F4F4F0}.y{color:#E8C547}.ds{color:#7A7A84}',
      '.cur{display:inline-block;width:.6em;height:1.1em;background:#C8FF3D;vertical-align:-.2em;animation:cb 1s steps(2) infinite;margin-left:2px}@keyframes cb{50%{opacity:0}}',
      '.sum{margin-top:14px;border:1px solid #33401B;border-radius:12px;padding:14px 16px;background:linear-gradient(160deg,rgba(200,255,61,.1),rgba(200,255,61,.02));display:flex;align-items:center;gap:14px;animation:tin .5s both}',
      '.sum b{font:700 34px "Space Grotesk","Hind Siliguri",sans-serif;color:#C8FF3D;letter-spacing:-.04em}.sum span{font:400 13px/1.45 Inter,"Hind Siliguri",sans-serif;color:#B4B4BC}.sum span strong{display:block;font:600 16px "Space Grotesk","Hind Siliguri",sans-serif;color:#F4F4F0}',
      '@media (min-width:768px){.body{font-size:14.5px;padding:26px 28px 28px;min-height:430px}.rb{min-height:34px;font-size:13px}}',
      '@media (prefers-reduced-motion:reduce){.l,.sum{animation:none;opacity:1}.cur{animation:none}}'
    ].join('');
    let tA = null, btn = null;
    const render = () => {
      run++; running = false; played = false;
      sh.innerHTML = '<style>' + CSS + '</style><div class="term"><div class="tb"><i></i><i></i><i></i><span>webbo — scan yourshop.com</span><button class="rb" type="button">' + S('↻ Re-run', '↻ আবার চালান') + '</button></div><div class="body" id="t" aria-live="polite"></div></div>';
      tA = sh.getElementById('t'); btn = sh.querySelector('.rb');
      btn.addEventListener('click', () => scan());
    };
    const line = (html, cls) => { const d = document.createElement('div'); d.className = 'l' + (cls ? ' ' + cls : ''); d.innerHTML = html; const c = tA.querySelector('.cur'); if (c) c.remove(); tA.appendChild(d); return d; };
    const typeLine = async (txt, html, my, speed) => {
      const d = document.createElement('div'); d.className = 'l'; d.style.opacity = 1; d.style.animation = 'none'; tA.appendChild(d);
      for (let i = 1; i <= txt.length; i++) { if (my !== run) return d; d.textContent = txt.slice(0, i); await sleep(speed); }
      d.innerHTML = html; return d;
    };
    const finalHtml = (c, nar) => '<span class="g">✓</span> <span class="w">' + c.t + '</span>' + (nar ? '' : ' <span class="ds">— ' + c.d + '</span>');
    const summary = () => {
      const s = document.createElement('div'); s.className = 'sum';
      s.innerHTML = '<b>' + dg('6/6') + '</b><span><strong>' + S('All checks passed', 'সব চেক পাস') + '</strong>' + S('Nothing flagged on this demo site.', 'এই ডেমো সাইটে কিছুই ধরা পড়েনি।') + '</span>';
      tA.appendChild(s);
      const c = document.createElement('div'); c.className = 'l'; c.style.marginTop = '12px'; c.innerHTML = '<span class="p">$</span> <span class="cur"></span>'; tA.appendChild(c);
    };
    const scan = async () => {
      const my = ++run; running = true; played = true; tA.innerHTML = '';
      const nar = tA.offsetWidth < 560;
      if (reduce()) { line('<span class="p">$</span> <span class="w">webbo scan yourshop.com --demo</span>'); CK().forEach((c) => line(finalHtml(c, nar))); summary(); running = false; return; }
      await typeLine('$ webbo scan yourshop.com --demo', '<span class="p">$</span> <span class="w">webbo scan yourshop.com --demo</span>', my, 26); if (my !== run) return;
      await sleep(350);
      line('<span class="d">' + S('› connecting…  demo scan, not a real audit', '› সংযোগ হচ্ছে…  ডেমো স্ক্যান, আসল অডিট নয়') + '</span>'); await sleep(500);
      const N = nar ? 8 : 10, list = CK();
      for (let i = 0; i < list.length; i++) {
        if (my !== run) return;
        const c = list[i], d = line('<span class="y">▸</span> <span class="bar"></span> <span class="w">' + c.t + '</span>'), bar = d.querySelector('.bar');
        for (let p = 0; p <= N; p++) { if (my !== run) return; bar.textContent = '[' + '█'.repeat(p) + '░'.repeat(N - p) + ']'; await sleep(50); }
        d.innerHTML = finalHtml(c, nar); await sleep(130);
      }
      if (my !== run) return; await sleep(300); summary(); running = false;
    };
    render();
    io = new IntersectionObserver((es) => es.forEach((e) => {
      if (!e.isIntersecting) { if (e.intersectionRatio === 0 && played) { run++; running = false; played = false; tA.innerHTML = ''; } return; }
      if (e.intersectionRatio >= 0.35 && !played) scan();
    }), { threshold: [0, 0.35] });
    io.observe(host);
    return {
      get bn() { return bn; },
      setLang(b) { bn = !!b; render(); const r = host.getBoundingClientRect(); if (r.top < window.innerHeight * 0.65 && r.bottom > window.innerHeight * 0.35) scan(); },
      destroy() { run++; if (io) io.disconnect(); sh.innerHTML = ''; }
    };
  }
'''

def checks_js(s):
    a = s.index('const ITEMS = [', s.index('sfEyebrow') - 4000); b = s.index('];', a)
    rows = re.findall(r"\['[^']*', L\('([^']*)', '([^']*)'\), L\('([^']*)', '([^']*)'\)\]", s[a:b]); assert len(rows) == 6
    return '() => [' + ', '.join("{ t: S(%s, %s), d: S(%s, %s) }" % tuple(json.dumps(x, ensure_ascii=False) for x in r) for r in rows) + ']'

def patch(name, phone):
    s = open(OUT + name).read(); assert MARK not in s
    ck = checks_js(s)
    # template: replace everything after the intro paragraph up to the end of the section
    i = s.index('<section id="safe"'); j = s.index('</section>', i)
    sec = s[i:j]
    start = sec.index('<div style="position: relative; border-radius: 22px; overflow: hidden; background: linear-gradient(180deg, #15151A') if phone else sec.index('<div style="display: grid; grid-template-columns: minmax(0, 1.2fr) minmax(0, 1fr)')
    s = s[:i] + sec[:start] + ('<div id="sfHost"></div>' if phone else '<div id="sfHost" style="margin-top: 56px"></div>') + '\n  ' + s[j:]
    s = s.replace('class Component extends DCLogic {\n', 'class Component extends DCLogic {\n' + JS.replace('__CHECKS__', ck), 1)
    assert s.count('this.bzSync(bn);') == 1
    s = s.replace('this.bzSync(bn);', 'this.bzSync(bn); this.sfSync(bn);', 1)
    # monospace font for the terminal
    old = 'family=Hind+Siliguri:wght@400;500;600;700&display=swap'
    assert old in s
    s = s.replace(old, 'family=Hind+Siliguri:wght@400;500;600;700&family=JetBrains+Mono:wght@400;600&display=swap', 1)
    open(OUT + name, 'w').write(s); print(name, len(s))

patch('Main.dc.html', False)
patch('HomePhone.dc.html', True)
