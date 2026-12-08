"""Work section: three new layouts next to the current one (0), switchable live.
Runs after hero_live.py and patches the built canvas files.
  1 · Bento   2 · Stack (sticky cards)   3 · Index (editorial list with a floating preview)
WV picks which one the site shows; a preview page can switch with the 'webbo-wv' event."""
import re

OUT = '/home/claude/webbo-canvas/project/'
WV = 6  # which Work layout the site shows (0 = the old grid, 6 = Showcase)
WH = 3  # which Work header the site shows (0 = the old one, 3 = Centered)
PRUNE = True  # drop the layouts and headers that weren't picked (False keeps them all for a preview)


ARROW = '<svg aria-hidden="true" width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="M7 17L17 7M8 7h9v9"></path></svg>'
LOCK = '<svg aria-hidden="true" width="14" height="14" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round"><rect x="5" y="11" width="14" height="9" rx="2"></rect><path d="M8 11V8a4 4 0 0 1 8 0v3"></path></svg>'
DOTS = '<span class="wk-dots"><i></i><i></i><i></i></span>'

CSS = r'''
.wk-st{display:inline-flex;align-items:center;gap:7px;height:28px;padding:0 11px;border-radius:999px;font:600 12px Inter,'Hind Siliguri',sans-serif;letter-spacing:.01em;background:rgba(11,11,14,.72);border:1px solid rgba(244,244,240,.12);color:#D6D6DC;-webkit-backdrop-filter:blur(8px);backdrop-filter:blur(8px);white-space:nowrap}
.wk-st i{width:7px;height:7px;border-radius:50%;background:var(--sd)}
.wk-st.live i{box-shadow:0 0 0 4px rgba(40,200,64,.18);animation:wk-pulse 2s ease-in-out infinite}
@keyframes wk-pulse{50%{box-shadow:0 0 0 7px rgba(40,200,64,0)}}
.wk-chip{display:inline-flex;align-items:center;height:28px;padding:0 11px;border-radius:999px;border:1px solid #33333C;background:rgba(18,18,23,.7);font:500 12px Inter,'Hind Siliguri',sans-serif;color:#C9C9D0;white-space:nowrap}
.wk-go{flex-shrink:0;display:inline-flex;align-items:center;justify-content:center;gap:8px;height:46px;padding:0 18px;border-radius:999px;background:#F4F4F0;color:#0B0B0E;text-decoration:none;font:600 14px Inter,'Hind Siliguri',sans-serif;transition:background .3s,transform .4s cubic-bezier(.34,1.56,.64,1)}
.wk-go svg{transition:transform .4s cubic-bezier(.34,1.56,.64,1)}
.wk-go:hover{background:#C8FF3D}.wk-go:hover svg{transform:translate(2px,-2px)}
.wk-priv{flex-shrink:0;display:inline-flex;align-items:center;gap:8px;height:46px;padding:0 16px;border-radius:999px;border:1px dashed #3A3A44;font:600 13px Inter,'Hind Siliguri',sans-serif;color:#9A9AA3;white-space:nowrap}
.wk-dots{display:inline-flex;gap:6px}.wk-dots i{width:9px;height:9px;border-radius:50%;background:#FF5F57}.wk-dots i:nth-child(2){background:#FEBC2E}.wk-dots i:nth-child(3){background:#28C840}
.wk-in{animation:wk-in .9s cubic-bezier(.16,1,.3,1) both}
@keyframes wk-in{from{opacity:0;transform:translateY(36px)}to{opacity:1;transform:none}}

/* 1 · Bento */
.wb-grid{position:relative;display:grid;grid-template-columns:repeat(12,minmax(0,1fr));gap:24px;margin-top:48px}
.wb-card{position:relative;grid-column:span 5;height:500px;border-radius:28px;overflow:hidden;background:#121217;border:1px solid #24242B;isolation:isolate;transition:transform .6s cubic-bezier(.16,1,.3,1),border-color .4s,box-shadow .6s}
.wb-card.big{grid-column:span 7}
.wb-card:hover{transform:translateY(-6px);border-color:rgba(200,255,61,.35);box-shadow:0 40px 90px rgba(0,0,0,.55)}
.wb-media{position:absolute;inset:0;z-index:0;transition:transform 1.2s cubic-bezier(.16,1,.3,1)}
.wb-card:hover .wb-media{transform:scale(1.035)}
.wb-card:hover .full{animation:pan 11s ease-in-out .2s infinite alternate}
.wb-shade{position:absolute;inset:0;z-index:1;pointer-events:none;background:linear-gradient(180deg,rgba(9,9,11,.35) 0%,rgba(9,9,11,0) 22%,rgba(9,9,11,0) 40%,rgba(9,9,11,.86) 72%,#09090B 100%)}
.wb-spot{position:absolute;inset:0;z-index:2;pointer-events:none;opacity:0;transition:opacity .4s;background:radial-gradient(420px circle at var(--mx,50%) var(--my,50%),rgba(200,255,61,.13),rgba(200,255,61,0) 60%)}
.wb-card:hover .wb-spot{opacity:1}
.wb-top{position:absolute;z-index:3;top:20px;left:20px;right:20px;display:flex;align-items:center;justify-content:space-between;gap:12px}
.wb-arrow{width:52px;height:52px;border-radius:50%;display:grid;place-items:center;background:#F4F4F0;color:#0B0B0E;transition:transform .5s cubic-bezier(.34,1.56,.64,1),background .3s}
.wb-card:hover .wb-arrow{transform:rotate(45deg) scale(1.06);background:#C8FF3D}
.wb-body{position:absolute;z-index:3;left:28px;right:28px;bottom:26px;display:flex;flex-direction:column;gap:10px}
.wb-n{font:600 13px Inter,sans-serif;color:#C8FF3D;letter-spacing:.08em}
.wb-t{margin:0;font:700 34px/1.05 'Space Grotesk','Hind Siliguri',sans-serif;letter-spacing:-.03em;color:#F4F4F0}
.wb-d{margin:0;font:400 15px/1.55 Inter,'Hind Siliguri',sans-serif;color:#B4B4BC;max-width:46ch}
.wb-chips{display:flex;flex-wrap:wrap;gap:8px;max-height:0;opacity:0;transform:translateY(10px);transition:max-height .6s cubic-bezier(.16,1,.3,1),opacity .4s,transform .6s cubic-bezier(.16,1,.3,1)}
.wb-card:hover .wb-chips,.wb-card:focus-within .wb-chips{max-height:80px;opacity:1;transform:none}
.wb-link{position:absolute;inset:0;z-index:4;border-radius:28px}
.wb-link:focus-visible{outline:2px solid #C8FF3D;outline-offset:3px}

/* 2 · Stack */
.ws-wrap{position:relative;margin-top:48px;display:flex;flex-direction:column}
.ws-card{position:sticky;display:grid;grid-template-columns:minmax(0,5fr) minmax(0,7fr);gap:40px;align-items:center;min-height:540px;margin-bottom:56px;padding:36px;border-radius:32px;background:linear-gradient(180deg,#15151B,#0F0F13);border:1px solid #26262D;box-shadow:0 -24px 60px rgba(0,0,0,.45);transform-origin:50% 0;will-change:transform}
.ws-card:last-child{margin-bottom:0}
.ws-dim{position:absolute;inset:0;border-radius:32px;background:#09090B;opacity:var(--dim,0);pointer-events:none;z-index:5}
.ws-info{display:flex;flex-direction:column;gap:16px;min-width:0}
.ws-num{font:700 88px/1 'Space Grotesk',sans-serif;letter-spacing:-.04em;color:transparent;-webkit-text-stroke:1.5px #3A3A44}
.ws-t{margin:0;font:700 42px/1.04 'Space Grotesk','Hind Siliguri',sans-serif;letter-spacing:-.035em;color:#F4F4F0}
.ws-d{margin:0;font:400 16px/1.6 Inter,'Hind Siliguri',sans-serif;color:#A6A6AE;max-width:40ch}
.ws-chips{display:flex;flex-wrap:wrap;gap:8px}
.ws-act{display:flex;gap:10px;margin-top:8px}
.ws-shot{position:relative;border-radius:20px;overflow:hidden;background:#141419;border:1px solid #2A2A33;box-shadow:0 30px 70px rgba(0,0,0,.5)}
.ws-bar{display:flex;align-items:center;gap:10px;height:40px;padding:0 14px;background:#1C1C22;font:500 12px Inter,sans-serif;color:#8A8A93}
.ws-bar span:last-child{flex:1;min-width:0;height:24px;display:flex;align-items:center;padding:0 10px;border-radius:6px;background:#121217;white-space:nowrap;overflow:hidden}
.ws-img{position:relative;aspect-ratio:16/10}
.ws-img .full{animation:pan 11s ease-in-out .2s infinite alternate}

/* 3 · Index */
.wi-list{position:relative;margin-top:40px;border-top:1px solid #24242B}
.wi-row{position:relative;display:grid;grid-template-columns:72px minmax(0,1fr) auto auto 56px;align-items:center;gap:28px;padding:34px 8px;border-bottom:1px solid #24242B;color:#F4F4F0;text-decoration:none;cursor:pointer;transition:background .4s}
.wi-row:before{content:"";position:absolute;left:0;right:0;bottom:-1px;height:1px;background:#C8FF3D;transform:scaleX(0);transform-origin:left;transition:transform .7s cubic-bezier(.16,1,.3,1)}
.wi-row:hover:before{transform:scaleX(1)}
.wi-n{font:600 14px Inter,sans-serif;color:#5C5C66;letter-spacing:.08em}
.wi-main{display:flex;flex-direction:column;gap:8px;min-width:0;transition:transform .6s cubic-bezier(.16,1,.3,1)}
.wi-t{font:700 54px/1 'Space Grotesk','Hind Siliguri',sans-serif;letter-spacing:-.04em;color:#F4F4F0;transition:color .4s}
.wi-d{font:400 15px/1.5 Inter,'Hind Siliguri',sans-serif;color:#8A8A93;max-width:52ch}
.wi-cat{font:500 14px Inter,'Hind Siliguri',sans-serif;color:#8A8A93;white-space:nowrap}
.wi-arrow{width:56px;height:56px;border-radius:50%;display:grid;place-items:center;border:1px solid #33333C;color:#F4F4F0;transition:transform .5s cubic-bezier(.34,1.56,.64,1),background .3s,color .3s,border-color .3s}
.wi-list:hover .wi-row .wi-t{color:#4A4A54}
.wi-list .wi-row:hover .wi-t{color:#F4F4F0}
.wi-row:hover .wi-main{transform:translateX(14px)}
.wi-row:hover .wi-arrow{background:#C8FF3D;border-color:#C8FF3D;color:#0B0B0E;transform:rotate(45deg)}
.wi-float{position:absolute;left:0;top:0;width:420px;z-index:6;pointer-events:none;border-radius:18px;overflow:hidden;background:#141419;border:1px solid #2E2E36;box-shadow:0 40px 90px rgba(0,0,0,.6);opacity:0;transform:translate3d(var(--fx,0px),var(--fy,0px),0) scale(.86) rotate(-3deg);transition:opacity .35s,transform .5s cubic-bezier(.16,1,.3,1)}
.wi-list:has(.wi-row:hover) .wi-float{opacity:1;transform:translate3d(var(--fx,0px),var(--fy,0px),0) scale(1) rotate(-2deg)}
.wi-pv{position:absolute;inset:0;opacity:0;transition:opacity .35s}
.wi-pvs{position:relative;aspect-ratio:16/10}
.wi-list:has(.wi-row[data-k="0"]:hover) .wi-pv[data-k="0"],.wi-list:has(.wi-row[data-k="1"]:hover) .wi-pv[data-k="1"],.wi-list:has(.wi-row[data-k="2"]:hover) .wi-pv[data-k="2"],.wi-list:has(.wi-row[data-k="3"]:hover) .wi-pv[data-k="3"]{opacity:1}
.wi-pv .full{animation:pan 11s ease-in-out .2s infinite alternate}

/* phone versions */
.wbp-card{position:relative;height:440px;border-radius:26px;overflow:hidden;background:#121217;border:1px solid #24242B}
.wbp-card .wb-body{left:20px;right:20px;bottom:20px;gap:8px}
.wbp-card .wb-t{font-size:27px}.wbp-card .wb-d{font-size:14px}
.wbp-card .wb-top{top:16px;left:16px;right:16px}.wbp-card .wb-arrow{width:46px;height:46px}
.wbp-card .wb-chips{max-height:none;opacity:1;transform:none}
.wbp-card .full{animation:pan 11s ease-in-out .2s infinite alternate}
.wsp-card{position:sticky;display:flex;flex-direction:column;gap:16px;padding:14px 14px 20px;margin-bottom:28px;border-radius:26px;background:linear-gradient(180deg,#15151B,#0F0F13);border:1px solid #26262D;box-shadow:0 -18px 40px rgba(0,0,0,.45);transform-origin:50% 0;will-change:transform}
.wsp-card:last-child{margin-bottom:0}
.wsp-card .ws-dim{border-radius:26px}
.wsp-card .ws-info{padding:0 6px;gap:10px}
.wsp-card .ws-num{font-size:52px}
.wsp-card .ws-t{font-size:28px}.wsp-card .ws-d{font-size:14px}
.wsp-card .ws-shot{border-radius:16px}
.wsp-card .ws-act .wk-go,.wsp-card .ws-act .wk-priv{height:44px}
.wip-row{display:flex;flex-direction:column;gap:14px;padding:22px 0;border-bottom:1px solid #24242B;color:#F4F4F0;text-decoration:none}
.wip-head{display:flex;align-items:flex-start;gap:14px}
.wip-head .wi-n{padding-top:6px}
.wip-head .wi-t{font-size:30px}
.wip-head .wi-arrow{margin-left:auto;width:44px;height:44px;flex-shrink:0}
.wip-shot{position:relative;aspect-ratio:16/10;border-radius:16px;overflow:hidden;border:1px solid #2A2A33}
.wip-shot .full{animation:pan 11s ease-in-out .2s infinite alternate}

/* header options */
.wkh{position:relative;display:flex;align-items:flex-end;justify-content:space-between;gap:32px;flex-wrap:wrap}
.wkh-eb{display:inline-flex;align-items:center;gap:10px;height:32px;padding:0 14px 0 12px;border-radius:999px;border:1px solid #2A2A33;background:rgba(17,17,22,.7);font:600 12px Inter,'Hind Siliguri',sans-serif;letter-spacing:.14em;color:#A6A6AE;width:max-content}
.wkh-eb i{width:7px;height:7px;border-radius:50%;background:#C8FF3D;box-shadow:0 0 0 4px rgba(200,255,61,.16)}
.wkh-t{margin:0;font:700 64px/1 'Space Grotesk','Hind Siliguri',sans-serif;letter-spacing:-.045em;color:#F4F4F0}
.wkh-t sup{font:600 18px Inter,sans-serif;letter-spacing:0;color:#C8FF3D;vertical-align:top;margin-left:10px;position:relative;top:6px}
.wkh-t em{font-style:normal;color:#C8FF3D}
.wkh-tabs{display:flex;gap:30px;border-bottom:1px solid #26262D}
.wkh-tab{position:relative;display:inline-flex;align-items:baseline;gap:8px;height:48px;padding:0 2px;border:0;background:none;color:#8A8A93;font:600 16px Inter,'Hind Siliguri',sans-serif;cursor:pointer;transition:color .3s}
.wkh-tab b{font:600 12px Inter,sans-serif;color:#5C5C66;transition:color .3s}
.wkh-tab:after{content:"";position:absolute;left:0;right:0;bottom:-1px;height:2px;background:#C8FF3D;transform:scaleX(0);transform-origin:left;transition:transform .5s cubic-bezier(.16,1,.3,1)}
.wkh-tab[aria-pressed="true"]{color:#F4F4F0}.wkh-tab[aria-pressed="true"] b{color:#C8FF3D}.wkh-tab[aria-pressed="true"]:after{transform:scaleX(1)}
.wkh-tab:hover{color:#F4F4F0}
.wkh-sub{margin:0;font:400 17px/1.6 Inter,'Hind Siliguri',sans-serif;color:#9A9AA3;max-width:44ch}
.wkh-pills{display:flex;gap:8px;flex-wrap:wrap}
.wkh-pill{display:inline-flex;align-items:center;gap:10px;height:44px;padding:0 8px 0 18px;border-radius:999px;border:1px solid #2E2E36;background:transparent;color:#D6D6DC;font:600 14px Inter,'Hind Siliguri',sans-serif;cursor:pointer;transition:background .3s,color .3s,border-color .3s}
.wkh-pill b{min-width:28px;height:28px;padding:0 8px;border-radius:999px;display:inline-grid;place-items:center;background:#1C1C22;color:#A6A6AE;font:600 12px Inter,sans-serif}
.wkh-pill[aria-pressed="true"]{background:#F4F4F0;color:#0B0B0E;border-color:#F4F4F0}.wkh-pill[aria-pressed="true"] b{background:#0B0B0E;color:#C8FF3D}
.wkh-pill:hover{border-color:#5C5C66}
.wkh-c{flex-direction:column;align-items:center;text-align:center;gap:20px}
.wkh-c .wkh-t{font-size:84px;letter-spacing:-.05em}
.wkh-seg{position:relative;display:inline-flex;gap:4px;padding:5px;border-radius:999px;border:1px solid #26262D;background:#111116}
.wkh-seg button{position:relative;z-index:1;display:inline-flex;align-items:center;gap:8px;height:42px;padding:0 20px;border:0;border-radius:999px;background:transparent;color:#9A9AA3;font:600 14px Inter,'Hind Siliguri',sans-serif;cursor:pointer;transition:background .35s,color .35s}
.wkh-seg button b{font:600 12px Inter,sans-serif;opacity:.6}
.wkh-seg button[aria-pressed="true"]{background:#C8FF3D;color:#0B0B0E}
/* phone header options */
.wkhp{display:flex;flex-direction:column;gap:14px}
.wkhp .wkh-t{font-size:40px}.wkhp .wkh-t sup{font-size:14px;top:4px}
.wkhp .wkh-tabs{gap:22px;overflow-x:auto;scrollbar-width:none}.wkhp .wkh-tab{height:44px;font-size:15px;flex-shrink:0}
.wkhp .wkh-sub{font-size:15px}
.wkhp .wkh-pills{flex-wrap:nowrap;overflow-x:auto;margin:0 -18px;padding:0 18px;scrollbar-width:none}.wkhp .wkh-pill{flex-shrink:0;height:42px}
.wkhp.wkh-c{align-items:center;text-align:center}.wkhp.wkh-c .wkh-t{font-size:46px}
.wkhp .wkh-seg button{height:38px;padding:0 14px;font-size:13px}

/* 4 · Gallery (pinned sideways scroll) */
.wg-pin{position:relative;margin-top:44px}
.wg-stage{position:sticky;top:0;height:100vh;display:flex;align-items:center;overflow:hidden;margin:0 -56px}
.wg-track{display:flex;gap:28px;padding:0 56px;will-change:transform}
.wg-card{position:relative;flex:0 0 auto;width:min(860px,64vw);height:min(560px,68vh);border-radius:30px;overflow:hidden;background:#121217;border:1px solid #26262D;isolation:isolate}
.wg-card .full{animation:pan 12s ease-in-out .2s infinite alternate}
.wg-cap{position:absolute;z-index:3;left:0;right:0;bottom:0;display:flex;align-items:flex-end;justify-content:space-between;gap:24px;padding:28px 30px}
.wg-cap .wb-t{font-size:40px}
.wg-num{position:absolute;z-index:3;top:22px;right:28px;font:700 64px/1 'Space Grotesk',sans-serif;color:transparent;-webkit-text-stroke:1.5px rgba(244,244,240,.35)}
.wg-bar{position:absolute;left:56px;right:56px;bottom:6vh;height:2px;background:#26262D;border-radius:2px;overflow:hidden}
.wg-bar i{position:absolute;inset:0;background:#C8FF3D;transform-origin:left;transform:scaleX(var(--wgp,0))}
.wgp-track{display:flex;gap:14px;overflow-x:auto;scroll-snap-type:x mandatory;margin:0 -18px;padding:4px 18px 8px;scrollbar-width:none}
.wgp-track::-webkit-scrollbar{display:none}
.wgp-card{position:relative;flex:0 0 84%;height:460px;border-radius:24px;overflow:hidden;scroll-snap-align:center;background:#121217;border:1px solid #26262D}
.wgp-card .full{animation:pan 11s ease-in-out .2s infinite alternate}
.wgp-card .wb-body{left:18px;right:18px;bottom:18px;gap:8px}.wgp-card .wb-t{font-size:26px}.wgp-card .wb-d{font-size:14px}
.wgp-card .wb-top{top:14px;left:14px;right:14px}.wgp-card .wb-arrow{width:44px;height:44px}

/* 5 · Panels (hover to open) */
.wx-row{display:flex;gap:14px;height:580px;margin-top:48px}
.wx-p{position:relative;flex:1 1 0;min-width:0;border-radius:28px;overflow:hidden;background:#121217;border:1px solid #26262D;cursor:pointer;transition:flex 1s cubic-bezier(.16,1,.3,1),border-color .4s;isolation:isolate;outline:none}
.wx-p:first-child,.wx-row:hover .wx-p:hover,.wx-p:focus-within{flex:4.2}
.wx-row:hover .wx-p:first-child:not(:hover){flex:1}
.wx-p .wb-media{filter:saturate(.35) brightness(.55);transition:filter .8s}
.wx-p:first-child .wb-media,.wx-row:hover .wx-p:hover .wb-media{filter:none}
.wx-row:hover .wx-p:first-child:not(:hover) .wb-media{filter:saturate(.35) brightness(.55)}
.wx-p .full{animation:pan 12s ease-in-out .2s infinite alternate}
.wx-side{position:absolute;z-index:3;left:0;top:0;bottom:0;width:100%;display:flex;flex-direction:column;justify-content:space-between;align-items:center;padding:26px 0;transition:opacity .4s}
.wx-side .wi-n{color:#C8FF3D}
.wx-vt{writing-mode:vertical-rl;transform:rotate(180deg);font:700 26px 'Space Grotesk','Hind Siliguri',sans-serif;letter-spacing:-.02em;color:#F4F4F0;white-space:nowrap}
.wx-open{position:absolute;z-index:3;left:30px;right:30px;bottom:28px;display:flex;flex-direction:column;gap:12px;opacity:0;transform:translateY(16px);transition:opacity .35s,transform .6s cubic-bezier(.16,1,.3,1);pointer-events:none}
.wx-open .wb-t{font-size:38px}
.wx-p:first-child .wx-open,.wx-row:hover .wx-p:hover .wx-open{opacity:1;transform:none;transition-delay:.25s;pointer-events:auto}
.wx-p:first-child .wx-side,.wx-row:hover .wx-p:hover .wx-side{opacity:0}
.wx-row:hover .wx-p:first-child:not(:hover) .wx-open{opacity:0;transform:translateY(16px);transition-delay:0s;pointer-events:none}
.wx-row:hover .wx-p:first-child:not(:hover) .wx-side{opacity:1}
.wx-p .wb-top{opacity:0;transition:opacity .4s}
.wx-p:first-child .wb-top,.wx-row:hover .wx-p:hover .wb-top{opacity:1}
.wx-row:hover .wx-p:first-child:not(:hover) .wb-top{opacity:0}
.wxp-list{display:flex;flex-direction:column;gap:10px}
.wxp{position:relative;height:96px;border-radius:22px;overflow:hidden;background:#121217;border:1px solid #26262D;transition:height .8s cubic-bezier(.16,1,.3,1);isolation:isolate;outline:none}
.wxp:focus-within,.wxp:focus,.wxp-list:not(:focus-within) .wxp:first-child{height:440px}
.wxp .full{animation:pan 12s ease-in-out .2s infinite alternate}
.wxp .wb-media{filter:saturate(.35) brightness(.5);transition:filter .6s}
.wxp:focus .wb-media,.wxp:focus-within .wb-media,.wxp-list:not(:focus-within) .wxp:first-child .wb-media{filter:none}
.wxp-head{position:absolute;z-index:3;top:0;left:0;right:0;height:94px;display:flex;align-items:center;gap:14px;padding:0 18px}
.wxp-head .wi-t{font-size:24px}
.wxp .wx-open{left:18px;right:18px;bottom:18px}
.wxp:focus .wx-open,.wxp:focus-within .wx-open,.wxp-list:not(:focus-within) .wxp:first-child .wx-open{opacity:1;transform:none;transition-delay:.2s;pointer-events:auto}
.wxp .wx-open .wb-t{font-size:26px}

/* 6 · Showcase (tabs + devices) */
.wd-wrap{display:grid;grid-template-columns:minmax(0,4fr) minmax(0,8fr);gap:48px;align-items:center;margin-top:48px}
.wd-tabs{display:flex;flex-direction:column}
.wd-tab{position:relative;display:flex;flex-direction:column;gap:6px;padding:22px 0 22px 22px;border:0;border-left:2px solid #26262D;background:none;color:inherit;text-align:left;cursor:pointer;font:inherit}
.wd-tab:before{content:"";position:absolute;left:-2px;top:0;width:2px;height:100%;background:#C8FF3D;transform:scaleY(0);transform-origin:top}
.wd-tab.on:before{animation:wd-fill 6s linear forwards}
.wd-tab.on.still:before{animation:none;transform:scaleY(1)}
@keyframes wd-fill{to{transform:scaleY(1)}}
.wd-tab .wi-n{font-size:12px}
.wd-tab .wd-t{font:700 28px/1.1 'Space Grotesk','Hind Siliguri',sans-serif;letter-spacing:-.03em;color:#5C5C66;transition:color .4s}
.wd-tab.on .wd-t,.wd-tab:hover .wd-t{color:#F4F4F0}
.wd-more{display:grid;grid-template-rows:0fr;transition:grid-template-rows .6s cubic-bezier(.16,1,.3,1)}
.wd-tab.on .wd-more{grid-template-rows:1fr}
.wd-more>div{overflow:hidden;display:flex;flex-direction:column;gap:12px}
.wd-more p{margin:6px 0 0;font:400 15px/1.55 Inter,'Hind Siliguri',sans-serif;color:#9A9AA3}
.wd-stage{position:relative;height:560px}
.wd-laptop{position:absolute;left:0;right:70px;top:20px;border-radius:18px 18px 6px 6px;background:#1A1A20;border:1px solid #33333C;padding:12px 12px 0;box-shadow:0 50px 100px rgba(0,0,0,.55)}
.wd-screen{position:relative;aspect-ratio:16/10;border-radius:8px 8px 0 0;overflow:hidden;background:#0F0F13}
.wd-base{position:absolute;left:-40px;right:-40px;top:100%;height:16px;border-radius:0 0 14px 14px;background:linear-gradient(180deg,#2A2A31,#17171C)}
.wd-phone{position:absolute;right:0;bottom:0;width:170px;height:350px;border-radius:30px;padding:8px;background:#0B0B0E;border:1px solid #3A3A44;box-shadow:0 30px 70px rgba(0,0,0,.6)}
.wd-pscreen{position:relative;width:100%;height:100%;border-radius:23px;overflow:hidden;background:#121217}
.wd-sl{position:absolute;inset:0;opacity:0;transform:scale(1.03);transition:opacity .7s,transform 1.2s cubic-bezier(.16,1,.3,1)}
.wd-sl.on{opacity:1;transform:none}
.wd-sl .full{animation:pan 12s ease-in-out .2s infinite alternate}
.wdp-tabs{display:flex;gap:6px;overflow-x:auto;margin:0 -18px;padding:0 18px;scrollbar-width:none}
.wdp-tab{flex-shrink:0;display:inline-flex;align-items:center;gap:8px;height:40px;padding:0 14px;border-radius:999px;border:1px solid #2E2E36;background:transparent;color:#C9C9CF;font:600 13px Inter,'Hind Siliguri',sans-serif;cursor:pointer}
.wdp-tab.on{background:#F4F4F0;color:#0B0B0E;border-color:#F4F4F0}
.wdp-stage{position:relative;height:272px;margin-top:6px}
.wdp-stage .wd-laptop{right:40px;top:10px;padding:8px 8px 0;border-radius:12px 12px 4px 4px}
.wdp-stage .wd-base{left:-16px;right:-16px;height:10px}
.wdp-stage .wd-phone{width:110px;height:226px;border-radius:22px;padding:6px}.wdp-stage .wd-pscreen{border-radius:17px}
@media (prefers-reduced-motion:reduce){.wx-p,.wxp,.wd-sl,.wd-more{transition:none !important}.wd-tab.on:before{animation:none;transform:scaleY(1)}}

@media (prefers-reduced-motion:reduce){.wb-card,.wb-media,.ws-card,.wsp-card,.wi-float,.wi-main{transition:none !important;transform:none !important}.wk-st.live i{animation:none}}
'''


