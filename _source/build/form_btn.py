# Buttons + form (10 Dec 2026).  Runs after biz_slim, before build.
#  - Invert button style (B4) with "Action" hover wording on every call-to-action, in English and Bangla
#  - the old "free mockup" form section becomes a short section + a slide-up sheet (a centred card on desktop)
#  - every "#mockup" link (hero, services cards...) now opens that sheet
# Patches Main.dc.html (desktop) and HomePhone.dc.html (phone) in place. Run once per chain run (hero_live regenerates both).
import re
OUT = '/home/claude/webbo-canvas/project/'
MARK = '/* ===== wb: buttons + form ===== */'

COMMON_CSS = r'''
/* ===== wb: buttons + form ===== */
html.fm-lock{overflow:hidden}
.wz-b{position:relative;overflow:hidden;isolation:isolate;-webkit-tap-highlight-color:transparent;background:transparent !important;transition:box-shadow .35s,color .3s,border-color .3s,scale .3s cubic-bezier(.3,1.6,.5,1)}
.wz-b:before{content:"";position:absolute;inset:0;z-index:-1;border-radius:inherit;background:var(--wf,#C8FF3D);transition:transform .45s cubic-bezier(.7,0,.2,1)}
.wz-b:hover,.wz-b:focus-visible{color:var(--wh,#C8FF3D) !important;box-shadow:inset 0 0 0 2px var(--wh,#C8FF3D) !important;border-color:transparent !important}
.wz-b:hover:before,.wz-b:focus-visible:before{transform:scale(0)}
.wz-b:active{scale:.95;transition-duration:.12s}
.wz-g:hover,.wz-g:focus-visible{background:rgba(200,255,61,.1) !important}
.wz-t{display:inline-grid;overflow:hidden;line-height:1.35;vertical-align:middle}
.wz-t>i{grid-area:1/1;display:inline-flex;align-items:center;justify-content:center;gap:8px;font-style:normal;white-space:nowrap;transition:transform .45s cubic-bezier(.7,0,.2,1),opacity .35s}
.wz-t>i+i{transform:translateY(120%);opacity:0}
.wz-b:hover .wz-t>i:first-child,.wz-b:focus-visible .wz-t>i:first-child,.wz-b:active .wz-t>i:first-child{transform:translateY(-120%);opacity:0}
.wz-b:hover .wz-t>i+i,.wz-b:focus-visible .wz-t>i+i,.wz-b:active .wz-t>i+i{transform:none;opacity:1}
.wz-ar{display:inline-block;font-weight:600;transition:transform .4s cubic-bezier(.3,1.4,.5,1)}.wz-b:hover .wz-ar{transform:translateX(4px)}
.wz-rp{position:absolute;border-radius:50%;background:rgba(200,255,61,.45);transform:scale(0);animation:wz-rpl .65s ease-out forwards;pointer-events:none;z-index:3}
@keyframes wz-rpl{to{transform:scale(1);opacity:0}}
.wz-nl{position:relative}.wz-nl:after{content:"";position:absolute;left:var(--nlp,0);right:var(--nlp,0);bottom:var(--nlb,2px);height:1.5px;background:#C8FF3D;transform:scaleX(0);transform-origin:right;transition:transform .4s cubic-bezier(.7,0,.2,1)}
.wz-nl:hover:after,.wz-nl:focus-visible:after{transform:scaleX(1);transform-origin:left}.wz-nl:hover{color:#F4F4F0 !important}
.wz-ui{transition:scale .3s cubic-bezier(.3,1.6,.5,1),background .3s,border-color .3s,color .3s}
.wz-ui:active{scale:.92}
.wz-c:hover,.wz-c:focus-visible{border-color:#C8FF3D !important;color:#C8FF3D !important}
.wz-tx:hover{color:#F4F4F0 !important}
.wz-fq:hover{color:#C8FF3D !important}
.wz-wh:hover{background:#C8FF3D !important}
.wk-go:active,.wafab:active{scale:.92}
@media (prefers-reduced-motion: reduce){.wz-b,.wz-b:before,.wz-t>i,.wz-ui{transition:none}.wz-rp{display:none}}

.wk-go:hover{color:#0B0B0E}
.hh-cta{background:#0B0B0E !important}
/* ----- scroll reveal for every section (pure CSS, scroll-driven; browsers without support just show everything) ----- */
@supports (animation-timeline: view()){
@media (prefers-reduced-motion: no-preference){
@keyframes sr-up{from{opacity:0;translate:0 38px;filter:blur(6px)}to{opacity:1;translate:0 0;filter:blur(0)}}
@keyframes sr-h{from{opacity:0;translate:0 64px;filter:blur(10px);letter-spacing:-.02em}to{opacity:1;translate:0 0;filter:blur(0);letter-spacing:-.04em}}
section:not(#top):not(#mockup):not(#biz):not(#work) > :not(h2){animation:sr-up both cubic-bezier(.16,1,.3,1);animation-timeline:view();animation-range:entry 0% entry 45%}
section:not(#top):not(#mockup):not(#biz) h2:not(.sr-hw){animation:sr-h both cubic-bezier(.16,1,.3,1);animation-timeline:view();animation-range:entry 0% entry 55%}
}}

.sr-w{display:inline-block;margin-right:.25em}.sr-w:last-child{margin-right:0}.sr-em{font-style:normal;color:#C8FF3D}
@supports (animation-timeline: view()){
@media (prefers-reduced-motion: no-preference){
@keyframes sr-w{from{opacity:0;translate:0 .7em;filter:blur(10px)}to{opacity:1;translate:0 0;filter:blur(0)}}
.sr-hw .sr-w{animation:sr-w both cubic-bezier(.16,1,.3,1);animation-timeline:view();animation-range:entry calc(var(--i) * 4%) entry calc(38% + var(--i) * 4%)}
}}
html.sr-fb .sr-hw .sr-w,html.sr-fb section:not(#top):not(#mockup):not(#biz):not(#work) > :not(h2){opacity:0}
/* ----- form section ----- */
html.fm-js:not(.fm-in) .fm-up{opacity:0;transform:translateY(18px)}
html.fm-in .fm-up{animation:fm-rise .8s cubic-bezier(.16,1,.3,1) both;animation-delay:var(--d,0s)}
.fm-wd{display:inline-block;overflow:hidden;vertical-align:top;padding-bottom:.14em;margin-bottom:-.14em;margin-right:.26em}.fm-wd>span{display:inline-block}
html.fm-js:not(.fm-in) .fm-sec .fm-wd>span{transform:translateY(118%)}
html.fm-in .fm-sec .fm-wd>span{animation:fm-wd .95s cubic-bezier(.16,1,.3,1) both}
@keyframes fm-wd{from{transform:translateY(118%)}to{transform:none}}
@keyframes fm-rise{from{opacity:0;transform:translateY(16px)}to{opacity:1;transform:none}}
.fm-card{border-radius:28px;border:1px solid #26262D;background:radial-gradient(60% 80% at 50% 0%,rgba(125,165,40,.22),rgba(125,165,40,0) 70%),#111116;display:flex;flex-direction:column;align-items:center;text-align:center;overflow:hidden}
.fm-eb{font-weight:600;letter-spacing:.16em;color:#8A8A93}
.fm-h{margin:0;font-family:'Space Grotesk','Hind Siliguri',sans-serif;font-weight:700;letter-spacing:-.04em}
.fm-sub{margin:0;color:#B4B4BC}
.fm-or{color:#8A8A93}.fm-or a{color:#F4F4F0;font-weight:600;text-decoration:none}
.fm-open{display:inline-flex;align-items:center;justify-content:center;border:0;border-radius:999px;color:#0B0B0E;font-family:Inter,'Hind Siliguri',sans-serif;font-weight:600;cursor:pointer}
/* ----- sheet ----- */
.fm-ov{position:fixed;inset:0;z-index:200;display:flex;align-items:flex-end;justify-content:center;background:rgba(5,5,7,.7);-webkit-backdrop-filter:blur(5px);backdrop-filter:blur(5px);animation:fm-fi .3s ease both}
.fm-ov.out{animation:fm-fo .27s ease forwards}.fm-ov.out .fm-sheet{animation:fm-sd .27s cubic-bezier(.5,0,.8,.4) forwards}
@keyframes fm-fi{from{opacity:0}}@keyframes fm-fo{to{opacity:0}}
@keyframes fm-su{from{transform:translateY(70%);opacity:0}}@keyframes fm-sd{to{transform:translateY(70%);opacity:0}}
@keyframes fm-sc{from{transform:scale(.93) translateY(18px);opacity:0}}@keyframes fm-sk{to{transform:scale(.95) translateY(10px);opacity:0}}
.fm-sheet{position:relative;width:100%;max-width:560px;max-height:92vh;max-height:92dvh;overflow:auto;outline:none;box-sizing:border-box;padding:14px 22px calc(26px + env(safe-area-inset-bottom));border-radius:28px 28px 0 0;background:#131318;border:1px solid #2A2A33;border-bottom:0;box-shadow:0 -20px 80px rgba(0,0,0,.6);display:flex;flex-direction:column;gap:14px;animation:fm-su .55s cubic-bezier(.16,1,.3,1) both}
.fm-grab{width:44px;height:5px;border-radius:3px;background:#3A3A44;align-self:center;flex:none}
.fm-x{position:absolute;right:14px;top:14px;width:40px;height:40px;border-radius:50%;border:0;background:#22222A;color:#F4F4F0;cursor:pointer;font-size:15px;display:flex;align-items:center;justify-content:center;transition:scale .3s cubic-bezier(.3,1.6,.5,1),background .2s,rotate .35s cubic-bezier(.3,1.6,.5,1)}
.fm-x:hover{background:#33333D;rotate:90deg}.fm-x:active{scale:.88}
.fm-sh-t{margin:4px 44px 0 0;font-family:'Space Grotesk','Hind Siliguri',sans-serif;font-size:28px;font-weight:700;letter-spacing:-.035em;line-height:1.1}
.fm-sh-s{margin:0;font-size:15px;line-height:1.55;color:#9A9AA3}
.fm-sheet .fm-wd>span{animation:fm-wd .8s cubic-bezier(.16,1,.3,1) both}
.fm-r{animation:fm-rise .6s cubic-bezier(.16,1,.3,1) both;animation-delay:calc(.16s + var(--i,0) * .06s)}
.fm-chips{display:flex;flex-wrap:wrap;gap:8px}
.fm-chip{position:relative;display:inline-flex;align-items:center;min-height:46px;padding:0 18px;border-radius:999px;border:1.5px solid #2A2A33;background:transparent;color:#F4F4F0;font:600 15px Inter,'Hind Siliguri',sans-serif;cursor:pointer;-webkit-tap-highlight-color:transparent;transition:transform .25s cubic-bezier(.3,1.6,.5,1),border-color .25s,background .25s,color .25s}
.fm-chip .fm-ck{display:inline-block;width:0;overflow:hidden;opacity:0;font-style:normal;transition:width .25s,margin .25s,opacity .25s}
.fm-chip:hover{border-color:#6A6A76;transform:translateY(-2px)}.fm-chip:active{transform:scale(.93)}
.fm-chip.on{background:#F4F4F0;color:#0B0B0E;border-color:#F4F4F0;animation:fm-pop .4s cubic-bezier(.3,1.6,.5,1)}.fm-chip.on .fm-ck{width:14px;margin-right:7px;opacity:1}
@keyframes fm-pop{40%{transform:scale(1.1)}}
.fm-ff{position:relative;text-align:left}
.fm-ff input{width:100%;box-sizing:border-box;height:60px;padding:24px 16px 6px;border-radius:14px;background:#0E0E12;border:1.5px solid #2A2A33;color:#F4F4F0;font:16px Inter,'Hind Siliguri',sans-serif;transition:border-color .25s,box-shadow .25s}
.fm-ff label{position:absolute;left:17px;top:19px;color:#8A8A93;font:400 16px Inter,'Hind Siliguri',sans-serif;transition:all .2s cubic-bezier(.3,1,.4,1);pointer-events:none}
.fm-ff input:focus{outline:none;border-color:#C8FF3D;box-shadow:0 0 0 4px rgba(200,255,61,.14)}
.fm-ff input:focus+label,.fm-ff input:not(:placeholder-shown)+label{top:9px;font-size:11px;letter-spacing:.1em;text-transform:uppercase;color:#C8FF3D;font-weight:600}
.fm-ff .fm-em{display:none;margin:6px 4px 0;font-size:13px;color:#FF8A7A}
.fm-ff.bad input{border-color:#FF8A7A}.fm-ff.bad .fm-em{display:block;animation:fm-rise .3s both}.fm-ff.bad{animation:fm-shk .4s}
@keyframes fm-shk{0%,100%{transform:none}20%{transform:translateX(-9px)}40%{transform:translateX(8px)}60%{transform:translateX(-5px)}80%{transform:translateX(3px)}}
.fm-send{width:100%;display:inline-flex;align-items:center;justify-content:center;min-height:58px;border:0;border-radius:999px;color:#0B0B0E;font:600 16px Inter,'Hind Siliguri',sans-serif;cursor:pointer;margin-top:4px}
.fm-send .fm-spn,.fm-send .fm-ok{position:absolute;left:50%;top:50%;opacity:0;pointer-events:none}
.fm-send .fm-spn{width:22px;height:22px;margin:-11px;border-radius:50%;border:3px solid rgba(200,255,61,.25);border-top-color:#C8FF3D}
.fm-send .fm-ok{display:flex;gap:8px;align-items:center;white-space:nowrap;transform:translate(-50%,-30%)}
.fm-send .fm-ok svg path{stroke-dasharray:24;stroke-dashoffset:24}
.fm-send[data-state=load] .wz-t,.fm-send[data-state=done] .wz-t{opacity:0;transform:translateY(-12px)}
.fm-send[data-state=load] .fm-spn{opacity:1;animation:fm-spin .7s linear infinite}
.fm-send[data-state=done] .fm-ok{opacity:1;transform:translate(-50%,-50%);transition:all .4s cubic-bezier(.3,1.4,.5,1)}
.fm-send[data-state=done] .fm-ok svg path{animation:fm-draw .4s .1s forwards ease-out}
.wz-b.fm-send[data-state=load],.wz-b.fm-send[data-state=done]{pointer-events:none}
.wz-b.fm-send[data-state=done]{color:#0B0B0E !important;box-shadow:none !important}.wz-b.fm-send[data-state=done]:before{transform:none;background:#F4F4F0}
@keyframes fm-spin{to{transform:rotate(360deg)}}@keyframes fm-draw{to{stroke-dashoffset:0}}
.fm-note{font-size:13px;color:#8A8A93;text-align:center}
.fm-done{display:flex;flex-direction:column;align-items:center;gap:14px;text-align:center;padding:30px 0 8px}
.fm-tick{position:relative;width:76px;height:76px}.fm-tick>span{position:absolute;inset:0;border-radius:50%;background:#C8FF3D}.fm-tick .fm-tk2{display:flex;align-items:center;justify-content:center;color:#0B0B0E;font-size:34px;font-weight:700;animation:fm-pop .6s cubic-bezier(.3,1.6,.5,1) both}
.fm-done b{font-family:'Space Grotesk','Hind Siliguri',sans-serif;font-size:28px}.fm-done p{margin:0;max-width:340px;font-size:15px;line-height:1.55;color:#B4B4BC}
.fm-again{display:inline-flex;align-items:center;justify-content:center;min-height:50px;padding:0 28px;border-radius:999px;border:1px solid #3A3A44;color:#F4F4F0;font:600 15px Inter,'Hind Siliguri',sans-serif;cursor:pointer;margin-top:6px}
@media (prefers-reduced-motion: reduce){html.fm-js:not(.fm-in) .fm-up,html.fm-js:not(.fm-in) .fm-sec .fm-wd>span{opacity:1;transform:none}html.fm-in .fm-up,html.fm-in .fm-sec .fm-wd>span,.fm-r,.fm-sheet,.fm-ov{animation:none}}
'''

