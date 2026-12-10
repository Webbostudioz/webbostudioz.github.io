# Footer: "The switch" (Shadow DOM island #ftHost). Runs after wording, before build. Patches Main + HomePhone.
import re, json
OUT = '/home/claude/webbo-canvas/project/'
MARK = 'ftMount('
IG_URL = ''   # set to the Instagram profile URL (https://instagram.com/<handle>) to show the Instagram button; empty = hidden
IG_HANDLE = ''

CSS = r'''
:host{display:block;--lime:#C8FF3D;--hd:'Space Grotesk','Hind Siliguri',system-ui,sans-serif;--tx:Inter,'Hind Siliguri',system-ui,sans-serif;--mono:'JetBrains Mono',ui-monospace,monospace;color:#F4F4F0;font:400 15px/1.5 var(--tx)}
*{box-sizing:border-box}a{color:inherit;text-decoration:none}button{font-family:inherit;color:inherit;border:0;background:none;padding:0;cursor:pointer}
.f{position:relative;text-align:center;--p:0}
.glow{position:absolute;left:50%;top:120px;width:min(900px,100vw);height:600px;transform:translateX(-50%);background:radial-gradient(closest-side,rgba(200,255,61,.26),rgba(200,255,61,0));opacity:0;transition:opacity .9s ease;pointer-events:none}
.f.on .glow{opacity:1}
.eyb{position:relative;font:600 11px var(--mono);letter-spacing:.18em;color:#6E6E78}
h3{position:relative;margin:12px 0 26px;font:700 38px/1.04 var(--hd);letter-spacing:-.05em}
h3 em{font-style:normal;color:#3A3A44;transition:color .6s}.f.on h3 em{color:var(--lime)}
.bn h3{letter-spacing:-.02em;line-height:1.25}
.sw{position:relative;display:block;width:200px;height:112px;border-radius:999px;background:#1B1B21;border:1px solid #2E2E36;margin:0 auto 14px;transition:background .5s,border-color .5s,box-shadow .6s;box-shadow:inset 0 2px 10px rgba(0,0,0,.6);-webkit-tap-highlight-color:transparent}
.sw:before{content:"";position:absolute;width:88px;height:88px;border-radius:50%;left:11px;top:11px;background:#0B0B0E;box-shadow:0 6px 18px rgba(0,0,0,.6);transition:transform .55s cubic-bezier(.3,1.5,.5,1),scale .2s,width .2s}
.f:not(.on):not(.used) .sw:before{animation:nudge 2.6s ease-in-out infinite}
@keyframes nudge{0%,60%,100%{transform:none}70%{transform:translateX(14px)}80%{transform:translateX(0)}88%{transform:translateX(7px)}}
.f.on .sw{background:var(--lime);border-color:var(--lime);box-shadow:0 0 80px rgba(200,255,61,.5),inset 0 2px 10px rgba(0,0,0,.15)}
.f.on .sw:before{transform:translateX(88px)}
@media (hover:hover){.sw:hover:before{scale:1.06}}
.sw:active:before{scale:.94;width:100px}.sw:focus-visible{outline:2px solid var(--lime);outline-offset:5px}
.hint{position:relative;font:400 12px var(--mono);color:#6E6E78;margin-bottom:32px;transition:color .4s;min-height:18px}.f.on .hint{color:var(--lime)}
.acts{position:relative;display:flex;gap:12px;justify-content:center;flex-wrap:wrap;margin-bottom:60px}
.b{position:relative;overflow:hidden;isolation:isolate;display:inline-flex;align-items:center;justify-content:center;gap:10px;min-height:54px;padding:0 26px;border-radius:999px;border:1.5px solid #2A2A33;color:#5C5C66;font:600 15px var(--tx);pointer-events:none;transition:all .5s cubic-bezier(.3,1.4,.5,1)}
.b .t{display:grid;overflow:hidden}.b .t i{grid-area:1/1;font-style:normal;white-space:nowrap;transition:transform .4s cubic-bezier(.7,0,.2,1),opacity .3s}.b .t i+i{transform:translateY(110%);opacity:0}
.b svg{width:20px;height:20px;flex:none;fill:none;stroke:currentColor;stroke-width:1.8;stroke-linecap:round;stroke-linejoin:round}
.f.on .b{pointer-events:auto;border-color:var(--lime);background:var(--lime);color:#0B0B0E}.f.on .b.g{background:transparent;color:var(--lime)}
@media (hover:hover){.f.on .b:hover{scale:1.05;box-shadow:0 10px 40px rgba(200,255,61,.35)}.f.on .b:hover .t i:first-child{transform:translateY(-110%);opacity:0}.f.on .b:hover .t i+i{transform:none;opacity:1}}
.f.on .b:active{scale:.94}.b:focus-visible{outline:2px solid #F4F4F0;outline-offset:3px}
.cols{position:relative;display:grid;grid-template-columns:1fr 1fr;gap:28px 20px;text-align:left;margin-bottom:34px}
.col h4{margin:0 0 12px;font:600 11px var(--mono);letter-spacing:.16em;color:#6E6E78;text-transform:uppercase}
.col a,.col .s{display:block;padding:6px 0;font-size:15px;color:#C9C9CF;overflow-wrap:anywhere}
.col a{transition:color .2s,transform .25s}.col a:active{scale:.96}
@media (hover:hover){.col a:hover{color:var(--lime);transform:translateX(3px)}}
.col a:focus-visible{outline:2px solid var(--lime);outline-offset:2px;border-radius:4px}
.col .m{color:#7A7A84}.col .soon{display:flex;align-items:center;gap:8px;color:#5C5C66}.col .soon em{font:600 9.5px var(--mono);letter-spacing:.1em;padding:2px 6px;border-radius:6px;border:1px solid #2A2A33;font-style:normal;color:#6E6E78}
.bar{position:relative;display:flex;flex-wrap:wrap;gap:14px 22px;align-items:center;justify-content:space-between;padding:18px 0 4px;border-top:1px solid #1D1D24;color:#7A7A84;font-size:13px;text-align:left}
.bar .lg{display:inline-flex;align-items:center;gap:14px}.bar svg.logo{display:block;color:#F4F4F0}
.bar .r{display:inline-flex;gap:12px;align-items:center}
.lang{display:inline-flex;padding:3px;border:1px solid #2A2A33;border-radius:999px}
.lang button{min-height:30px;padding:0 12px;border-radius:999px;font-size:12.5px;color:#9A9AA3;transition:background .25s,color .25s,scale .15s}.lang button.on{background:#F4F4F0;color:#0B0B0E}.lang button:active{scale:.92}
.up{width:44px;height:44px;border-radius:50%;border:1px solid #2A2A33;display:inline-flex;align-items:center;justify-content:center;transition:all .25s}.up svg{width:20px;height:20px;fill:none;stroke:currentColor;stroke-width:1.8;stroke-linecap:round;stroke-linejoin:round}
@media (hover:hover){.up:hover{background:var(--lime);color:#0B0B0E;border-color:var(--lime);transform:translateY(-3px)}}.up:active{scale:.9}.up:focus-visible{outline:2px solid var(--lime);outline-offset:3px}
@media (min-width:768px){
h3{font-size:78px;margin-bottom:30px}
.sw{width:260px;height:146px}.sw:before{width:116px;height:116px;left:14px;top:14px}.f.on .sw:before{transform:translateX(114px)}.sw:active:before{width:128px}
.cols{grid-template-columns:repeat(4,1fr)}.acts{margin-bottom:76px}.bar .r{margin-right:74px}
}
@media (prefers-reduced-motion:reduce){.f:not(.on):not(.used) .sw:before{animation:none}.sw:before,.glow,.b{transition:none}}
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
      go: '<svg viewBox="0 0 24 24"><path d="M5 12h14M13 6l6 6-6 6"/></svg>',
      up: '<svg viewBox="0 0 24 24"><path d="M12 19V5M6 11l6-6 6 6"/></svg>'
    };
    const btn = (cls, href, ic, a, b, attrs) => '<a class="b ' + cls + '" href="' + href + '"' + (attrs || '') + (on ? '' : ' tabindex="-1" aria-disabled="true"') + '>' + ic + '<span class="t"><i>' + a + '</i><i>' + b + '</i></span></a>';
    const col = (h, items) => '<div class="col"><h4>' + h + '</h4>' + items + '</div>';
    const soon = (n) => '<span class="s soon">' + n + ' <em>' + S('SOON', 'শীঘ্রই') + '</em></span>';
    const render = () => {
      const nav = col(S('Studio', 'স্টুডিও'), '<a href="#work">' + S('Work', 'কাজ') + '</a><a href="#services">' + S('Services', 'সার্ভিস') + '</a><a href="#process">' + S('Process', 'প্রক্রিয়া') + '</a><a href="#faq">' + S('FAQ', 'প্রশ্নোত্তর') + '</a>');
      const con = col(S('Contact', 'যোগাযোগ'), '<a href="' + WA + '" target="_blank" rel="noopener">WhatsApp</a><a href="' + MAIL + '">webbostudioz@yahoo.com</a><span class="s m">' + S('Dhaka, Bangladesh', 'ঢাকা, বাংলাদেশ') + '</span>');
      const fol = col(S('Follow', 'ফলো করুন'), (IG ? '<a href="' + IG + '" target="_blank" rel="noopener">Instagram' + (IGH ? ' <span style="color:#8A8A93">' + IGH + '</span>' : '') + '</a>' : '') + soon('Facebook') + soon('LinkedIn') + soon('X'));
      const leg = col(S('Legal', 'আইনি'), '<a href="https://webbostudioz.github.io/terms/">' + S('Terms', 'শর্তাবলী') + '</a><a href="https://webbostudioz.github.io/privacy/">' + S('Privacy', 'গোপনীয়তা') + '</a><a href="https://webbostudioz.github.io/copyright/">' + S('Copyright', 'কপিরাইট') + '</a>');
      sh.innerHTML = '<style>' + CSS + '</style><div class="f' + (on ? ' on' : '') + (used ? ' used' : '') + (bn ? ' bn' : '') + '" id="f"><div class="glow"></div>'
        + '<div class="eyb">' + S('READY WHEN YOU ARE', 'প্রস্তুত হলেই শুরু') + '</div>'
        + '<h3>' + S('Switch your<br>business <em>on.</em>', 'আপনার ব্যবসা<br><em>চালু করুন।</em>') + '</h3>'
        + '<button class="sw" id="sw" type="button" aria-pressed="' + on + '" aria-label="' + S('Flip the switch', 'সুইচটা চালু করুন') + '"></button>'
        + '<div class="hint" id="hint" aria-live="polite">' + (on ? S('● Switched on. Say hi.', '● চালু হয়েছে। হ্যালো বলুন।') : S('↑ tap the switch', '↑ সুইচটা টিপুন')) + '</div>'
        + '<div class="acts">' + btn('', WA, ICO.wa, S('Chat on WhatsApp', 'হোয়াটসঅ্যাপে কথা বলুন'), S('Say hello', 'হ্যালো বলুন'), ' target="_blank" rel="noopener"')
        + '<a class="b g" id="ask" href="#mockup"' + (on ? '' : ' tabindex="-1" aria-disabled="true"') + '>' + ICO.go + '<span class="t"><i>' + S('Tell us what you need', 'কী দরকার জানান') + '</i><i>' + S('Start your project', 'প্রজেক্ট শুরু করুন') + '</i></span></a>'
        + (IG ? btn('g', IG, ICO.ig, 'Instagram', S('Follow us', 'ফলো করুন'), ' target="_blank" rel="noopener"') : '') + '</div>'
        + '<div class="cols">' + nav + con + fol + leg + '</div>'
        + '<div class="bar"><span class="lg">' + LOGO + '<span>© 2026 Webbo · ' + S('Dhaka', 'ঢাকা') + '</span></span><span class="r"><span class="lang" role="group" aria-label="Language"><button type="button" data-l="en" class="' + (bn ? '' : 'on') + '">EN</button><button type="button" data-l="bn" class="' + (bn ? 'on' : '') + '">বাং</button></span><a class="up" href="#top" aria-label="' + S('Back to top', 'উপরে যান') + '">' + ICO.up + '</a></span></div></div>';
      sh.getElementById('sw').addEventListener('click', toggle);
      sh.getElementById('ask').addEventListener('click', (e) => { e.preventDefault(); if (on) ask(); });
      sh.querySelectorAll('.lang button').forEach((b) => b.addEventListener('click', () => { const nb = b.getAttribute('data-l') === 'bn'; if (nb !== bn) setL(nb); }));
    };
    const toggle = () => {
      on = !on; used = true;
      const f = sh.getElementById('f'), s = sh.getElementById('sw'), h = sh.getElementById('hint');
      f.classList.toggle('on', on); f.classList.add('used'); s.setAttribute('aria-pressed', on);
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
    lg = '<svg class="logo" viewBox="-40 -760 3399.4 820" width="75" height="18" role="img" aria-label="Webbo">' + inner.replace('fill="#F4F4F0"', 'fill="currentColor"') + '</svg>'
    if phone:
        i = s.index('<footer style="padding: 30px 18px 96px'); j = s.index('</footer>', i) + len('</footer>')
        host = '<div id="ftHost" style="padding: 40px 18px 96px; box-sizing: border-box"></div>'
    else:
        i = s.index('<footer style="margin-top: 48px'); j = s.index('</footer>', i) + len('</footer>')
        host = '<div id="ftHost" style="margin-top: 48px"></div>'
    s = s[:i] + host + s[j:]
    code = JS.replace('__CSS__', json.dumps(CSS.strip(), ensure_ascii=False)).replace('__LOGO__', json.dumps(lg)).replace('__IG__', json.dumps(IG_URL)).replace('__IGH__', json.dumps(IG_HANDLE))
    assert '{{' not in code and '${' not in code
    s = s.replace('class Component extends DCLogic {\n', 'class Component extends DCLogic {\n' + code, 1)
    assert s.count('this.svSync(bn);') == 1
    s = s.replace('this.svSync(bn);', 'this.svSync(bn); this.ftSync(bn);', 1)
    open(OUT + name, 'w').write(s); print(name, len(s))

patch('Main.dc.html', False)
patch('HomePhone.dc.html', True)