def chips(cls='wk-chip'):
    return '<sc-for list="{{p.chips}}" as="c" hint-placeholder-count="4"><span class="' + cls + '">{{c.t}}</span></sc-for>'


def media(cls_field='fcls', extra=''):
    return '<div class="full {{p.' + cls_field + '}}" style="position: absolute; inset: 0' + extra + '"></div>'


STATUS = '<span class="wk-st {{p.stCls}}" style="--sd: {{p.stDot}}"><i></i>{{p.status}}</span>'
OPEN_BTN = ('<sc-if value="{{p.open}}" hint-placeholder-val="{{ true }}"><a class="wk-go" href="{{p.href}}" target="_blank" rel="noopener">{{p.openLabel}} ' + ARROW + '</a></sc-if>'
            '')  # private projects already say so in their status tag

DESK = (
    # 1 · Bento
    '<sc-if value="{{ wk.v1 }}" hint-placeholder-val="{{ false }}"><div class="wb-grid">'
    '<sc-for list="{{ wk.items }}" as="p" hint-placeholder-count="4"><article class="wb-card wk-in {{p.big}}" style="animation-delay: {{p.d}}" onMouseMove="{{p.spot}}">'
    '<div class="wb-media">' + media() + '</div><span class="wb-shade"></span><span class="wb-spot"></span>'
    '<div class="wb-top">' + STATUS + '<sc-if value="{{p.open}}" hint-placeholder-val="{{ true }}"><span class="wb-arrow" aria-hidden="true">' + ARROW + '</span></sc-if></div>'
    '<div class="wb-body"><span class="wb-n">{{p.n}} · {{p.cat}}</span><h3 class="wb-t">{{p.name}}</h3><p class="wb-d">{{p.desc}}</p><div class="wb-chips">' + chips() + '</div></div>'
    '<sc-if value="{{p.open}}" hint-placeholder-val="{{ true }}"><a class="wb-link" href="{{p.href}}" target="_blank" rel="noopener" aria-label="{{p.openLabel}}: {{p.name}}"></a></sc-if>'
    '</article></sc-for></div></sc-if>\n'
    # 2 · Stack
    '<sc-if value="{{ wk.v2 }}" hint-placeholder-val="{{ false }}"><div class="ws-wrap" data-ws="1">'
    '<sc-for list="{{ wk.items }}" as="p" hint-placeholder-count="4"><article class="ws-card" style="top: {{p.top}}; z-index: {{p.z}}">'
    '<span class="ws-dim"></span>'
    '<div class="ws-info"><span class="ws-num">{{p.n}}</span><span style="display: flex; gap: 10px; align-items: center; flex-wrap: wrap">' + STATUS + '<span class="wi-cat">{{p.cat}}</span></span>'
    '<h3 class="ws-t">{{p.name}}</h3><p class="ws-d">{{p.desc}}</p><div class="ws-chips">' + chips() + '</div><div class="ws-act">' + OPEN_BTN + '</div></div>'
    '<div class="ws-shot"><div class="ws-bar">' + DOTS + '<span>{{p.url}}</span></div><div class="ws-img">' + media() + '</div></div>'
    '</article></sc-for></div></sc-if>\n'
    # 3 · Index
    '<sc-if value="{{ wk.v3 }}" hint-placeholder-val="{{ false }}"><div class="wi-list" onMouseMove="{{wk.follow}}">'
    '<sc-for list="{{ wk.items }}" as="p" hint-placeholder-count="4"><a class="wi-row wk-in" data-k="{{p.k}}" href="{{p.rowHref}}" target="{{p.target}}" rel="noopener" style="animation-delay: {{p.d}}">'
    '<span class="wi-n">{{p.n}}</span><span class="wi-main"><span class="wi-t">{{p.name}}</span><span class="wi-d">{{p.desc}}</span></span>'
    '<span class="wi-cat">{{p.cat}}</span>' + STATUS + '<span class="wi-arrow" aria-hidden="true">{{p.icon}}</span></a></sc-for>'
    '<div class="wi-float" aria-hidden="true"><div class="ws-bar">' + DOTS + '<span>webbo · work</span></div><div class="wi-pvs">'
    '<sc-for list="{{ wk.items }}" as="p" hint-placeholder-count="4"><div class="wi-pv" data-k="{{p.k}}">' + media() + '</div></sc-for>'
    '</div></div></div></sc-if>\n'
)