DESK_CSS = r'''
@media (min-width:768px){
.fm-card{padding:104px 56px;gap:24px}
.fm-eb{font-size:13px}.fm-h{font-size:68px;line-height:1.03;max-width:900px}.fm-sub{font-size:18px;line-height:1.6;max-width:580px}
.fm-open{min-height:62px;padding:0 36px;font-size:17px;margin-top:6px}.fm-or{font-size:14px}
@media (min-width:768px){.fm-ov{align-items:center}.fm-sheet{border-radius:28px;border-bottom:1px solid #2A2A33;padding:38px 38px 34px;animation-name:fm-sc}.fm-ov.out .fm-sheet{animation-name:fm-sk}.fm-grab{display:none}.fm-sh-t{font-size:32px}}
}
'''
PHONE_CSS = r'''
.fm-card{padding:48px 22px 44px;gap:18px}
.fm-eb{font-size:11px}.fm-h{font-size:34px;line-height:1.08}.fm-sub{font-size:15px;line-height:1.6}
.fm-open{width:100%;min-height:58px;padding:0 24px;font-size:16px;margin-top:4px}.fm-or{font-size:13px}
'''

# ---- markup ------------------------------------------------------------------------------------
WA = '<svg aria-hidden="true" width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"><path d="M3 21l1.65-3.8a9 9 0 1 1 3.4 2.9L3 21"></path></svg>'
CHECK = '<svg aria-hidden="true" width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="3" stroke-linecap="round" stroke-linejoin="round"><path d="M5 12.5l4.5 4.5L19 7"></path></svg>'

