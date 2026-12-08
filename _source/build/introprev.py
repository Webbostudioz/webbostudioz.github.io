import os, subprocess, json
B = '/home/claude/webbo-build/'
OUTD = '/home/claude/introprev/'
NAMES = {'A': 'Lands in the menu', 'B': 'Crowns the headline', 'C': 'Giant watermark', 'D': 'Switch flicks on first'}
def run(*a, env=None):
    subprocess.run(['python3'] + list(a), cwd=B, check=True, stdout=subprocess.DEVNULL, env=env)
src = open(B + 'build.py').read()
for iv in 'ABCD':
    for logo in ('switch', 'dot'):
        env = dict(os.environ, IV=iv, LOGO=logo)
        run('bgmock.py'); run('hero_live.py'); run('work_alt.py'); run('intro_logo.py', env=env)
        g = {}; exec(src.split("\npage('index.html'")[0], g); g['OUT'] = OUTD
        d = '%s-%s' % (iv.lower(), logo); os.makedirs(OUTD + d, exist_ok=True)
        g['page'](d + '/index.html', 'Webbo · Intro %s (%s logo)' % (iv, logo), '', [('HomePhone.dc.html', '(max-width: 767px)', 'HomeComp', False), ('Main.dc.html', None, 'HomeComp', True)], '../')
        p = OUTD + d + '/index.html'; s = open(p).read()
        bar = '''
<div id="iv-bar" role="group" aria-label="Intro options">
  <div class="r"><span class="t">Intro</span>''' + ''.join('<a href="../%s-%s/" class="%s" title="%s">%s</a>' % (k.lower(), logo, 'on' if k == iv else '', NAMES[k], k) for k in 'ABCD') + '''<span class="d">''' + NAMES[iv] + '''</span></div>
  <div class="r"><span class="t">Logo</span><a href="../%s-switch/" class="%s">Switch</a><a href="../%s-dot/" class="%s">Old dot</a><button type="button" onclick="location.reload()">↻ Replay</button></div>
</div>
<style>
#iv-bar{position:fixed;left:50%%;bottom:14px;transform:translateX(-50%%);z-index:2147483000;display:flex;flex-direction:column;gap:6px;padding:8px 10px 8px 14px;border-radius:22px;background:rgba(9,9,11,.94);border:1px solid rgba(200,255,61,.45);box-shadow:0 14px 40px rgba(0,0,0,.55);font:600 13px Inter,system-ui,sans-serif;color:#A6A6AE;white-space:nowrap}
#iv-bar .r{display:flex;align-items:center;gap:5px}#iv-bar .t{width:44px}
#iv-bar a,#iv-bar button{display:inline-grid;place-items:center;min-width:34px;height:34px;padding:0 11px;border-radius:999px;border:1px solid #2E2E36;background:#141419;color:#F4F4F0;font:700 13px 'Space Grotesk',Inter,sans-serif;text-decoration:none;cursor:pointer}
#iv-bar a.on{background:#C8FF3D;color:#0B0B0E;border-color:#C8FF3D}#iv-bar button{margin-left:6px;border-color:rgba(200,255,61,.5);color:#C8FF3D}
#iv-bar .d{margin-left:6px;color:#F4F4F0;font-weight:500}
@media (max-width:767px){#iv-bar{left:8px;right:76px;transform:none;padding:6px 8px;gap:4px}#iv-bar .d{display:none}#iv-bar .t{width:34px;font-size:10px}#iv-bar a,#iv-bar button{min-width:30px;height:30px;padding:0 8px;font-size:11px}}
</style>
''' % (iv.lower(), 'on' if logo == 'switch' else '', iv.lower(), 'on' if logo == 'dot' else '')
        s = s.replace('<head>', '<head>\n<script>try{localStorage.removeItem("webbo-intro-seen")}catch(e){}</script>', 1)
        assert s.count('</body>') == 1
        s = s.replace('</body>', bar + '</body>')
        open(p, 'w').write(s)
        print(d, len(s))
open(OUTD + 'index.html', 'w').write('<!doctype html><meta charset="utf-8"><title>Webbo · Intro options</title><script>location.replace("a-switch/")</script><a href="a-switch/">Open the intro options</a>')
# put the source files back the way the live site has them
run('bgmock.py'); run('hero_live.py'); run('work_alt.py')
print('restored')