PHONE = (
    '<sc-if value="{{ wk.v1 }}" hint-placeholder-val="{{ false }}"><div style="display: flex; flex-direction: column; gap: 16px">'
    '<sc-for list="{{ wk.items }}" as="p" hint-placeholder-count="4"><article class="wbp-card wk-in" style="animation-delay: {{p.d}}">'
    '<div class="wb-media">' + media('mcls') + '</div><span class="wb-shade"></span>'
    '<div class="wb-top">' + STATUS + '<sc-if value="{{p.open}}" hint-placeholder-val="{{ true }}"><span class="wb-arrow" aria-hidden="true">' + ARROW + '</span></sc-if></div>'
    '<div class="wb-body"><span class="wb-n">{{p.n}} · {{p.cat}}</span><h3 class="wb-t">{{p.name}}</h3><p class="wb-d">{{p.desc}}</p><div class="wb-chips">' + chips() + '</div></div>'
    '<sc-if value="{{p.open}}" hint-placeholder-val="{{ true }}"><a class="wb-link" href="{{p.href}}" target="_blank" rel="noopener" aria-label="{{p.openLabel}}: {{p.name}}"></a></sc-if>'
    '</article></sc-for></div></sc-if>\n'
    '<sc-if value="{{ wk.v2 }}" hint-placeholder-val="{{ false }}"><div class="ws-wrap" data-ws="1" style="margin-top: 4px">'
    '<sc-for list="{{ wk.items }}" as="p" hint-placeholder-count="4"><article class="wsp-card" style="top: {{p.topP}}; z-index: {{p.z}}">'
    '<span class="ws-dim"></span>'
    '<div class="ws-shot"><div class="ws-bar" style="height: 32px">' + DOTS + '<span>{{p.url}}</span></div><div class="ws-img">' + media() + '</div></div>'
    '<div class="ws-info"><span style="display: flex; align-items: center; gap: 12px"><span class="ws-num">{{p.n}}</span>' + STATUS + '</span>'
    '<h3 class="ws-t">{{p.name}}</h3><p class="ws-d">{{p.desc}}</p><div class="ws-act">' + OPEN_BTN + '</div></div>'
    '</article></sc-for></div></sc-if>\n'
    '<sc-if value="{{ wk.v3 }}" hint-placeholder-val="{{ false }}"><div style="border-top: 1px solid #24242B">'
    '<sc-for list="{{ wk.items }}" as="p" hint-placeholder-count="4"><a class="wip-row wk-in" href="{{p.rowHref}}" target="{{p.target}}" rel="noopener" style="animation-delay: {{p.d}}">'
    '<span class="wip-head"><span class="wi-n">{{p.n}}</span><span style="display: flex; flex-direction: column; gap: 8px; min-width: 0"><span class="wi-t">{{p.name}}</span><span style="display: flex; gap: 8px; align-items: center; flex-wrap: wrap">' + STATUS + '<span class="wi-cat" style="font-size: 13px">{{p.cat}}</span></span></span>'
    '<span class="wi-arrow" aria-hidden="true">{{p.icon}}</span></span>'
    '<span class="wip-shot">' + media() + '</span><span class="wi-d" style="font-size: 14px">{{p.desc}}</span></a></sc-for></div></sc-if>\n'
)

