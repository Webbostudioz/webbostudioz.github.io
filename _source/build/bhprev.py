"""Live preview of the real black hole + blast styles (intro D, Switch logo). Restores the live canvas files after."""
import os, subprocess
B = '/home/claude/webbo-build/'
OUTD = '/home/claude/bhprev/'
def run(*a, env=None):
    subprocess.run(['python3'] + list(a), cwd=B, check=True, stdout=subprocess.DEVNULL, env=env)
src = open(B + 'build.py').read()
for LS in ('forged', 'thrown'):
  run('bgmock.py'); run('hero_live.py'); run('work_alt.py'); run('intro_logo.py', env=dict(os.environ, IV='E', LOGO='switch', LSTYLE=LS)); run('blackhole.py')
  g = {}; exec(src.split("\npage('index.html'")[0], g); g['OUT'] = OUTD
  os.makedirs(OUTD + LS, exist_ok=True)
  g['page'](LS + '/index.html', 'Webbo · Black hole options', '', [('HomePhone.dc.html', '(max-width: 767px)', 'HomeComp', False), ('Main.dc.html', None, 'HomeComp', True)], '../')
  p = OUTD + LS + '/index.html'; s = open(p).read()
  head = '''<script>try{localStorage.removeItem("webbo-intro-seen")}catch(e){}
  (function(){var q=new URLSearchParams(location.search);window.__webboBH={pal:q.get("pal")||"gold",blast:q.get("blast")||"nova",sky:q.get("sky")||"plain",off:q.get("old")==="1"};})();</script>'''
  s = s.replace('<head>', '<head>\n' + head, 1)
  bar = '''
  <div id="bh-bar" role="group" aria-label="Black hole options">
    <div class="r"><span class="t">Hole</span><a data-k="pal" data-v="gold">Real (warm)</a><a data-k="pal" data-v="lime">Real (lime)</a><a data-k="old" data-v="1">Old one</a></div>
    <div class="r"><span class="t">Letters</span><a data-k="ls" data-v="forged">Forged</a><a data-k="ls" data-v="thrown">Thrown</a></div>
  <div class="r"><span class="t">Blast</span><a data-k="blast" data-v="nova">Supernova</a><a data-k="blast" data-v="quasar">Quasar jets</a><a data-k="blast" data-v="power">Power-on</a></div>
    <div class="r"><span class="t">Sky</span><a data-k="sky" data-v="plain">Plain</a><a data-k="sky" data-v="nebula">Nebula</a><a data-k="sky" data-v="aurora">Aurora</a><a data-k="sky" data-v="reveal">Reveal</a><button type="button" onclick="location.reload()">↻ Replay</button></div>
  </div>
  <script>(function(){var q=new URLSearchParams(location.search),c={pal:q.get("pal")||"gold",blast:q.get("blast")||"nova",old:q.get("old")||"0",sky:q.get("sky")||"plain",ls:"''' + LS + '''"};
  document.querySelectorAll("#bh-bar a").forEach(function(a){var k=a.dataset.k,v=a.dataset.v,n={pal:c.pal,blast:c.blast,old:"0",ls:c.ls,sky:c.sky};
  if(k==="old"){n.old="1";}else{n[k]=v;}
  var on=k==="old"?c.old==="1":(c.old!=="1"&&c[k]===v);if(k==="blast")on=c.blast===v;if(k==="ls")on=c.ls===v;if(k==="sky")on=c.sky===v;a.className=on?"on":"";
  a.href="../"+n.ls+"/?pal="+n.pal+"&blast="+n.blast+"&sky="+n.sky+(n.old==="1"?"&old=1":"");});})();</script>
  <style>
  #bh-bar{position:fixed;left:50%;bottom:14px;transform:translateX(-50%);z-index:2147483000;display:flex;flex-direction:column;gap:6px;padding:8px 10px 8px 14px;border-radius:22px;background:rgba(9,9,11,.94);border:1px solid rgba(200,255,61,.45);box-shadow:0 14px 40px rgba(0,0,0,.55);font:600 13px Inter,system-ui,sans-serif;color:#A6A6AE;white-space:nowrap}
  #bh-bar .r{display:flex;align-items:center;gap:5px}#bh-bar .t{width:46px}
  #bh-bar a,#bh-bar button{display:inline-grid;place-items:center;height:34px;padding:0 12px;border-radius:999px;border:1px solid #2E2E36;background:#141419;color:#F4F4F0;font:700 13px 'Space Grotesk',Inter,sans-serif;text-decoration:none;cursor:pointer}
  #bh-bar a.on{background:#C8FF3D;color:#0B0B0E;border-color:#C8FF3D}#bh-bar button{margin-left:6px;border-color:rgba(200,255,61,.5);color:#C8FF3D}
  @media (max-width:767px){#bh-bar{left:6px;right:70px;transform:none;padding:6px 7px;gap:4px}#bh-bar .t{width:34px;font-size:10px}#bh-bar a,#bh-bar button{height:28px;padding:0 7px;font-size:10.5px}#bh-bar button{margin-left:2px}}
  </style>
  '''
  assert s.count('</body>') == 1
  s = s.replace('</body>', bar + '</body>')
  open(p, 'w').write(s)
  print('preview', len(s))
open(OUTD + 'index.html', 'w').write('<!doctype html><meta charset="utf-8"><title>Webbo · Black hole options</title><script>location.replace("forged/"+location.search)</script><a href="forged/">Open</a>')
run('bgmock.py'); run('hero_live.py'); run('work_alt.py')
print('restored')
