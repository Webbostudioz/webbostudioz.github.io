# Services section: four animated tabs (Websites, Software, Social media, Events). Runs after safe_scan, before build.
# Replaces the three-level cards in #services with a Shadow DOM island (#svHost) in Main and HomePhone, and rewrites the heading text.
import re, json
OUT = '/home/claude/webbo-canvas/project/'
MARK = 'svMount('

CSS = r'''
:host{display:block;--lime:#C8FF3D;--hd:'Space Grotesk','Hind Siliguri',system-ui,sans-serif;--tx:Inter,'Hind Siliguri',system-ui,sans-serif;color:#F4F4F0;font:400 16px/1.55 var(--tx)}
*{box-sizing:border-box}button{font-family:inherit}
.tabs{display:flex;gap:8px;flex-wrap:wrap;margin-bottom:22px}
.chip{position:relative;overflow:hidden;min-height:50px;display:inline-flex;align-items:center;gap:10px;padding:0 22px;border-radius:999px;border:1.5px solid #2A2A33;background:transparent;color:#F4F4F0;font:600 15px var(--tx);cursor:pointer;transition:border-color .25s,background .3s,color .3s,scale .15s;-webkit-tap-highlight-color:transparent}
.chip svg{width:18px;height:18px;flex:none;transition:transform .35s cubic-bezier(.3,1.4,.5,1)}
@media (hover:hover){.chip:hover{border-color:#6A6A76}.chip:hover svg{transform:rotate(-8deg) scale(1.12)}}
.chip:active{scale:.94}.chip:focus-visible{outline:2px solid var(--lime);outline-offset:3px}
.chip.on{background:#F4F4F0;color:#0B0B0E;border-color:#F4F4F0}
.chip.act:after{content:"";position:absolute;left:22px;right:22px;bottom:7px;height:2px;border-radius:2px;background:#0B0B0E;transform-origin:left;animation:tabp 16s linear forwards}
@keyframes tabp{from{transform:scaleX(0)}to{transform:scaleX(1)}}
.pnl{display:grid;grid-template-columns:1fr 1.05fr;border-radius:26px;border:1px solid #26262D;background:#111116;overflow:hidden;min-height:420px;animation:sw .55s cubic-bezier(.16,1,.3,1)}
@keyframes sw{from{opacity:0;transform:translateX(18px)}to{opacity:1;transform:none}}
.a{padding:40px;display:flex;flex-direction:column;gap:18px;align-items:flex-start}
.a h3{margin:0;font:700 36px/1.08 var(--hd);letter-spacing:-.035em}
.a p{margin:0;font-size:17px;line-height:1.6;color:#B4B4BC}
.a ul{margin:0;padding:0;list-style:none;display:flex;flex-direction:column;gap:10px;color:#CFCFD6;font-size:15.5px;line-height:1.45}
.a li{display:flex;gap:10px}.a li b{color:var(--lime);font-weight:700;flex:none}
.tag{display:inline-flex;align-items:center;height:24px;padding:0 10px;border-radius:999px;background:rgba(200,255,61,.12);color:var(--lime);font:700 10.5px var(--tx);letter-spacing:.12em;text-transform:uppercase}
.ladder{display:flex;align-items:center;gap:6px;flex-wrap:wrap;font:600 11.5px var(--tx);color:#9A9AA3}
.ladder b{padding:4px 9px;border-radius:999px;background:#1C1C22;font-weight:600}.ladder b.l{background:rgba(200,255,61,.14);color:var(--lime)}.ladder s{width:10px;height:1px;background:#3A3A44}
.btn{position:relative;overflow:hidden;isolation:isolate;margin-top:auto;display:inline-flex;align-items:center;justify-content:center;min-height:50px;padding:0 26px;border:0;border-radius:999px;background:transparent;color:#0B0B0E;font:600 15px var(--tx);cursor:pointer;transition:color .3s,box-shadow .3s,scale .15s;-webkit-tap-highlight-color:transparent}
.btn:before{content:"";position:absolute;inset:0;z-index:-1;border-radius:inherit;background:var(--lime);transition:transform .45s cubic-bezier(.7,0,.2,1)}
.btn .t{display:grid;overflow:hidden}.btn .t i{grid-area:1/1;font-style:normal;white-space:nowrap;transition:transform .4s cubic-bezier(.7,0,.2,1),opacity .3s}
.btn .t i+i{transform:translateY(110%);opacity:0}
.btn .ar{display:inline-block;transition:transform .3s}
@media (hover:hover){.btn:hover{color:var(--lime);box-shadow:inset 0 0 0 2px var(--lime)}.btn:hover:before{transform:scale(0)}.btn:hover .t i:first-child{transform:translateY(-110%);opacity:0}.btn:hover .t i+i{transform:none;opacity:1}.btn:hover .ar{transform:translateX(4px)}}
.btn:focus-visible{outline:2px solid #F4F4F0;outline-offset:3px}.btn:active{scale:.95}
.v{position:relative;background:radial-gradient(70% 70% at 70% 30%,rgba(125,165,40,.28),transparent 70%),#0D0D10;border-left:1px solid #22222A;display:flex;align-items:center;justify-content:center;padding:30px;min-height:340px;overflow:hidden}
.pvh{position:relative;flex:none}
.pvx{position:absolute;left:0;top:0;transform-origin:0 0;width:380px;height:300px;color:#F4F4F0;font:400 13px var(--tx)}
.pvx>.root{animation:fl 8s ease infinite}
@keyframes fl{0%{opacity:0;transform:translateY(10px)}4%,93%{opacity:1;transform:none}98%,100%{opacity:0}}
.cnt:after{counter-reset:n var(--n);content:counter(n)}
.bn .cnt:after{content:counter(n,bengali)}
.card3{position:absolute;inset:0 0 auto 0;height:282px;border-radius:16px;border:1px solid #2A2A33;background:#0B0B0E;box-shadow:0 24px 60px rgba(0,0,0,.55);overflow:hidden}
.w .tb2{display:flex;align-items:center;gap:6px;height:34px;padding:0 20px 0 12px;border-bottom:1px solid #1E1E25}
.w .tb2>i{width:8px;height:8px;border-radius:50%;background:#2A2A33}
.w .url{margin:0 8px;flex:1;height:20px;border-radius:10px;background:#15151A;display:flex;align-items:center;padding:0 10px;color:#9A9AA3;font-size:11px}
.w .url b{display:inline-block;overflow:hidden;white-space:nowrap;font-weight:500;width:12ch;animation:wurl 8s steps(12) infinite}
@keyframes wurl{0%{width:0}8%,100%{width:12ch}}
.w .cart{position:relative;font:600 11px var(--tx);color:#B4B4BC}
.w .cart em{position:absolute;top:-6px;right:-9px;width:16px;height:16px;border-radius:50%;background:var(--lime);color:#0B0B0E;font:700 10px/16px var(--tx);text-align:center;font-style:normal;animation:wcart 8s infinite}
@keyframes wcart{0%,63%{transform:scale(0)}67%{transform:scale(1.35)}70%,100%{transform:scale(1)}}
.w .hero{position:relative;margin:12px 12px 10px;height:84px;border-radius:12px;background:linear-gradient(135deg,#C8FF3D,#7DA528);padding:16px;animation:whero 8s infinite}
@keyframes whero{0%,5%{opacity:0;transform:translateY(14px) scale(.97)}14%,100%{opacity:1;transform:none}}
.w .hl{height:10px;border-radius:5px;background:rgba(11,11,14,.78);transform-origin:left;animation:whl 8s infinite}
.w .hl.a{width:58%}.w .hl.b{width:38%;margin-top:9px;opacity:.5;animation-name:whl2}
@keyframes whl{0%,12%{transform:scaleX(0)}20%,100%{transform:scaleX(1)}}
@keyframes whl2{0%,16%{transform:scaleX(0)}24%,100%{transform:scaleX(1)}}
.w .hbtn{position:absolute;right:14px;bottom:12px;height:22px;padding:0 12px;border-radius:11px;background:#0B0B0E;color:var(--lime);font:600 10px/22px var(--tx)}
.w .prods{display:grid;grid-template-columns:repeat(3,1fr);gap:8px;margin:0 12px}
.w .pr{height:116px;border-radius:10px;background:#15151A;padding:8px;display:flex;flex-direction:column;gap:6px}
.w .pr .im{flex:1;border-radius:7px;background:linear-gradient(135deg,#26262E,#1B1B21)}.w .p2 .im{background:linear-gradient(135deg,#3A4A18,#22300C)}
.w .pr .ln{height:6px;width:70%;border-radius:3px;background:#2A2A33}
.w .p1{animation:wp1 8s infinite}.w .p2{animation:wp2 8s infinite}.w .p3{animation:wp3 8s infinite}
@keyframes wp1{0%,18%{opacity:0;transform:translateY(16px)}25%,100%{opacity:1;transform:none}}
@keyframes wp2{0%,23%{opacity:0;transform:translateY(16px)}30%,100%{opacity:1;transform:none}}
@keyframes wp3{0%,28%{opacity:0;transform:translateY(16px)}35%,100%{opacity:1;transform:none}}
.w .buy{position:relative;height:22px;border-radius:11px;background:#2A2A33;display:grid;font:600 10px var(--tx);overflow:hidden}
.w .buy span{grid-area:1/1;display:flex;align-items:center;justify-content:center}
.w .p2 .buy{animation:wbuy 8s infinite}
@keyframes wbuy{0%,59%{background:#2A2A33;transform:none}61%{transform:scale(.9)}63%,100%{background:var(--lime);color:#0B0B0E;transform:none}}
.w .buy .a{animation:wba 8s infinite}.w .buy .b{opacity:0;animation:wbb 8s infinite}
@keyframes wba{0%,61%{opacity:1}62%,100%{opacity:0}}@keyframes wbb{0%,62%{opacity:0}63%,100%{opacity:1}}
.w .cur{position:absolute;left:0;top:0;width:20px;height:20px;z-index:3;animation:wcur 8s infinite;filter:drop-shadow(0 2px 4px rgba(0,0,0,.6))}
@keyframes wcur{0%,42%{opacity:0;transform:translate(330px,150px)}46%{opacity:1;transform:translate(330px,150px)}58%{opacity:1;transform:translate(183px,236px)}60%{transform:translate(183px,236px) scale(.8)}63%{transform:translate(183px,236px) scale(1)}74%{opacity:1;transform:translate(230px,262px)}80%,100%{opacity:0;transform:translate(230px,262px)}}
.w .toast{position:absolute;top:42px;right:18px;z-index:4;padding:8px 14px;border-radius:999px;background:var(--lime);color:#0B0B0E;font:700 11.5px var(--tx);animation:wtoast 8s infinite;box-shadow:0 10px 30px rgba(0,0,0,.5);white-space:nowrap}
@keyframes wtoast{0%,66%{opacity:0;transform:translateY(-12px)}70%,92%{opacity:1;transform:none}97%,100%{opacity:0}}
.s .card3{padding:16px;display:flex;flex-direction:column;gap:12px}
.s .dh{display:flex;justify-content:space-between;align-items:center;font:700 14px var(--hd)}
.s .live{display:flex;gap:6px;align-items:center;font:600 11px var(--tx);color:#7AD36A}.s .live i{width:7px;height:7px;border-radius:50%;background:#7AD36A;animation:pls 1.4s infinite}
@keyframes pls{50%{opacity:.25}}
.s .kp{display:grid;grid-template-columns:1fr 1fr 70px;gap:10px}
.s .kp>div{padding:10px 12px;border-radius:12px;background:#15151A}.s .kp small{display:block;color:#9A9AA3;font-size:11px}.s .kp strong{font:700 24px var(--hd);letter-spacing:-.02em}
.s .scan{position:relative;overflow:hidden;display:flex;align-items:center;padding:8px}
.s .bc{width:100%;height:38px;background:repeating-linear-gradient(90deg,#E8E8E0 0 2px,transparent 2px 4px,#E8E8E0 4px 5px,transparent 5px 8px);border-radius:3px}
.s .scan u{position:absolute;left:4px;right:4px;height:2px;background:var(--lime);box-shadow:0 0 12px var(--lime);animation:scn 8s infinite}
@keyframes scn{0%,24%{top:10px;opacity:0}26%{top:10px;opacity:1}30%{top:50px}34%{top:10px}38%{top:50px;opacity:1}40%,100%{top:50px;opacity:0}}
.s .cnt.o{--n:42;animation:co 8s infinite}.s .cnt.q{--n:119;animation:cq 8s infinite}
@keyframes co{0%,6%{--n:0}22%{--n:41}38%{--n:41}40%,100%{--n:42}}
@keyframes cq{0%,6%{--n:0}22%{--n:118}38%{--n:118}40%,100%{--n:119}}
.s .rr{display:grid;grid-template-columns:150px 1fr 26px;white-space:nowrap;align-items:center;gap:10px;font-size:12px;color:#CFCFD6}
.s .tr{height:8px;border-radius:4px;background:#1E1E25;overflow:hidden}.s .tr i{display:block;height:100%;border-radius:4px;background:var(--lime)}
.s .t1 i{width:74%;animation:sb1 8s infinite}.s .t2 i{width:22%;background:#FF8A7A;animation:sb2 8s infinite}.s .t3 i{width:58%;animation:sb3 8s infinite}
@keyframes sb1{0%,8%{width:0}20%,40%{width:82%}46%,100%{width:74%}}
@keyframes sb2{0%,10%{width:0}22%,100%{width:22%}}
@keyframes sb3{0%,12%{width:0}24%,100%{width:58%}}
.s .nn{display:grid;text-align:right;font-weight:700}.s .nn span{grid-area:1/1}
.s .nn .x1{animation:nx1 8s infinite}.s .nn .x2{opacity:1;animation:nx2 8s infinite}
@keyframes nx1{0%,40%{opacity:1}41%,100%{opacity:0}}@keyframes nx2{0%,40%{opacity:0}41%,100%{opacity:1}}
.s .lowt{display:inline-block;margin-left:6px;padding:1px 6px;border-radius:6px;background:rgba(255,138,122,.16);color:#FF8A7A;font:700 9.5px var(--tx);animation:lowp 8s infinite}
@keyframes lowp{0%,58%{opacity:0;transform:scale(.4)}62%{transform:scale(1.2)}65%,100%{opacity:1;transform:none}}
.s .toast{position:absolute;left:16px;right:16px;bottom:14px;height:34px;border-radius:10px;background:#15151A;border:1px solid #2A2A33;display:flex;align-items:center;gap:8px;padding:0 12px;font-size:12px;animation:stoast 8s infinite;white-space:nowrap;overflow:hidden}
.s .toast i{width:8px;height:8px;border-radius:50%;background:var(--lime);flex:none}
@keyframes stoast{0%,36%{opacity:0;transform:translateY(14px)}40%,54%{opacity:1;transform:none}58%,100%{opacity:0;transform:translateY(-6px)}}
.so .feed{position:absolute;left:0;top:0;width:204px;border-radius:16px;border:1px solid #2A2A33;background:#0B0B0E;padding:12px;box-shadow:0 24px 60px rgba(0,0,0,.55)}
.so .ph-h{display:flex;align-items:center;gap:8px;margin-bottom:10px;font-size:12px}.so .ph-h b{display:block;font:700 13px var(--hd)}.so .ph-h small{color:#8A8A93;font-size:10.5px}
.so .av{width:32px;height:32px;border-radius:50%;background:linear-gradient(135deg,var(--lime),#7DA528);box-shadow:0 0 0 2px #0B0B0E,0 0 0 4px rgba(200,255,61,.5);flex:none}
.so .gr3{display:grid;grid-template-columns:repeat(3,1fr);gap:5px}
.so .gr3 i{aspect-ratio:1;border-radius:8px;background:#1A1A20;position:relative;overflow:visible}
.so .gr3 i:nth-child(1),.so .gr3 i:nth-child(5),.so .gr3 i:nth-child(9){background:linear-gradient(135deg,var(--lime),#7DA528)}
.so .gr3 i:nth-child(3),.so .gr3 i:nth-child(7){background:linear-gradient(135deg,#3A3A44,#22222A)}.so .gr3 i:nth-child(8){background:linear-gradient(135deg,#E4FF8A,#C8FF3D)}
.so .gr3 i:nth-child(2):after{content:"";position:absolute;right:5px;top:5px;border:5px solid transparent;border-left:8px solid #F4F4F0;opacity:.8;transform:scale(.6)}
.so .hrt{position:absolute;left:50%;top:50%;color:#0B0B0E;width:22px;height:22px;margin:-11px;animation:hrt 8s infinite;z-index:2}
@keyframes hrt{0%,46%{opacity:0;transform:scale(.2)}50%{opacity:1;transform:scale(1.4)}54%{transform:scale(1)}64%{opacity:1;transform:translateY(-16px)}70%,100%{opacity:0;transform:translateY(-24px)}}
.so .rt{position:absolute;left:220px;right:0;top:0;display:flex;flex-direction:column;gap:10px}
.so .stc{display:grid;grid-template-columns:1fr 1fr;gap:8px;padding:12px;border-radius:14px;border:1px solid #2A2A33;background:#0B0B0E;box-shadow:0 24px 60px rgba(0,0,0,.55)}
.so .stc small{display:block;color:#9A9AA3;font-size:10.5px}.so .stc strong{font:700 21px var(--hd);letter-spacing:-.02em}
.so .cnt.l{--n:1284;animation:cl 8s infinite}.so .cnt.f{--n:86;animation:cf 8s infinite}
@keyframes cl{0%,14%{--n:0}46%,100%{--n:1284}}@keyframes cf{0%,14%{--n:0}46%,100%{--n:86}}
.so .pl:before{content:"+"}
.so .chat{display:flex;flex-direction:column;gap:8px;padding:12px;border-radius:14px;border:1px solid #2A2A33;background:#0B0B0E;box-shadow:0 24px 60px rgba(0,0,0,.55);min-height:150px;position:relative}
.so .mb{padding:8px 11px;border-radius:12px;font-size:12px;max-width:92%}
.so .m1{align-self:flex-start;background:#1B1B21;border-bottom-left-radius:4px;animation:m1 8s infinite}.so .m2{align-self:flex-end;background:var(--lime);color:#0B0B0E;font-weight:600;border-bottom-right-radius:4px;animation:m2 8s infinite}
@keyframes m1{0%,40%{opacity:0;transform:translateY(10px)}45%,100%{opacity:1;transform:none}}
@keyframes m2{0%,58%{opacity:0;transform:translateY(10px)}63%,100%{opacity:1;transform:none}}
.so .typ{position:absolute;right:12px;bottom:12px;display:flex;gap:4px;padding:8px 10px;border-radius:12px;background:var(--lime);animation:typ 8s infinite}
.so .typ i{width:5px;height:5px;border-radius:50%;background:#0B0B0E;animation:bnc 1s infinite}.so .typ i:nth-child(2){animation-delay:.15s}.so .typ i:nth-child(3){animation-delay:.3s}
@keyframes typ{0%,48%{opacity:0}50%,57%{opacity:1}58%,100%{opacity:0}}@keyframes bnc{50%{transform:translateY(-3px)}}
.ev .card3{padding:16px;display:flex;flex-direction:column;gap:12px}
.ev .tk2{display:flex;border-radius:14px;background:linear-gradient(135deg,#1A1A20,#101014);border:1px solid #2A2A33}
.ev .tk2 .m{flex:1;padding:14px 16px;display:flex;flex-direction:column;gap:5px}.ev .tk2 .m b{font:700 17px var(--hd)}.ev .tk2 .m small{color:#9A9AA3}
.ev .tk2 .q{position:relative;width:96px;border-left:2px dashed #2A2A33;display:flex;align-items:center;justify-content:center;overflow:hidden}
.ev .qr{width:54px;height:54px;border-radius:6px;background:conic-gradient(#F4F4F0 25%,#0B0B0E 0 50%,#F4F4F0 0 75%,#0B0B0E 0);background-size:14px 14px}
.ev .tk2 u{position:absolute;left:12px;right:12px;height:2px;background:var(--lime);box-shadow:0 0 12px var(--lime);animation:qsc 8s infinite}
@keyframes qsc{0%,10%{top:14px;opacity:0}12%{top:14px;opacity:1}18%{top:70px}22%{top:14px}28%{top:70px}30%,100%{top:70px;opacity:0}}
.ev .valid{position:absolute;right:14px;top:50%;margin-top:-13px;padding:5px 10px;border-radius:999px;background:var(--lime);color:#0B0B0E;font:700 11px var(--tx);animation:vld 8s infinite;box-shadow:0 8px 24px rgba(0,0,0,.5);white-space:nowrap}
@keyframes vld{0%,30%{opacity:0;transform:scale(.4)}34%{opacity:1;transform:scale(1.15)}37%{transform:scale(1)}50%,100%{opacity:1}}
.ev .gt{padding:12px 14px;border-radius:14px;background:#15151A;display:flex;flex-direction:column;gap:8px}
.ev .gt .r{display:flex;align-items:baseline;gap:8px}.ev .gt small{color:#9A9AA3;flex:1}.ev .gt strong{font:700 26px var(--hd);letter-spacing:-.02em}.ev .gt span{color:#8A8A93}
.ev .cnt.g{--n:248;animation:cg 8s infinite}
@keyframes cg{0%,8%{--n:0}30%{--n:247}34%,100%{--n:248}}
.ev .pb{height:8px;border-radius:4px;background:#1E1E25;overflow:hidden}.ev .pb i{display:block;height:100%;width:83%;border-radius:4px;background:var(--lime);animation:pbw 8s infinite}
@keyframes pbw{0%,8%{width:0}30%{width:82%}34%,100%{width:83%}}
.ev .rw{display:flex;align-items:center;gap:10px;font-size:12px;color:#CFCFD6}.ev .rw i{width:22px;height:22px;border-radius:50%;background:#26262E;color:var(--lime);font:700 10px/22px var(--tx);text-align:center;font-style:normal}.ev .rw span{margin-left:auto;color:#8A8A93}
.ev .e1{animation:er1 8s infinite}.ev .e2{animation:er2 8s infinite}.ev .e3{animation:er3 8s infinite}
@keyframes er1{0%,38%{opacity:0;transform:translateX(-14px)}44%,100%{opacity:1;transform:none}}
@keyframes er2{0%,46%{opacity:0;transform:translateX(-14px)}52%,100%{opacity:1;transform:none}}
@keyframes er3{0%,54%{opacity:0;transform:translateX(-14px)}60%,100%{opacity:1;transform:none}}
:host(.off) *,:host(.off) *:before,:host(.off) *:after{animation-play-state:paused!important}
@media (max-width:900px){.a{padding:32px 28px}.a h3{font-size:30px}}
@media (max-width:767px){
.tabs{display:grid;grid-template-columns:1fr 1fr;gap:8px;margin-bottom:16px}.chip{min-height:48px;padding:0 14px;justify-content:center;font-size:14px}.chip.act:after{left:14px;right:14px}
.pnl{display:flex;flex-direction:column;min-height:0;border-radius:22px}
.a{padding:24px 20px;gap:16px}.a h3{font-size:28px}.a p{font-size:15px}.a ul{font-size:14.5px}.btn{width:100%;margin-top:6px}
.v{order:-1;border-left:0;border-bottom:1px solid #22222A;min-height:250px;padding:20px 16px}}
@media (prefers-reduced-motion:reduce){.pvx *,.pnl,.chip.act:after{animation:none!important}}
'''