DESK += (
    # 4 · Gallery
    '<sc-if value="{{ wk.v4 }}" hint-placeholder-val="{{ false }}"><div class="wg-pin" data-wg="1"><div class="wg-stage"><div class="wg-track">'
    '<sc-for list="{{ wk.items }}" as="p" hint-placeholder-count="4"><article class="wg-card">'
    '<div class="wb-media">' + media() + '</div><span class="wb-shade"></span><span class="wg-num">{{p.n}}</span>'
    '<div class="wb-top" style="right: auto">' + STATUS + '</div>'
    '<div class="wg-cap"><div style="display: flex; flex-direction: column; gap: 10px; min-width: 0"><span class="wb-n">{{p.cat}}</span><h3 class="wb-t">{{p.name}}</h3><p class="wb-d">{{p.desc}}</p></div>' + OPEN_BTN + '</div>'
    '</article></sc-for></div><span class="wg-bar"><i></i></span></div></div></sc-if>\n'
    # 5 · Panels
    '<sc-if value="{{ wk.v5 }}" hint-placeholder-val="{{ false }}"><div class="wx-row">'
    '<sc-for list="{{ wk.items }}" as="p" hint-placeholder-count="4"><article class="wx-p" tabindex="0">'
    '<div class="wb-media">' + media() + '</div><span class="wb-shade"></span>'
    '<div class="wx-side"><span class="wi-n">{{p.n}}</span><span class="wx-vt">{{p.name}}</span><span style="width: 10px; height: 10px; border-radius: 50%; background: {{p.stDot}}"></span></div>'
    '<div class="wb-top" style="right: auto">' + STATUS + '</div>'
    '<div class="wx-open"><span class="wb-n">{{p.n}} · {{p.cat}}</span><h3 class="wb-t">{{p.name}}</h3><p class="wb-d">{{p.desc}}</p><div style="display: flex; flex-wrap: wrap; gap: 8px">' + chips() + '</div><div style="display: flex; margin-top: 4px">' + OPEN_BTN + '</div></div>'
    '</article></sc-for></div></sc-if>\n'
    # 6 · Showcase
    '<sc-if value="{{ wk.v6 }}" hint-placeholder-val="{{ false }}"><div class="wd-wrap" onMouseEnter="{{wk.hold}}" onMouseLeave="{{wk.free}}"><div class="wd-tabs">'
    '<sc-for list="{{ wk.items }}" as="p" hint-placeholder-count="4"><div class="wd-tab {{p.tOn}} {{wk.still}}" role="button" tabindex="0" aria-pressed="{{p.tPressed}}" onClick="{{p.pick}}">'
    '<span class="wi-n">{{p.n}} · {{p.cat}}</span><span class="wd-t">{{p.name}}</span>'
    '<div class="wd-more"><div><p>{{p.desc}}</p><div style="display: flex; gap: 10px; align-items: center; flex-wrap: wrap">' + STATUS + OPEN_BTN + '</div></div></div></div></sc-for></div>'
    '<div class="wd-stage"><div class="wd-laptop"><div class="wd-screen"><sc-for list="{{ wk.items }}" as="p" hint-placeholder-count="4"><div class="wd-sl {{p.tOn}}">' + media() + '</div></sc-for></div><span class="wd-base"></span></div>'
    '<div class="wd-phone"><div class="wd-pscreen"><sc-for list="{{ wk.items }}" as="p" hint-placeholder-count="4"><div class="wd-sl {{p.tOn}}">' + media('mcls') + '</div></sc-for></div></div></div>'
    '</div></sc-if>\n'
)
PHONE += (
    '<sc-if value="{{ wk.v4 }}" hint-placeholder-val="{{ false }}"><div class="wgp-track">'
    '<sc-for list="{{ wk.items }}" as="p" hint-placeholder-count="4"><article class="wgp-card">'
    '<div class="wb-media">' + media('mcls') + '</div><span class="wb-shade"></span>'
    '<div class="wb-top">' + STATUS + '<sc-if value="{{p.open}}" hint-placeholder-val="{{ true }}"><span class="wb-arrow" aria-hidden="true">' + ARROW + '</span></sc-if></div>'
    '<div class="wb-body"><span class="wb-n">{{p.n}} · {{p.cat}}</span><h3 class="wb-t">{{p.name}}</h3><p class="wb-d">{{p.desc}}</p></div>'
    '<sc-if value="{{p.open}}" hint-placeholder-val="{{ true }}"><a class="wb-link" href="{{p.href}}" target="_blank" rel="noopener" aria-label="{{p.openLabel}}: {{p.name}}"></a></sc-if>'
    '</article></sc-for></div></sc-if>\n'
    '<sc-if value="{{ wk.v5 }}" hint-placeholder-val="{{ false }}"><div class="wxp-list">'
    '<sc-for list="{{ wk.items }}" as="p" hint-placeholder-count="4"><article class="wxp" tabindex="0">'
    '<div class="wb-media">' + media() + '</div><span class="wb-shade"></span>'
    '<div class="wxp-head"><span class="wi-n" style="color: #C8FF3D">{{p.n}}</span><span class="wi-t">{{p.name}}</span><span style="margin-left: auto">' + STATUS + '</span></div>'
    '<div class="wx-open"><span class="wb-n">{{p.cat}}</span><p class="wb-d">{{p.desc}}</p><div style="display: flex">' + OPEN_BTN + '</div></div>'
    '</article></sc-for></div></sc-if>\n'
    '<sc-if value="{{ wk.v6 }}" hint-placeholder-val="{{ false }}"><div style="display: flex; flex-direction: column; gap: 14px"><div class="wdp-tabs">'
    '<sc-for list="{{ wk.items }}" as="p" hint-placeholder-count="4"><button type="button" class="wdp-tab {{p.tOn}}" aria-pressed="{{p.tPressed}}" onClick="{{p.pick}}">{{p.name}}</button></sc-for></div>'
    '<div class="wdp-stage"><div class="wd-laptop"><div class="wd-screen"><sc-for list="{{ wk.items }}" as="p" hint-placeholder-count="4"><div class="wd-sl {{p.tOn}}">' + media() + '</div></sc-for></div><span class="wd-base"></span></div>'
    '<div class="wd-phone"><div class="wd-pscreen"><sc-for list="{{ wk.items }}" as="p" hint-placeholder-count="4"><div class="wd-sl {{p.tOn}}">' + media('mcls') + '</div></sc-for></div></div></div>'
    '<sc-for list="{{ wk.items }}" as="p" hint-placeholder-count="4"><sc-if value="{{p.tShow}}" hint-placeholder-val="{{ false }}"><div class="wk-in" style="display: flex; flex-direction: column; gap: 10px"><span style="display: flex; gap: 8px; align-items: center">' + STATUS + '<span class="wi-cat" style="font-size: 13px">{{p.cat}}</span></span>'
    '<b style="font: 700 26px/1.1 \'Space Grotesk\', \'Hind Siliguri\', sans-serif; letter-spacing: -.03em">{{p.name}}</b><span class="wi-d" style="font-size: 14px">{{p.desc}}</span><div style="display: flex">' + OPEN_BTN + '</div></div></sc-if></sc-for>'
    '</div></sc-if>\n'
)
HDR_D = '<sc-if value="{{ wk.h1 }}" hint-placeholder-val="{{ false }}"><div class="wkh"><div style="display: flex; flex-direction: column; gap: 18px"><span class="wkh-eb"><i></i>{{t.workEyebrow}}</span><h2 class="wkh-t">{{t.workTitle}}<sup>({{wk.total}})</sup></h2></div><div class="wkh-tabs" role="group" aria-label="Filter projects"><sc-for list="{{ wk.filters }}" as="f" hint-placeholder-count="3"><button type="button" class="wkh-tab" aria-pressed="{{f.on}}" onClick="{{f.pick}}">{{f.label}}<b>{{f.count}}</b></button></sc-for></div></div></sc-if>\n<sc-if value="{{ wk.h2 }}" hint-placeholder-val="{{ false }}"><div class="wkh" style="align-items: flex-end"><div style="display: flex; flex-direction: column; gap: 16px"><span style="font-size: 13px; font-weight: 600; letter-spacing: .16em; color: #8A8A93">{{t.workEyebrow}}</span><h2 class="wkh-t" style="font-size: 76px">{{wk.titleA}} <em>{{wk.titleB}}</em></h2></div><div style="display: flex; flex-direction: column; gap: 20px; align-items: flex-start"><p class="wkh-sub">{{wk.sub}}</p><div class="wkh-pills" role="group" aria-label="Filter projects"><sc-for list="{{ wk.filters }}" as="f" hint-placeholder-count="3"><button type="button" class="wkh-pill" aria-pressed="{{f.on}}" onClick="{{f.pick}}">{{f.label}}<b>{{f.count}}</b></button></sc-for></div></div></div></sc-if>\n<sc-if value="{{ wk.h3 }}" hint-placeholder-val="{{ false }}"><div class="wkh wkh-c"><span class="wkh-eb"><i></i>{{t.workEyebrow}}</span><h2 class="wkh-t">{{wk.titleA}} <em>{{wk.titleB}}</em></h2><p class="wkh-sub" style="margin-top: -4px">{{wk.sub}}</p><div class="wkh-seg" role="group" aria-label="Filter projects"><sc-for list="{{ wk.filters }}" as="f" hint-placeholder-count="3"><button type="button" aria-pressed="{{f.on}}" onClick="{{f.pick}}">{{f.label}}<b>{{f.count}}</b></button></sc-for></div></div></sc-if>\n'
HDR_P = '<sc-if value="{{ wk.h1 }}" hint-placeholder-val="{{ false }}"><div class="wkhp"><span class="wkh-eb"><i></i>{{t.workEyebrow}}</span><h2 class="wkh-t">{{t.workTitle}}<sup>({{wk.total}})</sup></h2><div class="wkh-tabs" role="group" aria-label="Filter projects"><sc-for list="{{ wk.filters }}" as="f" hint-placeholder-count="3"><button type="button" class="wkh-tab" aria-pressed="{{f.on}}" onClick="{{f.pick}}">{{f.label}}<b>{{f.count}}</b></button></sc-for></div></div></sc-if>\n<sc-if value="{{ wk.h2 }}" hint-placeholder-val="{{ false }}"><div class="wkhp"><span style="font-size: 11px; font-weight: 600; letter-spacing: .16em; color: #8A8A93">{{t.workEyebrow}}</span><h2 class="wkh-t">{{wk.titleA}} <em>{{wk.titleB}}</em></h2><p class="wkh-sub">{{wk.sub}}</p><div class="wkh-pills" role="group" aria-label="Filter projects"><sc-for list="{{ wk.filters }}" as="f" hint-placeholder-count="3"><button type="button" class="wkh-pill" aria-pressed="{{f.on}}" onClick="{{f.pick}}">{{f.label}}<b>{{f.count}}</b></button></sc-for></div></div></sc-if>\n<sc-if value="{{ wk.h3 }}" hint-placeholder-val="{{ false }}"><div class="wkhp wkh-c"><span class="wkh-eb"><i></i>{{t.workEyebrow}}</span><h2 class="wkh-t">{{wk.titleA}} <em>{{wk.titleB}}</em></h2><p class="wkh-sub">{{wk.sub}}</p><div class="wkh-seg" role="group" aria-label="Filter projects"><sc-for list="{{ wk.filters }}" as="f" hint-placeholder-count="3"><button type="button" aria-pressed="{{f.on}}" onClick="{{f.pick}}">{{f.label}}<b>{{f.count}}</b></button></sc-for></div></div></sc-if>\n'

