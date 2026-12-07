import sys, json
from playwright.sync_api import sync_playwright
res={}
with sync_playwright() as pw:
    b=pw.chromium.launch(executable_path='/usr/bin/google-chrome', args=['--no-sandbox'])
    for path in ('', 'osthir/', 'moyna/'):
        for name,vp,mob in (('desk',{'width':1440,'height':900},False),('phone',{'width':390,'height':844},True)):
            ctx=b.new_context(viewport=vp, is_mobile=mob, has_touch=mob, device_scale_factor=1)
            pg=ctx.new_page(); errs=[]
            pg.on('console', lambda m: m.type=='error' and errs.append(m.text[:200]))
            pg.on('pageerror', lambda e: errs.append('PAGEERR '+str(e)[:300]))
            pg.goto('http://127.0.0.1:8790/'+path, wait_until='networkidle'); pg.wait_for_timeout(1500)
            h=pg.evaluate('document.documentElement.scrollHeight'); n=pg.evaluate('document.querySelectorAll("#app *").length')
            tag=(path.strip('/') or 'home')+'-'+name
            pg.screenshot(path='/tmp/s-%s.png'%tag)
            res[tag]={'h':h,'nodes':n,'errs':errs[:5]}
            ctx.close()
    b.close()
print(json.dumps(res,indent=1,ensure_ascii=False))