def section(phone):
    pad = 'padding: 60px 18px 40px' if phone else 'max-width: 1440px; margin: 0 auto; padding: 40px 56px 120px; box-sizing: border-box'
    return '''<section id="mockup" class="fm-sec" style="%s">
    <div class="fm-card">
      <span class="fm-up fm-eb" style="--d: .05s">{{fm.eyebrow}}</span>
      <h2 class="fm-h" aria-label="{{fm.title}}"><sc-for list="{{ fm.words }}" as="w" hint-placeholder-count="4"><span class="fm-wd" aria-hidden="true"><span style="animation-delay: {{w.d}}">{{w.w}}</span></span></sc-for></h2>
      <p class="fm-up fm-sub" style="--d: .55s">{{fm.sub}}</p>
      <div class="fm-up" style="--d: .7s; %s"><button type="button" class="wz-b fm-open" onClick="{{ fm.open }}" style="--wf: #C8FF3D%s"><span class="wz-t"><i>{{fm.openA}} <b class="wz-ar">→</b></i><i>{{fm.hStart}} <b class="wz-ar">→</b></i></span></button></div>
      <span class="fm-up fm-or" style="--d: .85s">{{fm.or}} <a class="wz-nl" href="https://wa.me/8801998076384">+880 1998-076384</a></span>
    </div>
  </section>''' % (pad, 'width: 100%' if phone else '', '')

