const sh = host.attachShadow({ mode: 'open' });
let bn = !!bn0, vis = false, A1 = null, ioV = null, clockT = 0, root = null;
const BND = '০১২৩৪৫৬৭৮৯';
const dg = (s) => (bn ? String(s).replace(/[0-9]/g, (d) => BND[d]) : String(s));
const fmt = (v) => '৳' + dg(Math.round(v).toLocaleString('en-US'));
const S = (en, b) => (bn ? b : en);
const CSS = [
':host{display:block}',
'*{box-sizing:border-box}',
'.bz{--bg:#0B0B0E;--lime:#C8FF3D;--ink:#F4F4F0;--mut:#9A9AA3;--dim:#6A6A74;--line:#26262D;--amber:#FFB020;--green:#4ADE80;--hd:"Space Grotesk","Hind Siliguri",system-ui,sans-serif;--tx:Inter,"Hind Siliguri",system-ui,sans-serif;position:relative;color:var(--ink);font:400 16px/1.55 var(--tx)}',
'.hd{display:flex;align-items:flex-end;justify-content:space-between;gap:24px;flex-wrap:wrap}',
'.eb{display:inline-flex;align-items:center;gap:12px;font:600 13px var(--tx);letter-spacing:.16em;text-transform:uppercase;color:#8A8A93;opacity:0;transition:opacity .8s ease .15s}',
'.eb:before{content:"";width:28px;height:2px;border-radius:2px;background:var(--lime);transform:scaleX(0);transform-origin:left;transition:transform .9s cubic-bezier(.16,1,.3,1)}',
'.bz.hin .eb{opacity:1}.bz.hin .eb:before{transform:none}',
'.hd h2{margin:16px 0 0;max-width:760px;font:700 56px/1.04 var(--hd);letter-spacing:-.04em}',
'.sub{margin:0;max-width:420px;color:#9A9AA3;font-size:16px;line-height:1.6;opacity:0;transform:translateY(12px);transition:opacity .9s ease .55s,transform 1s cubic-bezier(.16,1,.3,1) .55s}',
'.bz.hin .sub{opacity:1;transform:none}',
'.stage{position:relative;margin-top:64px}',
'.ttl .w{display:inline-block;overflow:hidden;vertical-align:top;padding:.04em .03em .16em;margin:-.04em -.03em -.16em}',
'.ttl .w>span{display:inline-block;transform:translateY(115%) rotate(6deg);transform-origin:0 100%;filter:blur(8px);opacity:0;transition:transform 1s cubic-bezier(.16,1,.3,1),filter .9s ease,opacity .7s ease;transition-delay:calc(var(--k)*75ms)}',
'.ttl.in .w>span{transform:none;filter:none;opacity:1}',
'.ttl .lm>span{color:transparent;background:linear-gradient(100deg,#C8FF3D 38%,#F6FFD6 50%,#C8FF3D 62%) 100% 0/260% 100% no-repeat;-webkit-background-clip:text;background-clip:text}',
'.ttl.in .lm>span{animation:shim 6.5s ease-in-out calc(1.4s + var(--k)*110ms) infinite}',
'@keyframes shim{0%,55%{background-position:100% 0}82%,100%{background-position:0 0}}',
'.ttl .dt{display:inline-block;width:.15em;height:.15em;margin-left:.05em;border-radius:50%;background:var(--lime);box-shadow:0 0 .35em rgba(200,255,61,.7);opacity:0;transform:translateY(-1.3em) scale(.3)}',
'.ttl.in .dt{animation:drop 1s cubic-bezier(.3,1.5,.5,1) calc(var(--k)*75ms + .3s) forwards,glow 3s ease-in-out 2.6s infinite}',
'@keyframes drop{0%{opacity:0;transform:translateY(-1.3em) scale(.3)}30%{opacity:1}100%{opacity:1;transform:none}}',
'@keyframes glow{50%{box-shadow:0 0 .65em .1em rgba(200,255,61,.95)}}',
'.a1{display:flex;align-items:center;justify-content:center;flex-wrap:wrap}',
'.a1-card{position:relative;z-index:1;width:min(430px,100%);margin-right:clamp(16px,3.5vw,44px);padding:22px 22px 20px;border:1px solid var(--line);border-radius:24px;background:linear-gradient(180deg,#18181E,#111115);box-shadow:0 30px 70px rgba(0,0,0,.45);transition:border-color .5s,box-shadow .6s}',
'.a1-card.fl{border-color:rgba(200,255,61,.5);box-shadow:0 30px 70px rgba(0,0,0,.45),0 0 46px rgba(200,255,61,.15)}',
'.a1-card .rv{opacity:0;transform:translateY(14px);filter:blur(4px);transition:opacity .8s ease,transform .9s cubic-bezier(.16,1,.3,1),filter .8s ease;transition-delay:calc(var(--k)*90ms)}',
'.a1-card.go .rv{opacity:1;transform:none;filter:none}',
'.hr{display:flex;align-items:center;gap:10px}',
'.a1-card .lab{font:500 13px var(--tx);color:var(--mut)}',
'.live{margin-left:auto;display:inline-flex;align-items:center;gap:7px;padding:4px 10px;border-radius:999px;border:1px solid rgba(74,222,128,.35);background:rgba(74,222,128,.08);color:var(--green);font:600 10.5px var(--tx);letter-spacing:.1em;text-transform:uppercase}',
'.live i{width:6px;height:6px;border-radius:50%;background:var(--green);box-shadow:0 0 9px var(--green);animation:blink 1.6s ease-in-out infinite}',
'@keyframes blink{50%{opacity:.35}}',
'.nr{display:flex;align-items:flex-end;gap:14px;margin-top:6px}',
'.odo{display:inline-flex;align-items:flex-start;font:700 clamp(42px,6vw,56px)/1.1 var(--hd);letter-spacing:-.04em;font-variant-numeric:tabular-nums}',
'.odo .dg{display:inline-block;height:1.1em;overflow:hidden}',
'.odo .st{display:block;transition:transform 1.1s cubic-bezier(.2,.9,.2,1)}',
'.odo .st span{display:block;height:1.1em;line-height:1.1}',
'.dl{margin-bottom:12px;font:600 12.5px var(--tx);color:var(--green);white-space:nowrap}',
'.dl em{color:var(--dim);font-style:normal;font-weight:400}',
'.ch{position:relative;margin-top:12px}',
'.ch svg{display:block;width:100%;height:auto;overflow:visible}',
'.ch .ln{stroke-dasharray:1;stroke-dashoffset:1;filter:drop-shadow(0 0 6px rgba(200,255,61,.45))}',
'.a1-card.go .ln{animation:draw 1.8s cubic-bezier(.5,0,.2,1) .35s forwards}',
'@keyframes draw{to{stroke-dashoffset:0}}',
'.ch .ar{opacity:0;transition:opacity 1.2s ease 1.1s}.a1-card.go .ar{opacity:1}',
'.ch .pt,.ch .pr{opacity:0;transition:opacity .6s ease 1.9s}.a1-card.go .pt,.a1-card.go .pr{opacity:1}',
'.a1-card.go .pr{animation:ping 2.2s ease-out 2s infinite;transform-box:fill-box;transform-origin:center}',
'@keyframes ping{0%{transform:scale(1);opacity:.9}100%{transform:scale(3.2);opacity:0}}',
'.tip{position:absolute;z-index:2;padding:6px 10px;border-radius:10px;background:#F4F4F0;color:#0B0B0E;font:600 12px var(--hd);white-space:nowrap;opacity:0;pointer-events:none;transform:translate(calc(-100% - 16px),-50%)}',
'.tip.show{animation:tip 2.4s cubic-bezier(.16,1,.3,1) forwards}',
'@keyframes tip{0%{opacity:0;transform:translate(calc(-100% - 6px),-50%) scale(.7)}12%{opacity:1;transform:translate(calc(-100% - 16px),-50%) scale(1)}80%{opacity:1;transform:translate(calc(-100% - 16px),-50%) scale(1)}100%{opacity:0;transform:translate(calc(-100% - 22px),-50%) scale(.96)}}',
'.xl{display:flex;justify-content:space-between;margin-top:8px;padding:0 2px;font:500 11px var(--tx);color:var(--dim)}',
'.sp{margin-top:18px;padding-top:16px;border-top:1px solid var(--line)}',
'.sp-bar{display:flex;gap:3px;height:8px}',
'.sp-bar i{display:block;height:100%;border-radius:8px;transition:flex-basis 1.1s cubic-bezier(.16,1,.3,1)}',
'.sw{flex:0 0 85%;background:var(--lime)}.sc{flex:1;background:#5E6A3E}',
'.sp-k{display:flex;justify-content:space-between;margin-top:11px;font:500 12.5px var(--tx);color:var(--mut)}',
'.sp-k b{margin-left:7px;color:var(--ink);font:600 12.5px var(--hd)}',
'.sp-k i{display:inline-block;width:8px;height:8px;margin-right:7px;border-radius:50%}',
'.sp-k .d1{background:var(--lime)}.sp-k .d2{background:#5E6A3E}',
'.phone{position:relative;z-index:2;animation:fl 7s ease-in-out infinite;width:250px;height:470px;padding:11px;border-radius:44px;background:#0A0A0D;border:1px solid #2C2C34;box-shadow:0 30px 70px rgba(0,0,0,.55),inset 0 0 0 2px #17171C;flex:none}',
'.phone:before{content:"";position:absolute;top:18px;left:50%;width:78px;height:22px;margin-left:-39px;border-radius:999px;background:#000;z-index:2}',
'.phone-s{position:relative;height:100%;border-radius:34px;overflow:hidden;padding:56px 12px 14px;background:radial-gradient(260px 220px at 50% 0,#2a3a12,#0f1208 70%)}',
'.clock{text-align:center;font:600 54px/1 var(--hd);letter-spacing:-.04em}',
'.date{text-align:center;margin:6px 0 16px;font:500 12px var(--tx);color:#B9C0A8}',
'.notifs{display:flex;flex-direction:column}',
'.nt{display:flex;align-items:flex-start;gap:9px;overflow:hidden;max-height:0;opacity:0;margin-bottom:0;padding:0 10px;border-radius:15px;background:rgba(44,44,50,.82);backdrop-filter:blur(6px);animation:ntIn .7s cubic-bezier(.16,1,.3,1) forwards}',
'.nt.out{animation:ntOut .5s ease forwards}',
'@keyframes ntIn{to{max-height:84px;opacity:1;margin-bottom:8px;padding:9px 10px}}',
'@keyframes ntOut{from{max-height:84px;opacity:1;margin-bottom:8px;padding:9px 10px}to{max-height:0;opacity:0;margin-bottom:0;padding:0 10px}}',
'.nt .ic{flex:none;width:22px;height:22px;border-radius:6px;background:#F4F4F0;color:#0B0B0E;display:grid;place-items:center;font:700 12px var(--hd);font-style:normal}',
'.nt.warn .ic{background:var(--amber)}',
'.nt b{display:block;font:600 12px/1.25 var(--tx)}',
'.nt span{display:block;font:400 11.5px/1.3 var(--tx);color:#C4C4CB}',
'.nt em{margin-left:auto;font:400 10.5px var(--tx);color:#8A8A93;font-style:normal;padding-top:1px}',
'@keyframes fl{50%{transform:translateY(-9px)}}',
'@media (max-width:767px){.hd{flex-direction:column;align-items:flex-start;gap:16px}.eb{font-size:11px}.hd h2{margin-top:14px;font-size:36px;line-height:1.05}.sub{font-size:14px}.stage{margin-top:30px}.a1-card{margin:0 0 22px}.phone{width:230px;height:430px}}',
'@media (max-width:480px){.dl em{display:none}}',
'@media (prefers-reduced-motion:reduce){*,*::before,*::after{animation:none!important;transition:none!important}.a1-card .ln{stroke-dashoffset:0}.a1-card .ar,.a1-card .pt{opacity:1}.a1-card .rv{opacity:1;transform:none;filter:none}.ttl .w>span{transform:none;filter:none;opacity:1}.ttl .lm>span{color:#C8FF3D;background:none}.ttl .dt{opacity:1;transform:none}.eb,.sub{opacity:1;transform:none}.eb:before{transform:none}.nt{max-height:84px;opacity:1;margin-bottom:8px;padding:9px 10px}}'
].join('\n');