JS = r'''
  svSync(bn) {
    this._svBn = bn;
    if (this._svq) return;
    this._svq = requestAnimationFrame(() => {
      this._svq = 0;
      const host = document.getElementById('svHost');
      if (!host) return;
      if (host.__sv) { if (host.__sv.bn !== this._svBn) host.__sv.setLang(this._svBn); return; }
      try { host.__sv = this.svMount(host, this._svBn, (i) => { this.fmOpen(); this.setState({ fsel: { [i]: 1 } }); }); } catch (e) { try { console.error(e); } catch (e2) {} }
    });
  }
  svMount(host, bn0, ask) {
    const sh = host.attachShadow({ mode: 'open' });
    let bn = !!bn0, tab = 0, auto = true, io = null, ro = null, wasOut = false;
    const BND = '০১২৩৪৫৬৭৮৯', S = (en, b) => (bn ? b : en), dg = (s) => (bn ? String(s).replace(/[0-9]/g, (d) => BND[d]) : String(s));
    if (!document.getElementById('sv-prop')) { const st = document.createElement('style'); st.id = 'sv-prop'; st.textContent = '@property --n{syntax:"<integer>";initial-value:0;inherits:true}'; document.head.appendChild(st); }
    const CSS = __CSS__;
    const KEYS = ['web', 'soft', 'soc', 'evt'];
    const IC = { web: '<path d="M3 5h18v14H3zM3 9h18"/>', soft: '<path d="M8 8l-4 4 4 4M16 8l4 4-4 4M13 6l-2 12"/>', soc: '<path d="M4 5h16v11H9l-5 4z"/>', evt: '<path d="M4 7h16v4a2 2 0 0 0 0 4v4H4v-4a2 2 0 0 0 0-4zM10 7v12"/>' };
    const svg = (k) => '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">' + IC[k] + '</svg>';
    const SV = () => ({
      web: { n: S('Websites & online stores', 'ওয়েবসাইট ও অনলাইন স্টোর'), s: S('Websites', 'ওয়েবসাইট'), tag: S('Most chosen', 'সবচেয়ে জনপ্রিয়'),
        d: S('Look professional, get found and take orders online.', 'পেশাদার দেখান, সহজে খুঁজে পাওয়া যাক, আর অনলাইনে অর্ডার নিন।'),
        pts: [S('Business sites, portfolios and event pages', 'বিজনেস সাইট, পোর্টফোলিও আর ইভেন্ট পেজ'), S('Online stores with bKash, Nagad and card', 'বিকাশ, নগদ আর কার্ডসহ অনলাইন স্টোর'), S('In Bangla, English or both', 'বাংলা, ইংরেজি বা দুটোতেই')] },
      soft: { n: S('Business software', 'বিজনেস সফটওয়্যার'), s: S('Software', 'সফটওয়্যার'), tag: '',
        d: S('Run the counter, the stock and the orders from one place.', 'কাউন্টার, স্টক আর অর্ডার, সব এক জায়গা থেকে চালান।'),
        pts: [S('POS with barcode scanning', 'বারকোড স্ক্যানসহ POS'), S('One stock count for shop and website', 'দোকান আর ওয়েবসাইটের জন্য একটাই স্টকের হিসাব'), S('Dashboards, reports and staff logins', 'ড্যাশবোর্ড, রিপোর্ট আর স্টাফ লগইন')] },
      soc: { n: S('Social media', 'সোশ্যাল মিডিয়া'), s: S('Social media', 'সোশ্যাল মিডিয়া'), tag: S('New', 'নতুন'),
        d: S('We run your pages, so you can run your business.', 'আপনার পেজ আমরা চালাই, আপনি ব্যবসা চালান।'),
        pts: [S('Content plan, posts and reels', 'কনটেন্ট প্ল্যান, পোস্ট আর রিলস'), S('Replies and messages handled', 'কমেন্ট আর মেসেজের উত্তর আমরা দিই'), S('A short report every month', 'প্রতি মাসে ছোট একটা রিপোর্ট')] },
      evt: { n: S('Event management', 'ইভেন্ট ম্যানেজমেন্ট'), s: S('Events', 'ইভেন্ট'), tag: S('New', 'নতুন'),
        d: S('From the first idea to the last guest through the door.', 'প্রথম আইডিয়া থেকে শেষ অতিথি ঢোকা পর্যন্ত।'),
        pts: [S('Planning, vendors and schedule', 'প্ল্যানিং, ভেন্ডর আর সময়সূচি'), S('Ticketing with QR entry', 'QR এন্ট্রিসহ টিকিটিং'), S('A team on the day', 'অনুষ্ঠানের দিন আমাদের টিম')] }
    });
    const PV = {
      web: () => '<div class="pvx w"><div class="root"><div class="card3"><div class="tb2"><i></i><i></i><i></i><span class="url"><b>yourshop.com</b></span><span class="cart">' + S('Cart', 'কার্ট') + '<em>' + dg(1) + '</em></span></div>'
        + '<div class="hero"><div class="hl a"></div><div class="hl b"></div><span class="hbtn">' + S('Shop now', 'এখনই কিনুন') + '</span></div>'
        + '<div class="prods">' + [1, 2, 3].map((n) => '<div class="pr p' + n + '"><div class="im"></div><div class="ln"></div><div class="buy"><span class="a">' + S('Buy', 'কিনুন') + '</span>' + (n === 2 ? '<span class="b">' + S('Added ✓', 'যোগ হয়েছে ✓') + '</span>' : '') + '</div></div>').join('') + '</div>'
        + '<svg class="cur" viewBox="0 0 20 20" aria-hidden="true"><path d="M3 2l13 7-6 2-2 6z" fill="#F4F4F0" stroke="#0B0B0E" stroke-width="1.2" stroke-linejoin="round"/></svg>'
        + '<div class="toast">' + S('Order placed · bKash ✓', 'অর্ডার হয়েছে · বিকাশ ✓') + '</div></div></div></div>',
      soft: () => '<div class="pvx s"><div class="root"><div class="card3"><div class="dh"><span>' + S('Today', 'আজ') + '</span><span class="live"><i></i>' + S('Live', 'লাইভ') + '</span></div>'
        + '<div class="kp"><div><small>' + S('Orders', 'অর্ডার') + '</small><strong class="cnt o"></strong></div><div><small>' + S('Items sold', 'বিক্রি') + '</small><strong class="cnt q"></strong></div><div class="scan"><span class="bc"></span><u></u></div></div>'
        + '<div class="rr t1"><span>' + S('Monsoon Tee', 'মনসুন টি') + '</span><div class="tr"><i></i></div><b class="nn"><span class="x1">' + dg(18) + '</span><span class="x2">' + dg(17) + '</span></b></div>'
        + '<div class="rr t2"><span>' + S('Night Hoodie', 'নাইট হুডি') + '<em class="lowt">' + S('Low', 'কম') + '</em></span><div class="tr"><i></i></div><b class="nn"><span>' + dg(5) + '</span></b></div>'
        + '<div class="rr t3"><span>' + S('Block Hoodie', 'ব্লক হুডি') + '</span><div class="tr"><i></i></div><b class="nn"><span>' + dg(12) + '</span></b></div>'
        + '<div class="toast"><i></i>' + S('POS sale · Monsoon Tee ×1 · stock updated', 'POS বিক্রি · মনসুন টি ×১ · স্টক আপডেট') + '</div></div></div></div>',
      soc: () => '<div class="pvx so"><div class="root"><div class="feed"><div class="ph-h"><span class="av"></span><div><b>yourbrand</b><small>' + S('Dhaka · 12.4K followers', 'ঢাকা · ১২.৪ হাজার ফলোয়ার') + '</small></div></div>'
        + '<div class="gr3"><i></i><i></i><i></i><i></i><i><svg class="hrt" viewBox="0 0 24 24" aria-hidden="true"><path fill="currentColor" d="M12 21s-7-4.5-9.5-9A5.5 5.5 0 0 1 12 6a5.5 5.5 0 0 1 9.5 6c-2.5 4.5-9.5 9-9.5 9z"/></svg></i><i></i><i></i><i></i><i></i></div></div>'
        + '<div class="rt"><div class="stc"><div><small>' + S('Likes', 'লাইক') + '</small><strong class="cnt l"></strong></div><div><small>' + S('New followers', 'নতুন ফলোয়ার') + '</small><strong class="pl"><span class="cnt f"></span></strong></div></div>'
        + '<div class="chat"><div class="mb m1">' + S('Price koto?', 'দাম কত?') + '</div><div class="mb m2">' + S('Details sent ✓', 'বিস্তারিত পাঠানো হয়েছে ✓') + '</div><div class="typ"><i></i><i></i><i></i></div></div></div></div></div>',
      evt: () => '<div class="pvx ev"><div class="root"><div class="card3"><div class="tk2"><div class="m"><span class="tag" style="align-self:flex-start">' + S('Entry', 'এন্ট্রি') + '</span><b>' + S('Summer Night Live', 'সামার নাইট লাইভ') + '</b><small>' + S('Fri 8 PM · General', 'শুক্র রাত ৮টা · জেনারেল') + '</small></div><div class="q"><span class="qr"></span><u></u><span class="valid">' + S('✓ Valid', '✓ বৈধ') + '</span></div></div>'
        + '<div class="gt"><div class="r"><small>' + S('Checked in', 'চেক-ইন') + '</small><strong class="cnt g"></strong><span>/ ' + dg(300) + '</span></div><div class="pb"><i></i></div></div>'
        + '<div class="rw e1"><i>' + S('R', 'র') + '</i>' + S('Rahim · General', 'রহিম · জেনারেল') + '<span>' + S('8:02 PM', 'রাত ৮:০২') + '</span></div>'
        + '<div class="rw e2"><i>' + S('N', 'ন') + '</i>' + S('Nusrat · VIP', 'নুসরাত · ভিআইপি') + '<span>' + S('8:03 PM', 'রাত ৮:০৩') + '</span></div>'
        + '<div class="rw e3"><i>' + S('T', 'ত') + '</i>' + S('Tanvir · General', 'তানভীর · জেনারেল') + '<span>' + S('8:03 PM', 'রাত ৮:০৩') + '</span></div></div></div></div>'
    };
    const ladder = () => '<div class="ladder"><b class="l">' + S('Website', 'ওয়েবসাইট') + '</b><s></s><b>' + S('Online store', 'অনলাইন স্টোর') + '</b><s></s><b>' + S('Business system', 'বিজনেস সিস্টেম') + '</b></div>';
    const fit = () => {
      const v = sh.querySelector('.v'), h = sh.querySelector('.pvh'), p = sh.querySelector('.pvx');
      if (!v || !h || !p) return;
      const cs = getComputedStyle(v), avail = v.clientWidth - parseFloat(cs.paddingLeft) - parseFloat(cs.paddingRight);
      if (avail <= 0) return;
      const k = Math.max(0.5, Math.min(1, avail / 380));
      h.style.width = (380 * k) + 'px'; h.style.height = (300 * k) + 'px'; p.style.scale = String(k);
    };
    const render = (focusTab) => {
      const all = SV(), k = KEYS[tab], x = all[k];
      sh.innerHTML = '<style>' + CSS + '</style><div class="root' + (bn ? ' bn' : '') + '">'
        + '<div class="tabs" role="tablist">' + KEYS.map((t, j) => '<button class="chip' + (j === tab ? ' on' : '') + (j === tab && auto ? ' act' : '') + '" type="button" role="tab" id="tb' + j + '" aria-selected="' + (j === tab) + '" aria-controls="pn" tabindex="' + (j === tab ? 0 : -1) + '" data-a="tab" data-v="' + j + '">' + svg(t) + all[t].s + '</button>').join('') + '</div>'
        + '<div class="pnl" id="pn" role="tabpanel" aria-labelledby="tb' + tab + '"><div class="a">' + (x.tag ? '<span class="tag">' + x.tag + '</span>' : '') + '<h3>' + x.n + '</h3><p>' + x.d + '</p>'
        + '<ul>' + x.pts.map((p) => '<li><b>✓</b>' + p + '</li>').join('') + '</ul>' + (k === 'web' ? ladder() : '')
        + '<button class="btn" type="button" data-a="ask"><span class="t"><i>' + S('Ask about this', 'এ বিষয়ে জানুন') + ' <b class="ar">→</b></i><i>' + S('Get a quote', 'কোটেশন নিন') + ' <b class="ar">→</b></i></span></button></div>'
        + '<div class="v"><div class="pvh">' + PV[k]() + '</div></div></div></div>';
      fit();
      if (focusTab) { const c = sh.querySelector('.chip.on'); if (c) c.focus({ preventScroll: true }); }
    };
    sh.addEventListener('click', (e) => {
      const t = e.target.closest && e.target.closest('[data-a]');
      if (!t) return;
      const a = t.getAttribute('data-a');
      if (a === 'tab') { const n = +t.getAttribute('data-v'); if (n === tab && !auto) return; tab = n; auto = false; render(e.detail === 0); }
      else if (a === 'ask') { if (ask) ask(tab); }
    });
    sh.addEventListener('keydown', (e) => {
      if (!e.target.closest || !e.target.closest('.tabs')) return;
      const d = e.key === 'ArrowRight' ? 1 : e.key === 'ArrowLeft' ? -1 : 0;
      if (!d) return;
      e.preventDefault(); tab = (tab + d + KEYS.length) % KEYS.length; auto = false; render(true);
    });
    sh.addEventListener('animationend', (e) => {
      if (e.animationName === 'tabp' && auto) { tab = (tab + 1) % KEYS.length; render(false); }
    });
    render(false);
    if (window.ResizeObserver) { ro = new ResizeObserver(() => fit()); ro.observe(host); }
    io = new IntersectionObserver((es) => es.forEach((e) => {
      if (e.intersectionRatio === 0) { host.classList.add('off'); wasOut = true; return; }
      host.classList.remove('off');
      if (e.intersectionRatio >= 0.2 && wasOut) { wasOut = false; render(false); }
    }), { threshold: [0, 0.2] });
    io.observe(host);
    try { document.fonts && document.fonts.ready.then(fit); } catch (e) {}
    return {
      get bn() { return bn; },
      setLang(b) { bn = !!b; render(false); },
      destroy() { if (io) io.disconnect(); if (ro) ro.disconnect(); sh.innerHTML = ''; }
    };
  }
'''