JS = r'''
  wkVals(work, bn, st) {
    const L = (en, b) => (bn ? b : en);
    let wv = st.wv; try { if (wv === undefined) wv = window.__webboWv; } catch (e) {} if (wv === undefined) wv = __WV__;
    const CAT = { '01': L('Creator', 'ক্রিয়েটর'), '02': L('Event', 'ইভেন্ট'), '03': L('Online shop', 'অনলাইন শপ'), '04': L('Café', 'ক্যাফে') };
    const items = (work || []).map((p, k) => {
      const live = !!p.real && !!p.link, priv = !!p.real && !p.link, open = !!p.href && p.href !== '#work' && !priv;
      return { n: p.n, k: String(k), name: p.name, desc: p.desc, url: p.url, fcls: p.fcls, mcls: p.mcls, chips: p.chips, href: p.href,
        cat: CAT[p.n] || '', status: live ? L('Live', 'লাইভ') : (priv ? L('Private client', 'প্রাইভেট ক্লায়েন্ট') : L('Concept demo', 'কনসেপ্ট ডেমো')),
        stCls: live ? 'live' : '', stDot: live ? '#28C840' : (priv ? '#8A8A93' : '#FEBC2E'),
        open, priv, openLabel: live ? L('Visit site', 'সাইট দেখুন') : L('Open demo', 'ডেমো দেখুন'),
        rowHref: open ? p.href : '#work', target: open ? '_blank' : '_self', icon: open ? '↗' : '•',
        big: (k % 4 === 0 || k % 4 === 3) ? 'big' : '', d: (0.06 + k * 0.1).toFixed(2) + 's',
        top: (120 + k * 26) + 'px', topP: (76 + k * 14) + 'px', z: String(10 + k),
        spot: (e) => { const el = e.currentTarget, r = el.getBoundingClientRect(); if (!r.width) return; el.style.setProperty('--mx', (e.clientX - r.left) + 'px'); el.style.setProperty('--my', (e.clientY - r.top) + 'px'); } };
    });
    let wh = st.wh; try { if (wh === undefined) wh = window.__webboWh; } catch (e) {} if (wh === undefined) wh = __WH__;
    const n = items.length || 1, wt = Math.min(st.wt || 0, n - 1);
    items.forEach((it, k) => { it.tOn = k === wt ? 'on' : ''; it.tPressed = k === wt ? 'true' : 'false'; it.tShow = k === wt; it.pick = () => { this.wkLast = Date.now(); this.setState({ wt: k }); }; });
    const CNT = __CNT__;
    const filters = (this.wkFilters || []).map((f, i) => Object.assign({}, f, { count: String(CNT[i] || 0).padStart(2, '0') }));
    return { v0: wv === 0, v1: wv === 1, v2: wv === 2, v3: wv === 3, v4: wv === 4, v5: wv === 5, v6: wv === 6, items, n,
      h0: wh === 0, h1: wh === 1, h2: wh === 2, h3: wh === 3, filters, total: String(CNT[0]).padStart(2, '0'),
      titleA: L('Selected', 'বাছাই করা'), titleB: L('work', 'কাজ'), sub: L('Live sites for real clients, and concept demos that show what we can build.', 'আসল ক্লায়েন্টদের লাইভ সাইট, আর আমরা কী বানাতে পারি তা দেখাতে কনসেপ্ট ডেমো।'),
      still: st.wkH ? 'still' : '', hold: () => { this.wkHold = true; this.setState({ wkH: true }); }, free: () => { this.wkHold = false; this.wkLast = Date.now(); this.setState({ wkH: false }); },
      follow: (e) => { const el = e.currentTarget, r = el.getBoundingClientRect(); const f = el.querySelector('.wi-float'); if (!f || !r.width) return;
        const x = Math.min(r.width - 440, Math.max(0, e.clientX - r.left + 36)), y = e.clientY - r.top - 130; f.style.setProperty('--fx', x + 'px'); f.style.setProperty('--fy', y + 'px'); } };
  }
  wkMount() {
    try { this.wkEv = (e) => { if (e && e.detail !== undefined) { this.setState({ wv: e.detail }); setTimeout(() => this.wkScroll && this.wkScroll(), 60); } }; window.addEventListener('webbo-wv', this.wkEv);
      this.wkEvH = (e) => { if (e && e.detail !== undefined) this.setState({ wh: e.detail }); }; window.addEventListener('webbo-wh', this.wkEvH); } catch (e) {}
    // showcase tabs move on by themselves every 6s unless the visitor is pointing at them
    this.wkLast = Date.now();
    this.wkTimer = setInterval(() => { try { const n = this.wkN || 4; if (this.wkHold || document.hidden || Date.now() - this.wkLast < 5900) return; let wv = this.state.wv; try { if (wv === undefined) wv = window.__webboWv; } catch (e) {} if (wv === undefined) wv = __WV__; if (wv !== 6) return; const sec = document.getElementById('work'); if (sec) { const r = sec.getBoundingClientRect(); if (r.bottom < 0 || r.top > window.innerHeight) return; } this.wkLast = Date.now(); this.setState({ wt: ((this.state.wt || 0) + 1) % n }); } catch (e) {} }, 500);
    // stacked cards: the card underneath shrinks and darkens a little as the next one slides over it
    const tick = () => { this.wkRaf = 0; try { document.querySelectorAll('[data-wg]').forEach((el) => { const stg = el.querySelector('.wg-stage'), tr = el.querySelector('.wg-track'); if (!stg || !tr) return;
      const extra = Math.max(0, tr.scrollWidth - stg.clientWidth); const h = Math.round(window.innerHeight + extra); if (el.style.height !== h + 'px') el.style.height = h + 'px';
      const r = el.getBoundingClientRect(); const p = extra ? Math.max(0, Math.min(1, -r.top / extra)) : 0; tr.style.transform = 'translate3d(' + (-p * extra).toFixed(1) + 'px,0,0)'; el.style.setProperty('--wgp', p.toFixed(4)); }); } catch (e) {}
      try { const wraps = document.querySelectorAll('[data-ws]'); wraps.forEach((w) => { const cs = w.children; for (let i = 0; i < cs.length; i++) { const c = cs[i], nx = cs[i + 1]; if (!nx) { c.style.transform = ''; c.style.setProperty('--dim', '0'); continue; }
      const a = c.getBoundingClientRect(), b = nx.getBoundingClientRect(); const h = a.height || 1; const p = Math.max(0, Math.min(1, 1 - (b.top - a.top) / h));
      c.style.transform = p > 0 ? 'scale(' + (1 - p * 0.06).toFixed(4) + ')' : ''; c.style.setProperty('--dim', (p * 0.55).toFixed(3)); } }); } catch (e) {} };
    this.wkScroll = () => { if (!this.wkRaf) this.wkRaf = requestAnimationFrame(tick); };
    window.addEventListener('scroll', this.wkScroll, { passive: true }); window.addEventListener('resize', this.wkScroll);
    setTimeout(() => this.wkScroll(), 80);
  }
  wkUnmount() { try { clearInterval(this.wkTimer); window.removeEventListener('webbo-wh', this.wkEvH); window.removeEventListener('webbo-wv', this.wkEv); window.removeEventListener('scroll', this.wkScroll); window.removeEventListener('resize', this.wkScroll); cancelAnimationFrame(this.wkRaf); } catch (e) {} }
'''


