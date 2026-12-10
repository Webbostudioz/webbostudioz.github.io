# Footer: "The switch" (Shadow DOM island #ftHost). Runs after wording, before build. Patches Main + HomePhone.
import re, json
OUT = '/home/claude/webbo-canvas/project/'
MARK = 'ftMount('
IG_URL = 'https://www.instagram.com/webbo.inc/'
IG_HANDLE = '@webbo.inc'

CSS = r'''
:host{display:block;--lime:#C8FF3D;--hd:'Space Grotesk','Hind Siliguri',system-ui,sans-serif;--tx:Inter,'Hind Siliguri',system-ui,sans-serif;--mono:'JetBrains Mono',ui-monospace,monospace;color:#F4F4F0;font:400 15px/1.55 var(--tx)}
*{box-sizing:border-box}a{color:inherit;text-decoration:none}button{font-family:inherit;color:inherit;border:0;background:none;padding:0;cursor:pointer}
.f{position:relative;max-width:1120px;margin:0 auto;text-align:center}
.glow{position:absolute;left:50%;top:90px;width:min(860px,100vw);height:560px;transform:translateX(-50%);background:radial-gradient(closest-side,rgba(200,255,61,.24),rgba(200,255,61,0));opacity:0;transition:opacity .9s ease;pointer-events:none}
.f.on .glow{opacity:1}
.eyb{position:relative;font:600 11px var(--mono);letter-spacing:.2em;color:#7A7A84}
h3{position:relative;margin:14px 0 30px;font:700 40px/1.02 var(--hd);letter-spacing:-.05em}
h3 em{font-style:normal;color:#3A3A44;transition:color .6s}.f.on h3 em{color:var(--lime)}
.bn h3{letter-spacing:-.01em;line-height:1.3}.bn .eyb,.bn .col h4,.bn .hint{font-family:var(--tx);letter-spacing:.04em}
.sw{position:relative;display:block;width:196px;height:110px;border-radius:999px;background:#17171C;border:1px solid #2E2E36;margin:0 auto 16px;transition:background .5s,border-color .5s,box-shadow .6s;box-shadow:inset 0 2px 10px rgba(0,0,0,.6);-webkit-tap-highlight-color:transparent}
.sw:before{content:"";position:absolute;width:86px;height:86px;border-radius:50%;left:11px;top:11px;background:#0B0B0E;box-shadow:0 6px 18px rgba(0,0,0,.6);transition:transform .55s cubic-bezier(.3,1.5,.5,1),scale .2s,width .2s}
.f:not(.on):not(.used) .sw:before{animation:nudge 2.8s ease-in-out infinite}
@keyframes nudge{0%,62%,100%{transform:none}72%{transform:translateX(14px)}82%{transform:translateX(0)}90%{transform:translateX(7px)}}
.f.on .sw{background:var(--lime);border-color:var(--lime);box-shadow:0 0 70px rgba(200,255,61,.45),inset 0 2px 10px rgba(0,0,0,.15)}
.f.on .sw:before{transform:translateX(86px)}
.sw.wig{animation:wig .5s}@keyframes wig{0%,100%{transform:none}20%{transform:translateX(-9px)}40%{transform:translateX(8px)}60%{transform:translateX(-5px)}80%{transform:translateX(3px)}}
@media (hover:hover){.sw:hover:before{scale:1.06}}
.sw:active:before{scale:.94;width:98px}.sw:focus-visible{outline:2px solid #F4F4F0;outline-offset:6px}
.hint{position:relative;font:400 12px var(--mono);color:#7A7A84;margin-bottom:34px;transition:color .4s;min-height:18px}.f.on .hint{color:var(--lime)}.hint.nope{color:#FF8A7A}
.acts{position:relative;display:flex;gap:12px;justify-content:center;flex-wrap:wrap;margin-bottom:64px}
.b{position:relative;overflow:hidden;isolation:isolate;display:inline-flex;align-items:center;justify-content:center;gap:10px;min-height:56px;padding:0 28px;border-radius:999px;border:1.5px solid #2A2A33;color:#5C5C66;font:600 15px var(--tx);letter-spacing:-.005em;transition:all .45s cubic-bezier(.3,1.4,.5,1);-webkit-tap-highlight-color:transparent}
.b .t{display:grid;overflow:hidden;line-height:1.3;padding:2px 0}.b .t i{grid-area:1/1;font-style:normal;white-space:nowrap;transition:transform .4s cubic-bezier(.7,0,.2,1),opacity .3s}.b .t i+i{transform:translateY(120%);opacity:0}
.b svg{width:19px;height:19px;flex:none;fill:none;stroke:currentColor;stroke-width:1.9;stroke-linecap:round;stroke-linejoin:round;transition:transform .35s cubic-bezier(.3,1.5,.5,1)}
.f.on .b{border-color:var(--lime);background:var(--lime);color:#0B0B0E}.f.on .b.g{background:transparent;color:var(--lime)}
@media (hover:hover){.f.on .b:hover{scale:1.04;box-shadow:0 12px 40px rgba(200,255,61,.3)}.f.on .b.g:hover{background:rgba(200,255,61,.12)}.f.on .b:hover .t i:first-child{transform:translateY(-120%);opacity:0}.f.on .b:hover .t i+i{transform:none;opacity:1}.f.on .b:hover svg{transform:translateX(3px) rotate(-6deg)}}
.f.on .b:active{scale:.95}.b:focus-visible{outline:2px solid #F4F4F0;outline-offset:3px}
.rp{position:absolute;border-radius:50%;background:rgba(255,255,255,.4);transform:scale(0);animation:rp .6s ease-out forwards;pointer-events:none}@keyframes rp{to{transform:scale(1);opacity:0}}
.sep{height:1px;background:linear-gradient(90deg,transparent,#2A2A33 15%,#2A2A33 85%,transparent);margin:0 0 44px}
.cols{position:relative;display:grid;grid-template-columns:1fr 1fr;gap:36px 24px;text-align:left;margin-bottom:44px}
.brand{grid-column:1/-1}
.brand svg.logo{display:block;color:#F4F4F0;margin-bottom:16px}
.brand p{margin:0 0 20px;color:#9A9AA3;max-width:320px;font-size:14.5px}
.soc{display:flex;gap:10px;flex-wrap:wrap}
.ico{position:relative;width:46px;height:46px;border-radius:14px;border:1px solid #2A2A33;display:inline-flex;align-items:center;justify-content:center;color:#F4F4F0;transition:all .35s cubic-bezier(.3,1.5,.5,1);-webkit-tap-highlight-color:transparent}
.ico svg{width:20px;height:20px;fill:none;stroke:currentColor;stroke-width:1.8;stroke-linecap:round;stroke-linejoin:round}
@media (hover:hover){a.ico:hover{background:var(--lime);color:#0B0B0E;border-color:var(--lime);transform:translateY(-4px) rotate(-6deg)}}
a.ico:active{scale:.9}a.ico:focus-visible{outline:2px solid var(--lime);outline-offset:3px}
.ico.off{color:#4A4A55;border-style:dashed;cursor:default}
.hdl{display:block;margin-top:12px;font:500 12.5px var(--tx);color:#8A8A93}
.col h4{margin:0 0 12px;font:600 11px var(--mono);letter-spacing:.16em;color:#7A7A84;text-transform:uppercase}
.col a{display:block;padding:6px 0;font-size:15px;color:#C9C9CF;overflow-wrap:anywhere;transition:color .2s,transform .25s}.col a:active{scale:.96}
@media (hover:hover){.col a:hover{color:var(--lime);transform:translateX(3px)}}
.col a:focus-visible{outline:2px solid var(--lime);outline-offset:2px;border-radius:4px}
.col .s{display:block;padding:6px 0;font-size:15px;color:#7A7A84}
.bar{position:relative;display:flex;flex-wrap:wrap;gap:14px 22px;align-items:center;justify-content:space-between;padding:20px 0 0;border-top:1px solid #1F1F26;color:#7A7A84;font-size:13px;text-align:left}
.bar .r{display:inline-flex;gap:12px;align-items:center}
.lang{display:inline-flex;padding:3px;border:1px solid #2A2A33;border-radius:999px}
.lang button{min-height:32px;padding:0 14px;border-radius:999px;font-size:12.5px;color:#9A9AA3;transition:background .25s,color .25s,scale .15s}.lang button.on{background:#F4F4F0;color:#0B0B0E}.lang button:active{scale:.92}
.up{width:44px;height:44px;border-radius:50%;border:1px solid #2A2A33;display:inline-flex;align-items:center;justify-content:center;transition:all .25s}.up svg{width:20px;height:20px;fill:none;stroke:currentColor;stroke-width:1.8;stroke-linecap:round;stroke-linejoin:round}
@media (hover:hover){.up:hover{background:var(--lime);color:#0B0B0E;border-color:var(--lime);transform:translateY(-3px)}}.up:active{scale:.9}.up:focus-visible{outline:2px solid var(--lime);outline-offset:3px}
@media (min-width:768px){
h3{font-size:72px;margin-bottom:34px}
.sw{width:248px;height:140px}.sw:before{width:112px;height:112px;left:14px;top:14px}.f.on .sw:before{transform:translateX(108px)}.sw:active:before{width:124px}
.cols{grid-template-columns:1.5fr 1fr 1fr 1fr;gap:40px}.brand{grid-column:auto}
}
@media (prefers-reduced-motion:reduce){.f:not(.on):not(.used) .sw:before,.sw.wig{animation:none}.sw:before,.glow,.b{transition:none}}
'''