const ttl = (parts) => {
  let k = 0; const out = [];
  parts.forEach((p) => p[0].split(/\s+/).filter(Boolean).forEach((w) => {
    const dot = /\.$/.test(w); if (dot) w = w.slice(0, -1);
    out.push('<span class="w' + (p[1] ? ' lm' : '') + '" style="--k:' + (k++) + '"><span>' + w + '</span></span>' + (dot ? '<i class="dt" style="--k:' + k + '"></i>' : '') + ' ');
  }));
  return out.join('');
};

const html = () => {
  const t1 = S('Your website can run', 'আপনার ওয়েবসাইটই চালাবে'), t2 = S('the whole shop.', 'পুরো দোকান।');
  const hrs = S(['10am', '11', '12', '1pm', '2', '3', '4', '5'], ['১০টা', '১১', '১২', '১টা', '২', '৩', '৪', '৫']);
  return '<div class="bz">' +
    '<div class="hd"><div><span class="eb">' + S('Business system', 'বিজনেস সিস্টেম') + '</span><h2 class="ttl" aria-label="' + t1 + ' ' + t2 + '">' + ttl([[t1, 0], [t2, 1]]) + '</h2></div>' +
    '<p class="sub">' + S('Sell at the counter and online from one stock count, get an alert for every order, and see your numbers from anywhere. Built to order: we add only what your business needs.', 'কাউন্টারে আর অনলাইনে একই স্টক থেকে বিক্রি করুন, প্রতিটি অর্ডারে নোটিফিকেশন পান, আর যেকোনো জায়গা থেকে হিসাব দেখুন। অর্ডার অনুযায়ী তৈরি: শুধু আপনার ব্যবসার যা দরকার।') + '</p></div>' +
    '<div class="stage"><div class="a1"><div class="a1-card">' +
    '<div class="rv hr" style="--k:0"><span class="lab">' + S("Today's sales", 'আজকের বিক্রি') + '</span><span class="live"><i></i>' + S('Live', 'লাইভ') + '</span></div>' +
    '<div class="rv nr" style="--k:1"><b class="odo" aria-label="' + S("Today's sales", 'আজকের বিক্রি') + '"></b><span class="dl">▲ ' + dg('12.4') + '% <em>' + S('vs yesterday', 'গতকালের চেয়ে') + '</em></span></div>' +
    '<div class="rv ch" style="--k:2"><svg viewBox="0 0 360 120" aria-hidden="true"><defs><linearGradient id="bzag" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#C8FF3D" stop-opacity=".30"/><stop offset="1" stop-color="#C8FF3D" stop-opacity="0"/></linearGradient></defs><g stroke="#24242B" stroke-width="1" stroke-dasharray="3 5"><path d="M0 24H360M0 60H360M0 96H360"/></g><path class="ar" d="" fill="url(#bzag)"/><path class="ln" d="" pathLength="1" fill="none" stroke="#C8FF3D" stroke-width="2.5" stroke-linecap="round" stroke-linejoin="round"/><circle class="pr" r="5" fill="none" stroke="#C8FF3D" stroke-width="1.5"/><circle class="pt" r="4.5" fill="#C8FF3D"/></svg><div class="tip"></div></div>' +
    '<div class="rv xl" style="--k:3">' + hrs.map((h) => '<span>' + h + '</span>').join('') + '</div>' +
    '<div class="rv sp" style="--k:4"><div class="sp-bar"><i class="sw"></i><i class="sc"></i></div><div class="sp-k"><span><i class="d1"></i>' + S('Website', 'ওয়েবসাইট') + '<b class="vw"></b></span><span><i class="d2"></i>' + S('Counter', 'কাউন্টার') + '<b class="vc"></b></span></div></div>' +
    '</div><div class="phone" aria-hidden="true"><div class="phone-s"><div class="clock"></div><div class="date"></div><div class="notifs"></div></div></div></div></div></div>';
};

