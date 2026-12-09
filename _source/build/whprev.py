"""Live preview of the Work section header styles (switchable). Restores the live canvas files after."""
import os, subprocess
B = '/home/claude/webbo-build/'
OUTD = '/home/claude/whprev/'
def run(*a, env=None):
    subprocess.run(['python3'] + list(a), cwd=B, check=True, stdout=subprocess.DEVNULL, env=env)
src = open(B + 'build.py').read()
run('bgmock.py'); run('hero_live.py'); run('work_alt.py', env=dict(os.environ, KEEP_H='1', WH='4')); run('intro_logo.py'); run('blackhole.py')
g = {}; exec(src.split("\npage('index.html'")[0], g); g['OUT'] = OUTD
os.makedirs(OUTD, exist_ok=True)
g['page']('index.html', 'Webbo · Work header options', '', [('HomePhone.dc.html', '(max-width: 767px)', 'HomeComp', False), ('Main.dc.html', None, 'HomeComp', True)], '')
p = OUTD + 'index.html'; s = open(p).read()
# skip the intro and jump straight to the Work section
s = s.replace('<head>', '<head>\n<script>try{localStorage.setItem("webbo-intro-seen","1")}catch(e){}var q=new URLSearchParams(location.search);window.__webboWh=+(q.get("h")||7);</script>', 1)
bar = '''
<div id="wl-bar" role="group" aria-label="Work header options"><span class="t">Header</span>
<a data-v="7">Big number</a><a data-v="8">Marquee</a><a data-v="9">Status dots</a><a data-v="10">Folder tabs</a><span class="d"></span><a data-v="4">Editorial</a><a data-v="5">Stats</a><a data-v="6">Switch</a><a data-v="3">Current</a></div>
<script>(function(){var c=+(new URLSearchParams(location.search).get("h")||7);document.querySelectorAll("#wl-bar a").forEach(function(a){var v=+a.dataset.v;a.className=v===c?"on":"";a.href="?h="+v;});
function go(){var w=document.getElementById("work");if(w){w.scrollIntoView();}else setTimeout(go,100);}setTimeout(go,400);})();</script>
<style>
#wl-bar{position:fixed;left:50%;bottom:14px;transform:translateX(-50%);z-index:2147483000;display:flex;align-items:center;gap:5px;padding:7px 8px 7px 14px;border-radius:999px;background:rgba(9,9,11,.94);border:1px solid rgba(200,255,61,.45);box-shadow:0 14px 40px rgba(0,0,0,.55);font:600 13px Inter,system-ui,sans-serif;color:#A6A6AE;white-space:nowrap}
#wl-bar .t{margin-right:6px}#wl-bar .d{width:1px;height:22px;background:#2E2E36;margin:0 4px}
#wl-bar a{display:inline-grid;place-items:center;height:34px;padding:0 13px;border-radius:999px;border:1px solid #2E2E36;background:#141419;color:#F4F4F0;font:700 13px 'Space Grotesk',Inter,sans-serif;text-decoration:none}
#wl-bar a.on{background:#C8FF3D;color:#0B0B0E;border-color:#C8FF3D}
@media (max-width:767px){#wl-bar{left:8px;right:76px;transform:none;padding:6px;overflow-x:auto}#wl-bar .t,#wl-bar .d{display:none}#wl-bar a{height:30px;padding:0 9px;font-size:11.5px}}
</style>
'''
assert s.count('</body>') == 1
s = s.replace('</body>', bar + '</body>')
open(p, 'w').write(s)
print('preview', len(s))
run('bgmock.py'); run('hero_live.py'); run('work_alt.py'); run('intro_logo.py'); run('blackhole.py')
print('restored')