def sheet():
    return '''
  <sc-if value="{{ fm.show }}" hint-placeholder-val="{{ false }}">
  <div class="fm-ov {{fm.out}}" onClick="{{ fm.close }}">
    <div class="fm-sheet" role="dialog" aria-modal="true" aria-labelledby="fm-t" tabindex="-1" onClick="{{ fm.stop }}">
      <span class="fm-grab" aria-hidden="true"></span>
      <button type="button" class="fm-x" aria-label="{{fm.closeL}}" onClick="{{ fm.close }}">✕</button>
      <sc-if value="{{ fm.form }}" hint-placeholder-val="{{ true }}">
      <h3 id="fm-t" class="fm-sh-t" aria-label="{{fm.sheetT}}"><sc-for list="{{ fm.sw }}" as="w" hint-placeholder-count="4"><span class="fm-wd" aria-hidden="true"><span style="animation-delay: {{w.d}}">{{w.w}}</span></span></sc-for></h3>
      <p class="fm-sh-s fm-r" style="--i: 1">{{fm.sheetS}}</p>
      <form onSubmit="{{ fm.submit }}" novalidate style="display: flex; flex-direction: column; gap: 14px">
        <div class="fm-chips fm-r" style="--i: 2" role="group" aria-label="{{fm.chipsL}}"><sc-for list="{{ fm.chips }}" as="c" hint-placeholder-count="4"><button type="button" class="fm-chip {{c.cls}}" aria-pressed="{{c.on}}" onClick="{{c.pick}}"><i class="fm-ck">✓</i>{{c.label}}</button></sc-for></div>
        <div class="fm-ff fm-r" style="--i: 3"><input id="fm-name" class="inp" type="text" autocomplete="name" onInput="{{ fm.setName }}" placeholder=" "><label for="fm-name">{{fm.fName}}</label></div>
        <div class="fm-ff fm-r {{fm.waBad}}" style="--i: 4"><input id="fm-wa" class="inp" type="tel" inputmode="tel" autocomplete="tel" onInput="{{ fm.setWa }}" placeholder=" "><label for="fm-wa">{{fm.fWa}}</label><small class="fm-em" role="alert">{{fm.eWa}}</small></div>
        <button type="submit" class="wz-b fm-send fm-r" data-state="{{fm.btn}}" style="--wf: #C8FF3D; --i: 5"><span class="wz-t"><i>{{fm.send}} <b class="wz-ar">→</b></i><i>{{fm.hGo}} <b class="wz-ar">→</b></i></span><span class="fm-spn" aria-hidden="true"></span><span class="fm-ok">''' + CHECK + '''{{fm.opening}}</span></button>
        <span class="fm-note fm-r" style="--i: 6">{{fm.note}}</span>
      </form>
      </sc-if>
      <sc-if value="{{ fm.sent }}" hint-placeholder-val="{{ false }}">
      <div class="fm-done" role="status"><span class="fm-tick"><span class="ping" aria-hidden="true"></span><span class="fm-tk2">✓</span></span><b class="fm-r" style="--i: 1">{{fm.sentT}}</b><p class="fm-r" style="--i: 2">{{fm.sentS}}</p><button type="button" class="wz-b wz-g fm-again fm-r" onClick="{{ fm.close }}" style="--wf: transparent; --i: 3">{{fm.done}}</button></div>
      </sc-if>
    </div>
  </div>
  </sc-if>
'''

