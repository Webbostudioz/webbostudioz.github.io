import sys, inspect, json
sys.path.insert(0, '/home/claude/webbo-build')
import logos, logos2

src = inspect.getsource(logos.board).replace("if kind == 'L2'", "if kind == 'N1'")
ns = dict(vars(logos))
ns['MARKS'] = {k: (v[0], v[1], v[2]) for k, v in logos2.MARKS.items()}
ns['lockup'] = lambda kind, ink, acc, anim=True, bg=logos.DARK, uid='x': logos2.MARKS[kind][2](ink, acc, anim, bg)
ns['icon'] = lambda kind, ink, acc, bg, anim=True, uid='i': logos2.MARKS[kind][3](ink, acc, bg)
ns['CSS'] = logos.CSS + '''
.lg-draw{animation:lgd 3.6s ease-in-out infinite;transform-box:fill-box;transform-origin:center}@keyframes lgd{0%,100%{transform:none}50%{transform:scale(.9)}}
.lg-pop{animation:lgo 3.2s cubic-bezier(.34,1.56,.64,1) infinite;transform-box:fill-box;transform-origin:center}@keyframes lgo{0%,100%{transform:none}50%{transform:scale(1.07)}}
.lg-sel{animation:lgs2 3.4s ease-in-out infinite}@keyframes lgs2{0%,100%{opacity:1}50%{opacity:.35}}
.lg-knob{animation:lgk 3.4s cubic-bezier(.65,0,.35,1) infinite}@keyframes lgk{0%,12%{transform:translateX(-302px)}34%,100%{transform:none}}
'''
exec(src, ns)
for i, k in enumerate(logos2.MARKS):
    ns['board'](k, i + 1)

p = '/home/claude/webbo-canvas/project/canvas.json'
c = json.load(open(p))
if not any(pg['id'] == 'logos2' for pg in c['pages']):
    c['pages'].insert([pg['id'] for pg in c['pages']].index('logos'), {'id': 'logos2', 'name': 'Logo ideas · round 2'})
for i, (k, v) in enumerate(logos2.MARKS.items()):
    c['boards'][f'Logo{k}.dc.html'] = {'x': (i % 2) * 1520, 'y': (i // 2) * 1060, 'w': 1440, 'h': 980,
                                       'title': f'Logo {k} · {v[0]}' + (' (my pick)' if k == 'N1' else ''), 'page': 'logos2'}
json.dump(c, open(p, 'w'), ensure_ascii=False, indent=1)
print('ok')