const mkA1 = (rt) => {
  const q = (s) => rt.querySelector(s);
  const card = q('.a1-card'), odo = q('.odo'), list = q('.notifs'), tip = q('.tip'), ln = q('.ln'), ar = q('.ar'), pt = q('.pt'), pr = q('.pr'), sw = q('.sw'), vw = q('.vw'), vc = q('.vc'), clock = q('.clock'), date = q('.date');
  const data = [
    { k: 'o', n: S('Monsoon Tee', 'মনসুন টি-শার্ট'), v: 1450, m: S('bKash', 'বিকাশ'), s: 'w' },
    { k: 'o', n: S('Night Shift Hoodie', 'নাইট শিফট হুডি'), v: 2950, m: S('Card', 'কার্ড'), s: 'w' },
    { k: 'c', n: S('Block Hoodie', 'ব্লক হুডি'), v: 3200, m: S('Cash', 'ক্যাশ'), s: 'c' },
    { k: 'l', n: S('Night Shift Hoodie', 'নাইট শিফট হুডি'), left: 4 }
  ];
  const base = [4, 9, 7, 12, 15, 13, 18, 10], VM = 64, W = 360, H = 120;
  let tm = null, i = 0, total = 0, web = 0, cnt = 0, last = 0, raf = 0, run = false, tos = [];
  const TO = (f, ms) => { const id = setTimeout(f, ms); tos.push(id); return id; };
  const build = (str) => {
    odo.innerHTML = '';
    for (let k = 0; k < str.length; k++) {
      const ch = str[k], e = document.createElement('span');
      if (/[0-9০-৯]/.test(ch)) { e.className = 'dg'; let h = '<span class="st">'; for (let d = 0; d < 10; d++) h += '<span>' + (bn ? BND[d] : d) + '</span>'; e.innerHTML = h + '</span>'; } else { e.textContent = ch; }
      odo.appendChild(e);
    }
  };
  const num = (c) => { const p = BND.indexOf(c); return p >= 0 ? p : +c; };
  const setOdo = (v, inst) => {
    const str = fmt(v);
    if (str.length !== odo.children.length) build(str);
    for (let k = 0; k < str.length; k++) {
      if (/[0-9০-৯]/.test(str[k])) { const st = odo.children[k].firstChild; st.style.transition = inst ? 'none' : ''; st.style.transitionDelay = inst ? '0ms' : ((str.length - 1 - k) * 45) + 'ms'; st.style.transform = 'translateY(-' + (num(str[k]) * 1.1) + 'em)'; }
    }
  };
  const pts = (v) => v.map((y, k) => [8 + k * ((W - 16) / 7), H - 12 - (Math.min(y, VM) / VM) * (H - 24)]);
  const path = (p) => { let d = 'M' + p[0][0] + ',' + p[0][1]; for (let k = 0; k < p.length - 1; k++) { const a = p[k - 1] || p[k], b = p[k], c = p[k + 1], e = p[k + 2] || c; d += ' C' + (b[0] + (c[0] - a[0]) / 6) + ',' + (b[1] + (c[1] - a[1]) / 6) + ' ' + (c[0] - (e[0] - b[0]) / 6) + ',' + (c[1] - (e[1] - b[1]) / 6) + ' ' + c[0] + ',' + c[1]; } return d; };
  const draw = (l) => { const p = pts(base.slice(0, 7).concat([l])), d = path(p), qq = p[7]; ln.setAttribute('d', d); ar.setAttribute('d', d + ' L' + qq[0] + ',' + H + ' L8,' + H + ' Z'); [pt, pr].forEach((c) => { c.setAttribute('cx', qq[0]); c.setAttribute('cy', qq[1]); }); tip.style.left = (qq[0] / W * 100) + '%'; tip.style.top = (qq[1] / H * 100) + '%'; };
  const chart = (to) => { cancelAnimationFrame(raf); const from = last, t0 = performance.now(); (function f(t) { const k = Math.min(1, (t - t0) / 1100), e = 1 - Math.pow(1 - k, 3); last = from + (to - from) * e; draw(last); if (k < 1) raf = requestAnimationFrame(f); })(t0); };
  const split = () => { sw.style.flexBasis = (web / (web + cnt) * 100) + '%'; vw.textContent = fmt(web); vc.textContent = fmt(cnt); };
  const tick = () => { const d = new Date(), z = (n) => (n < 10 ? '0' : '') + n; clock.textContent = dg(z(d.getHours()) + ':' + z(d.getMinutes())); try { date.textContent = d.toLocaleDateString(bn ? 'bn-BD' : 'en-GB', { weekday: 'long', day: 'numeric', month: 'long' }); } catch (e) { date.textContent = ''; } };
  const reset = () => { card.classList.remove('go', 'fl'); total = 88160; web = 74910; cnt = 13250; last = base[7]; i = 0; setOdo(total, true); draw(last); split(); list.innerHTML = ''; tip.className = 'tip'; void card.offsetWidth; };
  const step = () => {
    const o = data[i % data.length]; i++;
    const warn = o.k === 'l', ttxt = o.k === 'o' ? S('New online order', 'নতুন অনলাইন অর্ডার') : (o.k === 'c' ? S('Counter sale', 'কাউন্টারে বিক্রি') : S('Low stock', 'স্টক কমে গেছে'));
    const dtxt = warn ? o.n + ' · ' + S(o.left + ' left', dg(o.left) + 'টি বাকি') : o.n + ' · ' + fmt(o.v) + ' · ' + o.m;
    const d = document.createElement('div'); d.className = 'nt' + (warn ? ' warn' : '');
    d.innerHTML = '<i class="ic">' + (warn ? '!' : 'w') + '</i><div><b>' + ttxt + '</b><span>' + dtxt + '</span></div><em>' + S('now', 'এখন') + '</em>';
    list.insertBefore(d, list.firstChild);
    const all = list.querySelectorAll('.nt');
    if (all.length > 3) { const l = all[all.length - 1]; l.classList.add('out'); TO(() => l.remove(), 520); }
    if (o.v) {
      total += o.v; if (o.s === 'w') web += o.v; else cnt += o.v;
      setOdo(total); split(); chart(last + o.v / 150);
      tip.textContent = '+' + fmt(o.v) + ' · ' + o.n; tip.classList.remove('show'); void tip.offsetWidth; tip.classList.add('show');
      card.classList.add('fl'); TO(() => card.classList.remove('fl'), 1100);
    }
    if (i >= 5) { clearInterval(tm); TO(() => { if (run) api.start(); }, 3600); }
  };
  const api = {
    start() {
      api.stop(); run = true; reset(); tick();
      clockT = setInterval(tick, 20000);
      if (matchMedia('(prefers-reduced-motion: reduce)').matches) { card.classList.add('go'); step(); step(); return; }
      requestAnimationFrame(() => requestAnimationFrame(() => { if (run) card.classList.add('go'); }));
      TO(() => { if (run) step(); }, 2600);
      tm = setInterval(step, 2900);
    },
    stop() { run = false; clearInterval(tm); clearInterval(clockT); cancelAnimationFrame(raf); tos.forEach(clearTimeout); tos = []; }
  };
  reset(); tick();
  return api;
};