JS = r'''
  srVals(R, br) {
    const mk = (parts) => { let i = 0; const w = []; parts.forEach((p) => String(p[0] || '').split(/\s+/).filter(Boolean).forEach((x, j) => w.push({ w: x, c: p[1] || '', i: i++, br: !!(p[2] && j === 0) }))); return { words: w, label: parts.map((p) => p[0]).join(' ') }; };
    const t = R.t || {}, wk = R.wk || {};
    return { wk: mk([[wk.titleA], [wk.titleB, 'sr-em']]), lv: mk([[t.lvTitleA], [t.lvTitleB, 'chrome', br]]), sf: mk([[t.sfTitleA], [t.sfTitleB, 'chrome']]), pr: mk([[t.procTitle]]), fq: mk([[t.faqTitle]]) };
  }
  fmVals(L) {
    const st = this.state, sel = st.fsel || {}, E = st.errs || {};
    const CH = [L('Website', 'ওয়েবসাইট'), L('Software', 'সফটওয়্যার'), L('Social media', 'সোশ্যাল মিডিয়া'), L('Events', 'ইভেন্ট')];
    const title = L('Tell us what you need.', 'আপনার দরকারটা বলুন।'), sheetT = L('Tell us what you need', 'আপনার দরকারটা বলুন');
    const words = (s, a, b) => s.split(' ').map((w, i) => ({ w, d: (a + i * b).toFixed(2) + 's' }));
    return {
      eyebrow: L('FREE, NO COMMITMENT', 'ফ্রি, কোনো বাধ্যবাধকতা নেই'),
      title, words: words(title, .1, .08), sw: words(sheetT, .12, .07), sheetT,
      sub: L('Websites, software, social media or events. Tell us in a few taps and we’ll message you on WhatsApp.', 'ওয়েবসাইট, সফটওয়্যার, সোশ্যাল মিডিয়া বা ইভেন্ট। কয়েকটা ট্যাপে জানান, আমরা হোয়াটসঅ্যাপে মেসেজ দেব।'),
      openA: L('Tell us what you need', 'আপনার দরকারটা বলুন'), hStart: L('Start your project', 'প্রজেক্ট শুরু করুন'),
      hMsg: L('Message us', 'মেসেজ দিন'), hGet: L('Get a quote', 'কোটেশন নিন'), hGo: L('Let’s go', 'চলুন শুরু করি'),
      or: L('Or message us on WhatsApp:', 'অথবা হোয়াটসঅ্যাপে মেসেজ দিন:'),
      sheetS: L('Tap what you need and leave your number. We’ll reply on WhatsApp.', 'কী দরকার বেছে নিন আর নম্বর দিন। আমরা হোয়াটসঅ্যাপে উত্তর দেব।'),
      chipsL: L('What do you need?', 'কী দরকার?'), closeL: L('Close', 'বন্ধ করুন'),
      chips: CH.map((label, i) => ({ label, on: sel[i] ? 'true' : 'false', cls: sel[i] ? 'on' : '', pick: () => { const n = Object.assign({}, this.state.fsel || {}); if (n[i]) delete n[i]; else n[i] = 1; this.setState({ fsel: n }); } })),
      fName: L('Name (optional)', 'নাম (ঐচ্ছিক)'), fWa: L('WhatsApp number', 'হোয়াটসঅ্যাপ নম্বর'), eWa: L('Enter your 11-digit number', 'আপনার ১১ ডিজিটের নম্বর লিখুন'),
      send: L('Send on WhatsApp', 'হোয়াটসঅ্যাপে পাঠান'), opening: L('Opening WhatsApp', 'হোয়াটসঅ্যাপ খুলছে'),
      note: L('Opens WhatsApp. No spam, no commitment.', 'হোয়াটসঅ্যাপ খুলবে। কোনো স্প্যাম নেই, কোনো বাধ্যবাধকতা নেই।'),
      sentT: L('Almost there!', 'প্রায় হয়ে গেছে!'), sentS: L('WhatsApp opened with your details filled in. Press send there and we’ll reply.', 'আপনার তথ্যসহ হোয়াটসঅ্যাপ খুলেছে। সেখানে সেন্ড চাপুন, আমরা উত্তর দেব।'), done: L('Done', 'ঠিক আছে'),
      show: !!st.fOpen, out: st.fOut ? 'out' : '', form: !st.fSent, sent: !!st.fSent, btn: st.fBtn || '', waBad: E.wa ? 'bad' : '',
      open: () => this.fmOpen(), close: () => this.fmClose(), stop: (e) => { try { e.stopPropagation(); } catch (x) {} },
      setName: (e) => { this.vals.name = e.target.value; },
      setWa: (e) => { this.vals.wa = e.target.value; if (this.state.errs && this.state.errs.wa) this.setState({ errs: {} }); },
      submit: (e) => this.fmSubmit(e)
    };
  }
  fmOpen() {
    if (this.state.fOpen) return;
    try { this.fmPrev = document.activeElement; document.documentElement.classList.add('fm-lock'); } catch (e) {}
    this.vals = { name: '', wa: '' };
    this.setState({ fOpen: true, fOut: false, fSent: false, fBtn: '', fsel: {}, errs: {} });
    setTimeout(() => { try { const sh = document.querySelector('.fm-sheet'); if (sh) sh.focus({ preventScroll: true }); } catch (e) {} }, 60);
  }
  fmClose() {
    if (!this.state.fOpen || this.state.fOut) return;
    this.setState({ fOut: true });
    setTimeout(() => {
      this.setState({ fOpen: false, fOut: false, fSent: false, fBtn: '' });
      try { document.documentElement.classList.remove('fm-lock'); if (this.fmPrev && this.fmPrev.focus) this.fmPrev.focus({ preventScroll: true }); } catch (e) {}
    }, 280);
  }
  fmSubmit(e) {
    try { e.preventDefault(); } catch (x) {}
    if (this.state.fBtn) return;
    const wa = (this.vals.wa || '').replace(/\D/g, '');
    if (wa.length < 11) { this.setState({ errs: { wa: 1 } }); try { const w = document.getElementById('fm-wa'); if (w) w.focus(); } catch (x) {} return; }
    const EN = ['Website', 'Software', 'Social media', 'Events'], sel = this.state.fsel || {};
    const need = EN.filter((x, i) => sel[i]).join(', '), nm = (this.vals.name || '').trim();
    const msg = 'Hi Webbo! I would like to talk about a project.' + (need ? '\nNeed: ' + need : '') + (nm ? '\nName: ' + nm : '') + '\nWhatsApp: ' + this.vals.wa.trim();
    try { window.open('https://wa.me/8801998076384?text=' + encodeURIComponent(msg), '_blank', 'noopener'); } catch (x) {}
    this.setState({ fBtn: 'load', errs: {} });
    setTimeout(() => this.setState({ fBtn: 'done' }), 750);
    setTimeout(() => this.setState({ fSent: true, fBtn: '' }), 1750);
  }
  fmMount() {
    const root = document.documentElement;
    try { root.classList.add('fm-js'); } catch (e) {}
    this.fmKey = (ev) => {
      if (!this.state.fOpen) return;
      if (ev.key === 'Escape') { this.fmClose(); return; }
      if (ev.key !== 'Tab') return;
      const sh = document.querySelector('.fm-sheet'); if (!sh) return;
      const f = Array.prototype.slice.call(sh.querySelectorAll('button,input,a[href]')).filter((x) => !x.disabled && x.offsetParent !== null);
      if (!f.length) return;
      const first = f[0], last = f[f.length - 1], cur = document.activeElement;
      if (ev.shiftKey && (cur === first || cur === sh)) { ev.preventDefault(); last.focus(); }
      else if (!ev.shiftKey && cur === last) { ev.preventDefault(); first.focus(); }
    };
    document.addEventListener('keydown', this.fmKey);
    this.fmRp = (ev) => {
      const b = ev.target && ev.target.closest ? ev.target.closest('.wz-b,.hh-bx') : null;
      if (!b || (ev.button && ev.button > 0)) return;
      try {
        const r = b.getBoundingClientRect(), sc = r.width / (b.offsetWidth || r.width) || 1, d = Math.max(b.offsetWidth, b.offsetHeight) * 2.4;
        const x = ((ev.clientX || 0) - r.left) / sc, y = ((ev.clientY || 0) - r.top) / sc, el = document.createElement('span');
        el.className = 'wz-rp'; el.style.cssText = 'left:' + x + 'px;top:' + y + 'px;width:' + d + 'px;height:' + d + 'px;margin:' + (-d / 2) + 'px';
        b.appendChild(el); setTimeout(() => { try { el.remove(); } catch (z) {} }, 700);
      } catch (e) {}
    };
    document.addEventListener('pointerdown', this.fmRp);
    this.srFb(root);
    const show = () => { try { root.classList.add('fm-in'); } catch (e) {} };
    try {
      const sec = document.getElementById('mockup');
      if (sec && 'IntersectionObserver' in window) { this.fmIO = new IntersectionObserver((es) => { if (es.some((x) => x.isIntersecting)) { show(); this.fmIO.disconnect(); } }, { threshold: 0.2 }); this.fmIO.observe(sec); } else show();
    } catch (e) { show(); }
  }

  srFb(root) {
    try { if (window.CSS && CSS.supports && CSS.supports('animation-timeline', 'view()')) return; } catch (e) {}
    if (!window.IntersectionObserver || !Element.prototype.animate) return;
    try { if (window.matchMedia('(prefers-reduced-motion: reduce)').matches) return; } catch (e) {}
    root.classList.add('sr-fb');
    const SEL = '.sr-hw .sr-w, section:not(#top):not(#mockup):not(#biz):not(#work) > :not(h2)';
    const seen = new WeakSet();
    const io = new IntersectionObserver((es) => es.forEach((en) => {
      if (!en.isIntersecting) return;
      io.unobserve(en.target);
      const el = en.target, w = el.classList.contains('sr-w'), i = parseFloat(el.style.getPropertyValue('--i')) || 0;
      try {
        el.animate([{ opacity: 0, translate: w ? '0 .7em' : '0 38px', filter: w ? 'blur(10px)' : 'blur(6px)' }, { opacity: 1, translate: '0 0', filter: 'blur(0px)' }],
          { duration: w ? 800 : 900, delay: w ? i * 80 : 0, easing: 'cubic-bezier(.16,1,.3,1)', fill: 'both' });
      } catch (e) { el.style.opacity = 1; }
    }), { threshold: 0.1, rootMargin: '0px 0px -6% 0px' });
    const scan = () => { try { document.querySelectorAll(SEL).forEach((el) => { if (!seen.has(el)) { seen.add(el); io.observe(el); } }); } catch (e) {} };
    scan();
    this.srMo = new MutationObserver(() => { clearTimeout(this.srT); this.srT = setTimeout(scan, 120); });
    this.srMo.observe(document.getElementById('app') || document.body, { childList: true, subtree: true });
    this.srIo = io;
  }
  fmUnmount() {
    try { document.removeEventListener('keydown', this.fmKey); document.removeEventListener('pointerdown', this.fmRp); if (this.srMo) this.srMo.disconnect(); if (this.srIo) this.srIo.disconnect(); if (this.fmIO) this.fmIO.disconnect(); document.documentElement.classList.remove('fm-lock'); } catch (e) {}
  }
'''