import re as _re
_src = open('/home/claude/webbo-build/orig/Main.dc.html').read()
_P = _src[_src.index('    const P = ['):_src.index('    const FL = [')]
_rows = [l for l in _P.split('\n') if l.strip().startswith("{ n: '")]
_real = sum(1 for l in _rows if 'real: true' in l)
CNT = '[%d, %d, %d]' % (len(_rows), _real, len(_rows) - _real)

def drop_block(t, key):
    """remove every <sc-if value="{{ key }}"> ... </sc-if> block, nested sc-ifs included"""
    open_tag = '<sc-if value="{{ ' + key + ' }}"'
    while open_tag in t:
        i = t.index(open_tag); j = i; depth = 0
        while True:
            o = t.find('<sc-if', j); c = t.find('</sc-if>', j)
            if o != -1 and o < c: depth += 1; j = o + 6
            else:
                depth -= 1; j = c + len('</sc-if>')
                if depth == 0: break
        if t[j:j + 1] == '\n': j += 1
        t = t[:i] + t[j:]
    return t


def prune(sec):
    for k in range(7):
        if k != WV: sec = drop_block(sec, 'wk.v%d' % k)
    for k in range(4):
        if k != WH: sec = drop_block(sec, 'wk.h%d' % k)
    return sec

def patch(name, phone):
    p = OUT + name
    s = open(p).read()
    assert 'wkVals(' not in s, name + ' already patched'
    s = s.replace('</style>\n</helmet>', CSS + '\n</style>\n</helmet>', 1)
    # the page wrapper clipped with overflow:hidden, which stops sticky cards; clip keeps the same look and lets them stick
    root = "system-ui, sans-serif; overflow: hidden\">"
    if root in s: s = s.replace(root, "system-ui, sans-serif; overflow: hidden; overflow: clip\">", 1)
    a = s.index('<section id="work"'); b = s.index('</section>', a)
    sec = s[a:b]
    if not phone:
        h0 = sec.index('    <div style="position: relative; display: flex; align-items: flex-end; justify-content: space-between; gap: 24px; flex-wrap: wrap">')
        h1 = sec.index('    <div style="position: relative; display: grid; grid-template-columns: repeat(2, minmax(0, 1fr)); gap: 28px; margin-top: 48px; perspective: 1400px">')
        sec = sec[:h0] + '    <sc-if value="{{ wk.h0 }}" hint-placeholder-val="{{ false }}">\n' + sec[h0:h1] + '    </sc-if>\n' + HDR_D + sec[h1:]
        g = sec.index('    <div style="position: relative; display: grid; grid-template-columns: repeat(2, minmax(0, 1fr)); gap: 28px; margin-top: 48px; perspective: 1400px">')
        e = sec.rindex('    </div>\n', 0, len(sec)) + len('    </div>\n')
        old = sec[g:e]
        assert old.count('<sc-for list="{{ work }}"') == 1
        sec = sec[:g] + '    <sc-if value="{{ wk.v0 }}" hint-placeholder-val="{{ false }}">\n' + old + '    </sc-if>\n' + DESK + sec[e:]
    else:
        h0 = sec.index('    <span style="font-size: 11px; font-weight: 600; letter-spacing: .16em; color: #8A8A93">{{t.workEyebrow}}</span>')
        h1 = sec.index('    <sc-for list="{{ work }}"')
        sec = sec[:h0] + '    <sc-if value="{{ wk.h0 }}" hint-placeholder-val="{{ false }}"><div style="display: flex; flex-direction: column; gap: 18px">\n' + sec[h0:h1] + '    </div></sc-if>\n' + HDR_P + sec[h1:]
        g = sec.index('    <sc-for list="{{ work }}" as="p" hint-placeholder-count="4"><article class="cin"')
        e = sec.index('</article></sc-for>\n', g) + len('</article></sc-for>\n')
        sec = sec[:g] + '    <sc-if value="{{ wk.v0 }}" hint-placeholder-val="{{ false }}">\n' + sec[g:e] + '    </sc-if>\n' + PHONE + sec[e:]
    if PRUNE: sec = prune(sec)
    s = s[:a] + sec + s[b:]
    s = s.replace('class Component extends DCLogic {\n', 'class Component extends DCLogic {\n' + JS.replace('__WV__', str(WV)).replace('__WH__', str(WH)).replace('__CNT__', CNT), 1)
    s = s.replace('  componentDidMount() {\n', '  componentDidMount() {\n    this.wkMount();\n', 1)
    s = s.replace('  componentWillUnmount() { ', '  componentWillUnmount() { this.wkUnmount(); ', 1)
    k = s.index('  renderVals() {'); r = s.index('    return R;', k)
    s = s[:r] + "    this.wkFilters = R.filters; R.wk = this.wkVals(R.work, this.state.lang === 'bn', this.state); this.wkN = R.wk.n;\n" + s[r:]
    open(p, 'w').write(s)
    print(name, len(s))


patch('Main.dc.html', False)
patch('HomePhone.dc.html', True)
