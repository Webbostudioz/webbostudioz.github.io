import sys; sys.path.insert(0,'/home/claude/webbo-build')
from logos2 import *
FD='/tmp/fontdl/'
def og_html(kind):
    inner, vb = MARKS[kind][2](INK, LIME, False, DARK)
    ic = MARKS[kind][3](INK, LIME, '#141418')
    return f'''<!doctype html><html><head><meta charset="utf-8"><style>
@font-face{{font-family:SG;src:url(file://{FD}fontsource-space-grotesk-5.3.1/files/space-grotesk-latin-500-normal.woff2)}}
@font-face{{font-family:IN;src:url(file://{FD}fontsource-inter-5.3.1/files/inter-latin-500-normal.woff2)}}
html,body{{margin:0}}
.c{{width:1200px;height:630px;position:relative;overflow:hidden;background:#09090B;font-family:SG}}
.g{{position:absolute;inset:0;background:radial-gradient(55% 70% at 50% 0%,rgba(200,255,61,.16),rgba(200,255,61,0) 60%),radial-gradient(50% 60% at 0% 100%,rgba(200,255,61,.07),rgba(200,255,61,0) 70%)}}
.grid{{position:absolute;inset:0;background-image:linear-gradient(rgba(255,255,255,.045) 1px,transparent 1px),linear-gradient(90deg,rgba(255,255,255,.045) 1px,transparent 1px);background-size:60px 60px;-webkit-mask-image:radial-gradient(70% 90% at 50% 40%,#000,transparent 80%)}}
.mid{{position:absolute;left:0;right:0;top:0;bottom:90px;display:flex;flex-direction:column;align-items:center;justify-content:center;gap:56px}}
.logo{{display:flex;justify-content:center}}
.logo svg{{display:block;overflow:visible}}
.tag{{font-size:46px;letter-spacing:-.02em;color:#F4F4F0;font-weight:500}}
.tag span{{color:#8E8E97}}
.foot{{position:absolute;left:0;right:0;bottom:58px;display:flex;justify-content:center;gap:40px;align-items:center;font-family:IN;font-size:22px;color:#8E8E97}}
.dot{{display:inline-block;width:10px;height:10px;border-radius:50%;background:#C8FF3D;margin-right:12px;vertical-align:2px}}
.ic{{position:absolute;right:84px;top:70px;width:120px;height:120px}}
</style></head><body><div class="c"><div class="g"></div><div class="grid"></div>
<div class="mid"><div class="logo"><svg viewBox="{vb}">{inner}</svg></div>
<div class="tag">Web design &amp; development <span>studio</span></div></div>
<script>(()=>{{const s=document.querySelector('.logo svg');const g=s.getBBox();s.setAttribute('viewBox',`${{g.x}} ${{g.y}} ${{g.width}} ${{g.height}}`);const a=g.width/g.height;let w=560,h=w/a;if(h>128){{h=128;w=h*a}}s.style.width=w+'px';s.style.height=h+'px';}})()</script>
<div class="foot"><span><span class="dot"></span>Websites built to grow your business</span><span style="color:#55555E">·</span><span>webbostudioz.github.io</span></div>
</div></body></html>'''
if __name__=='__main__':
    from playwright.sync_api import sync_playwright
    kinds=sys.argv[1:] or list(MARKS)
    with sync_playwright() as p:
        b=p.chromium.launch(executable_path="/usr/bin/google-chrome"); pg=b.new_page(viewport={'width':1200,'height':630})
        for k in kinds:
            open(f'/home/claude/og/og-{k}.html','w').write(og_html(k))
            pg.goto(f'file:///home/claude/og/og-{k}.html'); pg.wait_for_timeout(600)
            pg.screenshot(path=f'/home/claude/og/og-{k}.png')
        b.close()