JS = r'''
  ftSync(bn) {
    this._ftBn = bn;
    if (this._ftq) return;
    this._ftq = requestAnimationFrame(() => {
      this._ftq = 0;
      const host = document.getElementById('ftHost');
      if (!host) return;
      if (host.__ft) { if (host.__ft.bn !== this._ftBn) host.__ft.setLang(this._ftBn); return; }
      try { host.__ft = this.ftMount(host, this._ftBn, () => this.fmOpen(), (b) => this.setState({ lang: b ? 'bn' : 'en' })); } catch (e) { try { console.error(e); } catch (e2) {} }
    });
  }
  ftMount(host, bn0, ask, setL) {
    const sh = host.attachShadow({ mode: 'open' });
    let bn = !!bn0, on = false, used = false, io = null, wasOut = false;
    const S = (en, b) => (bn ? b : en);
    const IG = __IG__, IGH = __IGH__;
    const WA = 'https://wa.me/8801998076384', MAIL = 'mailto:webbostudioz@yahoo.com';
    const CSS = __CSS__;
    const LOGO = __LOGO__;
    const ICO = {
      wa: '<svg viewBox="0 0 24 24"><path d="M3 21l1.65-3.8a9 9 0 1 1 3.4 2.9L3 21"/></svg>',
      ig: '<svg viewBox="0 0 24 24"><rect x="3" y="3" width="18" height="18" rx="5"/><circle cx="12" cy="12" r="4"/><circle cx="17.2" cy="6.8" r="1" fill="currentColor" stroke="none"/></svg>',
      fb: '<svg viewBox="0 0 24 24"><path d="M14 8h2.5V4.5H14a3.5 3.5 0 0 0-3.5 3.5v2H8v3.5h2.5V20H14v-6.5h2.5L17 10h-3z"/></svg>',
      li: '<svg viewBox="0 0 24 24"><rect x="3" y="3" width="18" height="18" rx="3"/><path d="M8 10v7M8 7v.01M12 17v-4a2 2 0 0 1 4 0v4M12 10v7"/></svg>',
      x: '<svg viewBox="0 0 24 24"><path d="M4 4l16 16M20 4L4 20"/></svg>',
      go: '<svg viewBox="0 0 24 24"><path d="M5 12h14M13 6l6 6-6 6"/></svg>',
      up: '<svg viewBox="0 0 24 24"><path d="M12 19V5M6 11l6-6 6 6"/></svg>'
    };
    const btn = (cls, href, ic, a, b, attrs) => '<a class="b ' + cls + '" href="' + href + '"' + (attrs || '') + (on ? '' : ' tabindex="-1" aria-disabled="true"') + '>' + ic + '<span class="t"><i>' + a + '</i><i>' + b + '</i></span></a>';
    const col = (h, items) => '<div class="col"><h4>' + h + '</h4>' + items + '</div>';
    const off = (ic, n) => '<span class="ico off" role="img" aria-label="' + n + ' (' + S('coming soon', 'শীঘ্রই আসছে') + ')" title="' + S('Coming soon', 'শীঘ্রই আসছে') + '">' + ic + '</span>';
    const render = () => {
      const nav = col(S('Studio', 'স্টুডিও'), '<a href="#work">' + S('Work', 'কাজ') + '</a><a href="#services">' + S('Services', 'সার্ভিস') + '</a><a href="#process">' + S('Process', 'প্রক্রিয়া') + '</a><a href="#faq">' + S('FAQ', 'প্রশ্নোত্তর') + '</a>');
      const con = col(S('Contact', 'যোগাযোগ'), '<a href="' + WA + '" target="_blank" rel="noopener">WhatsApp</a><a href="' + MAIL + '">webbostudioz@yahoo.com</a><span class="s">' + S('Dhaka, Bangladesh', 'ঢাকা, বাংলাদেশ') + '</span>');
      const leg = col(S('Legal', 'আইনি'), '<a href="https://webbostudioz.github.io/terms/">' + S('Terms', 'শর্তাবলী') + '</a><a href="https://webbostudioz.github.io/privacy/">' + S('Privacy', 'গোপনীয়তা') + '</a><a href="https://webbostudioz.github.io/copyright/">' + S('Copyright', 'কপিরাইট') + '</a>');
      const soc = (IG ? '<a class="ico" href="' + IG + '" target="_blank" rel="noopener" aria-label="Instagram">' + ICO.ig + '</a>' : '') + off(ICO.fb, 'Facebook') + off(ICO.li, 'LinkedIn') + off(ICO.x, 'X');
      const brand = '<div class="brand">' + LOGO + '<p>' + S('Websites, software, social media and events, from one team in Dhaka.', 'ওয়েবসাইট, সফটওয়্যার, সোশ্যাল মিডিয়া আর ইভেন্ট, ঢাকার একই টিম থেকে।') + '</p><div class="soc">' + soc + '</div>' + (IG && IGH ? '<span class="hdl">' + IGH + '</span>' : '') + '</div>';
      sh.innerHTML = '<style>' + CSS + '</style><div class="f' + (on ? ' on' : '') + (used ? ' used' : '') + (bn ? ' bn' : '') + '" id="f"><div class="glow"></div>'
        + '<div class="eyb">' + S('READY WHEN YOU ARE', 'প্রস্তুত হলেই শুরু') + '</div>'
        + '<h3>' + S('Switch your<br>business <em>on.</em>', 'আপনার ব্যবসা<br><em>চালু করুন।</em>') + '</h3>'
        + '<button class="sw" id="sw" type="button" aria-pressed="' + on + '" aria-label="' + S('Flip the switch', 'সুইচটা চালু করুন') + '"></button>'
        + '<div class="hint" id="hint" aria-live="polite">' + (on ? S('● Switched on. Say hi.', '● চালু হয়েছে। হ্যালো বলুন।') : S('↑ tap the switch', '↑ সুইচটা টিপুন')) + '</div>'
        + '<div class="acts">' + btn('', WA, ICO.wa, S('Chat on WhatsApp', 'হোয়াটসঅ্যাপে কথা বলুন'), S('Say hello', 'হ্যালো বলুন'), ' target="_blank" rel="noopener"')
        + '<a class="b g" id="ask" href="#mockup"' + (on ? '' : ' tabindex="-1" aria-disabled="true"') + '>' + ICO.go + '<span class="t"><i>' + S('Tell us what you need', 'কী দরকার জানান') + '</i><i>' + S('Start your project', 'প্রজেক্ট শুরু করুন') + '</i></span></a>'
        + (IG ? btn('g', IG, ICO.ig, 'Instagram', S('Follow us', 'ফলো করুন'), ' target="_blank" rel="noopener"') : '') + '</div>'
        + '<div class="sep"></div><div class="cols">' + brand + nav + con + leg + '</div>'
        + '<div class="bar"><span>© 2026 Webbo · ' + S('Dhaka', 'ঢাকা') + '</span><span class="r"><span class="lang" role="group" aria-label="Language"><button type="button" data-l="en" class="' + (bn ? '' : 'on') + '">EN</button><button type="button" data-l="bn" class="' + (bn ? 'on' : '') + '">বাং</button></span><a class="up" href="#top" aria-label="' + S('Back to top', 'উপরে যান') + '">' + ICO.up + '</a></span></div></div>';
      sh.getElementById('sw').addEventListener('click', toggle);
      sh.querySelectorAll('.b').forEach((a) => a.addEventListener('click', (e) => { if (!on) { e.preventDefault(); nope(); return; } if (a.id === 'ask') { e.preventDefault(); ask(); } }));
      sh.querySelectorAll('.lang button').forEach((b) => b.addEventListener('click', () => { const nb = b.getAttribute('data-l') === 'bn'; if (nb !== bn) setL(nb); }));
    };
    const nope = () => {
      const s = sh.getElementById('sw'), h = sh.getElementById('hint');
      if (!s) return;
      s.classList.remove('wig'); void s.offsetWidth; s.classList.add('wig');
      h.textContent = S('Flip the switch first', 'আগে সুইচটা চালু করুন'); h.classList.add('nope');
      clearTimeout(this._ftN); this._ftN = setTimeout(() => { h.classList.remove('nope'); if (!on) h.textContent = S('↑ tap the switch', '↑ সুইচটা টিপুন'); }, 1800);
    };
    sh.addEventListener('pointerdown', (e) => {
      const t = e.target && e.target.closest ? e.target.closest('.b') : null;
      if (!t) return;
      const r = t.getBoundingClientRect(), d = Math.max(r.width, r.height) * 2.2, el = document.createElement('span');
      el.className = 'rp'; el.style.cssText = 'left:' + (e.clientX - r.left - d / 2) + 'px;top:' + (e.clientY - r.top - d / 2) + 'px;width:' + d + 'px;height:' + d + 'px';
      t.appendChild(el); setTimeout(() => { try { el.remove(); } catch (z) {} }, 650);
    });
    const toggle = () => {
      on = !on; used = true;
      const f = sh.getElementById('f'), s = sh.getElementById('sw'), h = sh.getElementById('hint');
      f.classList.toggle('on', on); f.classList.add('used'); s.setAttribute('aria-pressed', on); h.classList.remove('nope');
      h.textContent = on ? S('● Switched on. Say hi.', '● চালু হয়েছে। হ্যালো বলুন।') : S('↑ tap the switch', '↑ সুইচটা টিপুন');
      sh.querySelectorAll('.b').forEach((a) => { if (on) { a.removeAttribute('tabindex'); a.removeAttribute('aria-disabled'); } else { a.setAttribute('tabindex', '-1'); a.setAttribute('aria-disabled', 'true'); } });
    };
    render();
    io = new IntersectionObserver((es) => es.forEach((e) => {
      if (e.intersectionRatio === 0) { wasOut = true; return; }
      if (wasOut && e.intersectionRatio >= 0.25) { wasOut = false; if (on || used) { on = false; used = false; render(); } }
    }), { threshold: [0, 0.25] });
    io.observe(host);
    return {
      get bn() { return bn; },
      setLang(b) { bn = !!b; render(); },
      destroy() { if (io) io.disconnect(); sh.innerHTML = ''; }
    };
  }
'''