# new heading text (rendered by the page template, outside the island)
LT_NEW = ("lvEyebrow: L('WHAT WE DO', 'আমরা যা করি'), lvTitleA: L('One studio.', 'একটাই স্টুডিও।'), lvTitleB: L('Whatever you need to grow.', 'বড় হতে যা দরকার, সবই।'), "
          "lvSub: L('Websites, software, social media and events, from one team in Dhaka. Start small and add only what your business is ready for.', "
          "'ওয়েবসাইট, সফটওয়্যার, সোশ্যাল মিডিয়া আর ইভেন্ট, ঢাকার একই টিম থেকে। ছোট থেকে শুরু করুন, ব্যবসা যতটুকু প্রস্তুত ততটুকুই যোগ করুন।'), ")

def patch(name, phone):
    s = open(OUT + name).read(); assert MARK not in s, name
    i = s.index('<section id="services"'); j = s.index('</section>', i)
    sec = s[i:j]
    if phone:
        a = sec.index('<div role="radiogroup" aria-label="{{t.lvEyebrow}}"')
        host = '<div id="svHost"></div>\n  '
    else:
        a = sec.index('<div aria-hidden="true" style="position: relative; margin: 64px 16.66% 0')
        host = '<div id="svHost" style="margin-top: 56px"></div>\n  '
    s = s[:i] + sec[:a] + host + s[j:]
    # heading strings
    m = re.search(r"lvEyebrow: L\('WHAT WE BUILD'.*?lvCta: ", s, re.S); assert m, 'lt strings'
    s = s.replace(m.group(0), LT_NEW + 'lvCta: ', 1)
    # island code
    s = s.replace('class Component extends DCLogic {\n', 'class Component extends DCLogic {\n' + JS.replace('__CSS__', json.dumps(CSS.strip(), ensure_ascii=False)), 1)
    assert s.count('this.sfSync(bn);') == 1
    s = s.replace('this.sfSync(bn);', 'this.sfSync(bn); this.svSync(bn);', 1)
    assert '{{' not in JS and '${' not in JS and '{{' not in CSS and '${' not in CSS
    open(OUT + name, 'w').write(s); print(name, len(s))

patch('Main.dc.html', False)
patch('HomePhone.dc.html', True)
