import sys, subprocess, os
from playwright.sync_api import sync_playwright
# usage: shoot.py still|video  n  fmt
mode, n, f = sys.argv[1], sys.argv[2], sys.argv[3]
W, H = (1080, 1920) if f == 'story' else (1080, 1080)
SET = "(t) => { document.getAnimations().forEach((a) => { a.pause(); a.currentTime = t; }); }"
with sync_playwright() as p:
    b = p.chromium.launch(executable_path="/usr/bin/google-chrome")
    pg = b.new_page(viewport={'width': W, 'height': H})
    errs = []; pg.on('pageerror', lambda e: errs.append(str(e)[:200]))
    pg.goto(f'file:///home/claude/posters/p{n}-{f}.html'); pg.evaluate("document.fonts.ready"); pg.wait_for_timeout(1500)
    if mode == 'still':
        pg.evaluate(f"({SET})(5200)"); pg.wait_for_timeout(200)
        pg.screenshot(path=f'/home/claude/posters/out/webbo-poster-{n}-{f}.png')
    else:
        fps, dur = 30, 8
        tmp = f'/home/claude/posters/out/.webbo-poster-{n}-{f}.part.mp4'
        ff = subprocess.Popen(['ffmpeg', '-loglevel', 'error', '-y', '-f', 'image2pipe', '-framerate', str(fps), '-c:v', 'mjpeg', '-i', '-', '-c:v', 'libx264', '-crf', '18', '-preset', 'veryfast', '-pix_fmt', 'yuv420p', '-movflags', '+faststart', '-f', 'mp4', tmp], stdin=subprocess.PIPE)
        for i in range(fps * dur):
            pg.evaluate(f"({SET})({i * 1000 / fps})")
            ff.stdin.write(pg.screenshot(type='jpeg', quality=92))
        ff.stdin.close(); rc = ff.wait()
        if rc == 0: os.replace(tmp, f'/home/claude/posters/out/webbo-poster-{n}-{f}.mp4')
        print('rc', rc)
    print(n, f, errs)
    b.close()