def must(s, old, new, n=1, tag=''):
    assert s.count(old) == n, (tag or old[:70], s.count(old))
    return s.replace(old, new)

def addcls(s, start, cls, need=False):
    """put a class on the tag that starts with `start` (e.g. '<button type="button" onClick="{{ pPrev }}"')"""
    if start not in s:
        if need: raise AssertionError(start)
        return s
    tag = start.split(' ', 1)[0]
    return s.replace(start, tag + ' class="' + cls + '" ' + start[len(tag) + 1:])

def patch(name, phone):
    s = open(OUT + name).read()
    assert MARK not in s, name + ' already patched'
    # 1. css
    s = must(s, '</style>\n</helmet>', COMMON_CSS + (PHONE_CSS if phone else DESK_CSS) + '\n</style>\n</helmet>', 1, 'style end')
    # 2. the form section -> short section (+ sheet at the end of the page, outside every section)
    i = s.index('<section id="mockup"'); j = s.index('</section>', i) + len('</section>')
    s = s[:i] + section(phone) + s[j:]
    fab = s.index('class="wafab hh-fab'); a = s.rfind('<a ', 0, fab); e = s.index('</a>', fab) + 4
    s = s[:e] + '\n' + sheet() + s[e:]
    # 3. nav WhatsApp button
    if phone:
        old = '<a href="https://wa.me/8801998076384" style="margin-top: 18px; display: inline-flex; align-items: center; justify-content: center; min-height: 52px; border-radius: 999px; background: #C8FF3D; color: #0B0B0E; text-decoration: none; font-size: 15px; font-weight: 600">{{t.wa}}</a>'
        new = '<a class="wz-b" href="https://wa.me/8801998076384" style="--wf: #C8FF3D; margin-top: 18px; display: inline-flex; align-items: center; justify-content: center; min-height: 52px; border-radius: 999px; color: #0B0B0E; text-decoration: none; font-size: 15px; font-weight: 600"><span class="wz-t"><i>{{t.wa}}</i><i>{{fm.hMsg}}</i></span></a>'
        s = must(s, old, new, 1, 'phone menu wa')
    else:
        old = '<a href="https://wa.me/8801998076384" target="_blank" rel="noopener" style="display: inline-flex; align-items: center; gap: 8px; min-height: 48px; padding: 0 22px; margin-left: 10px; border-radius: 999px; background: #C8FF3D; color: #0B0B0E; text-decoration: none; font-weight: 600">' + WA + '{{t.wa}}</a>'
        new = '<a class="wz-b" href="https://wa.me/8801998076384" target="_blank" rel="noopener" style="--wf: #C8FF3D; display: inline-flex; align-items: center; gap: 8px; min-height: 48px; padding: 0 22px; margin-left: 10px; border-radius: 999px; color: #0B0B0E; text-decoration: none; font-weight: 600"><span class="wz-t"><i>' + WA + '{{t.wa}}</i><i>' + WA + '{{fm.hMsg}}</i></span></a>'
        s = must(s, old, new, 1, 'nav wa')
        for h in ('#work', '#services', '#process', '#faq'):
            o = '<a href="%s" style="display: inline-flex; align-items: center; min-height: 44px; padding: 0 14px; text-decoration: none; color: #C9C9CF">' % h
            s = must(s, o, '<a class="wz-nl" href="%s" style="--nlp: 14px; --nlb: 8px; display: inline-flex; align-items: center; min-height: 44px; padding: 0 14px; text-decoration: none; color: #C9C9CF">' % h, 1, 'nav link ' + h)
    # 4. services card button (colours come from the card)
    m = re.search(r'<a href="#mockup" style="([^"]*)">\{\{t\.lvCta\}\} →</a>', s); assert m, 'lvCta'
    st = m.group(1).replace('background: {{v.ctaBg}}; ', '')
    assert st != m.group(1)
    s = s.replace(m.group(0), '<a class="wz-b" href="#mockup" style="--wf: {{v.ctaBg}}; ' + st + '"><span class="wz-t"><i>{{t.lvCta}} <b class="wz-ar">→</b></i><i>{{fm.hGet}} <b class="wz-ar">→</b></i></span></a>')
    # 5. small controls: press + hover feedback (class only)
    for start, cls in [('<button type="button" aria-pressed="{{enOn}}"', 'wz-ui'), ('<button type="button" aria-pressed="{{bnOn}}"', 'wz-ui'),
                       ('<button type="button" aria-label="{{t.prevStep}}"', 'wz-ui wz-c'), ('<button type="button" aria-label="{{t.nextStep}}"', 'wz-ui wz-c'),
                       ('<button type="button" onClick="{{ pToggle }}"', 'wz-ui wz-tx'), ('<button type="button" aria-expanded="{{f.exp}}"', 'wz-ui wz-fq'),
                       ('<button type="button" onClick="{{ runSafe }}"', 'wz-ui wz-wh'), ('<button type="button" role="tab" aria-selected="{{s.sel}}"', 'wz-ui'),
                       ('<button type="button" aria-label="Menu"', 'wz-ui')]:
        s = addcls(s, start, cls)

    def hw(k): return '<span class="sr-w" style="--i: {{w.i}}"><span class="{{w.c}}">{{w.w}}</span></span>'
    def newh(k, attrs): return '<h2 class="sr-hw' + (' ' + attrs[0] if attrs[0] else '') + '" aria-label="{{sw.%s.label}}"' % k + (' ' + attrs[1] if attrs[1] else '') + '><sc-for list="{{ sw.%s.words }}" as="w" hint-placeholder-count="3">' % k + '<sc-if value="{{ w.br }}" hint-placeholder-val="{{ false }}"><br></sc-if>' + hw(k) + '</sc-for></h2>'
    old = '<h2 class="wkh10-t">{{wk.titleA}} <em>{{wk.titleB}}</em></h2>'
    s = must(s, old, newh('wk', ('wkh10-t', '')), 1, 'wk h2')
    for k in ('lv', 'sf'):
        m = re.search(r'<h2 (style="[^"]*")>\{\{t\.%sTitleA\}\}(?: |<br>)<span class="chrome">\{\{t\.%sTitleB\}\}</span></h2>' % (k, k), s); assert m, k
        s = s.replace(m.group(0), newh(k, ('', m.group(1))))
    for k, key in (('pr', 'procTitle'), ('fq', 'faqTitle')):
        m = re.search(r'<h2 (style="[^"]*")>\{\{t\.%s\}\}</h2>' % key, s); assert m, k
        s = s.replace(m.group(0), newh(k, ('', m.group(1))))
    # 6. script: strings + logic, state, hooks
    s = must(s, 'class Component extends DCLogic {\n', 'class Component extends DCLogic {\n' + JS, 1, 'class')
    s = must(s, "this.state = { lang: 'en',", "this.state = { fOpen: false, fOut: false, fSent: false, fBtn: '', fsel: {}, lang: 'en',", 1, 'state')
    s = must(s, '  componentDidMount() {\n', '  componentDidMount() {\n    this.fmMount();\n', 1, 'mount')
    s = must(s, '  componentWillUnmount() { ', '  componentWillUnmount() { this.fmUnmount(); ', 1, 'unmount')
    hh = "    R.hh = this.hhVals((en, b) => (bn ? b : en));\n" if phone else "    R.hh = this.hhVals((en, b) => (this.state.lang === 'bn' ? b : en));\n"
    s = must(s, hh, hh + hh.replace('R.hh = this.hhVals', 'R.fm = this.fmVals') + '', 1, 'R.hh')
    s = must(s, 'R.wk = this.wkVals(R.work, this.state.lang === \'bn\', this.state); this.wkN = R.wk.n;', 'R.wk = this.wkVals(R.work, this.state.lang === \'bn\', this.state); this.wkN = R.wk.n; R.sw = this.srVals(R' + ('' if phone else ', true') + ');', 1, 'R.wk')
    open(OUT + name, 'w').write(s)
    print(name, len(s))

patch('Main.dc.html', False)
patch('HomePhone.dc.html', True)