const onVis = () => { if (!A1) return; if (document.hidden) A1.stop(); else if (vis) A1.start(); };
const render = () => {
  if (A1) A1.stop();
  if (ioV) ioV.disconnect();
  sh.innerHTML = '<style>' + CSS + '</style>' + html();
  root = sh.querySelector('.bz');
  const h2 = root.querySelector('h2');
  A1 = mkA1(root);
  ioV = new IntersectionObserver((es) => es.forEach((e) => {
    const r = e.intersectionRatio;
    if (r >= 0.2) { root.classList.add('hin'); h2.classList.add('in'); }
    else if (r === 0) { root.classList.remove('hin'); h2.classList.remove('in'); }
    const was = vis; vis = e.isIntersecting && r > 0.18;
    if (vis && !was && !document.hidden) A1.start(); else if (!vis && was) A1.stop();
  }), { threshold: [0, 0.18, 0.2, 0.4] });
  ioV.observe(root);
};
document.addEventListener('visibilitychange', onVis);
render();
return {
  get bn() { return bn; },
  setLang(b) { bn = !!b; vis = false; render(); },
  destroy() { if (A1) A1.stop(); if (ioV) ioV.disconnect(); document.removeEventListener('visibilitychange', onVis); sh.innerHTML = ''; }
};