def patch(name, phone):
    s = open(OUT + name).read(); assert MARK not in s, name
    logo = re.search(r'<svg viewBox="-40 -760 3399.4 820"[^>]*>.*?</svg>', s, re.S).group(0)
    inner = re.search(r'<svg viewBox="-40 -760 3399.4 820"[^>]*>(.*?)</svg>', s, re.S).group(1)
    inner = inner.replace('class=""', '')
    lg = '<svg class="logo" viewBox="-40 -760 3399.4 820" width="112" height="27" role="img" aria-label="Webbo">' + inner.replace('fill="#F4F4F0"', 'fill="currentColor"') + '</svg>'
    if phone:
        i = s.index('<footer style="padding: 30px 18px 96px'); j = s.index('</footer>', i) + len('</footer>')
        host = '<div id="ftHost" style="padding: 56px 18px 104px; box-sizing: border-box"></div>'
    else:
        i = s.index('<footer style="margin-top: 48px'); j = s.index('</footer>', i) + len('</footer>')
        host = '<div id="ftHost" style="margin-top: 0; padding-bottom: 44px"></div>'
    s = s[:i] + host + s[j:]
    if '<section id="mockup"' in s:
        mi = s.index('<section id="mockup"'); mj = s.index('</section>', mi) + len('</section>')
        s = s[:mi].rstrip(' ') + s[mj:].lstrip('\n')
    code = JS.replace('__CSS__', json.dumps(CSS.strip(), ensure_ascii=False)).replace('__LOGO__', json.dumps(lg)).replace('__IG__', json.dumps(IG_URL)).replace('__IGH__', json.dumps(IG_HANDLE))
    assert '{{' not in code and '${' not in code
    s = s.replace('class Component extends DCLogic {\n', 'class Component extends DCLogic {\n' + code, 1)
    assert s.count('this.svSync(bn);') == 1
    s = s.replace('this.svSync(bn);', 'this.svSync(bn); this.ftSync(bn);', 1)
    open(OUT + name, 'w').write(s); print(name, len(s))

patch('Main.dc.html', False)
patch('HomePhone.dc.html', True)
