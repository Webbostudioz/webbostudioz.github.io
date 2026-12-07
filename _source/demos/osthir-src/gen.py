import json, base64, html, re
from PIL import Image
import numpy as np

REF = '/home/claude/runway-ref'
OUT = '/home/claude/rwbuild/site/index.html'
esc = lambda s: html.escape(s, quote=True)
money = lambda v: '৳' + f'{round(v):,}'

# look: (key, name, model file number, description, products [(id, name, type, price, legend, sizes, img-part, new)])
TOP = ['S', 'M', 'L', 'XL']
WAIST = ['28', '30', '32', '34', '36']
SHOE = ['40', '41', '42', '43', '44', '45']
LOOKS = [
  ('bndthK', 'The City Edit', 1, 'A charcoal knit and easy denim.', [
    ('charcoal-crew-knit', 'Charcoal Crew Knit', 'Knitwear', 2450, 'Size', TOP, 'top', False),
    ('wide-blue-denim', 'Wide Blue Denim', 'Denim', 2650, 'Waist', WAIST, 'bottom', False),
    ('grey-runner', 'Grey Runner', 'Footwear', 4200, 'Shoe size (EU)', SHOE, 'shoes', False)]),
  ('XckgG6', 'Gallery Opening', 5, 'A clean white tee and relaxed denim.', [
    ('heavy-white-tee', 'Heavy White Tee', 'Tees', 1150, 'Size', TOP, 'top', False),
    ('washed-wide-denim', 'Washed Wide Denim', 'Denim', 2850, 'Waist', WAIST, 'bottom', True),
    ('two-tone-court', 'Two-tone Court Sneaker', 'Footwear', 3900, 'Shoe size (EU)', SHOE, 'shoes', False)]),
  ('rLfAhC', 'Weekend Market', 4, 'Olive knitwear. A grounded palette.', [
    ('olive-rib-knit', 'Olive Rib Knit', 'Knitwear', 2650, 'Size', TOP, 'top', False),
    ('brown-canvas-trouser', 'Brown Canvas Trouser', 'Trousers', 2350, 'Waist', WAIST, 'bottom', True),
    ('tan-trail-boot', 'Tan Trail Boot', 'Footwear', 4800, 'Shoe size (EU)', SHOE, 'shoes', False)]),
  ('FKg67q', 'Studio Day', 6, 'Black, white and laid-back denim.', [
    ('boxy-black-tee', 'Boxy Black Tee', 'Tees', 1150, 'Size', TOP, 'top', False),
    ('pale-wide-denim', 'Pale Wide Denim', 'Denim', 2650, 'Waist', WAIST, 'bottom', False),
    ('white-low-sneaker', 'White Low Sneaker', 'Footwear', 3600, 'Shoe size (EU)', SHOE, 'shoes', False)]),
  ('8KREEE', 'Dhanmondi Evening', 3, 'Rust layers. A tailored perspective.', [
    ('rust-crew-knit', 'Rust Crew Knit', 'Knitwear', 2450, 'Size', TOP, 'top', False),
    ('grey-wide-denim', 'Grey Wide Denim', 'Denim', 2650, 'Waist', WAIST, 'bottom', False),
    ('black-leather-shoe', 'Black Leather Shoe', 'Footwear', 4500, 'Shoe size (EU)', SHOE, 'shoes', False)]),
  ('N3bfm9', 'Sunday Grey', 2, 'A grey crew and your favourite denim.', [
    ('grey-crew-sweatshirt', 'Grey Crew Sweatshirt', 'Sweatshirts', 1850, 'Size', TOP, 'top', False),
    ('light-wash-denim', 'Light Wash Denim', 'Denim', 2650, 'Waist', WAIST, 'bottom', False),
    ('off-white-court', 'Off-white Court Sneaker', 'Footwear', 3900, 'Shoe size (EU)', SHOE, 'shoes', False)]),
]

# pins from the cut-out's own alpha (x,y as % of the 9:16 figure box)
def pins_for(m):
    im = Image.open(f'{REF}/original-look-{m}.webp')
    A = np.array(im.getchannel('A')) > 40
    H, W = A.shape
    def cx(y0, y1):
        ys, xs = np.nonzero(A[int(y0*H):int(y1*H)])
        return xs.mean() / W * 100
    out = []
    # top: chest, slightly left of centre so the tooltip has room
    out.append((round(cx(.22, .40) - 2, 1), 31.0))
    out.append((round(cx(.58, .70), 1), 63.0))
    # shoes: the right-most foot
    band = A[int(.955*H):int(.99*H)]
    cols = np.nonzero(band.any(0))[0]
    # split feet at the widest gap
    gaps = np.diff(cols); g = gaps.argmax()
    right = cols[g+1:] if gaps[g] > 6 else cols[len(cols)//2:]
    out.append((round(right.mean() / W * 100, 1), 96.0))
    return out

MODEL = 'img/model-{}-640.webp'
MODEL_L = 'img/model-{}-1080.webp'
SIZES = '(min-width: 1800px) 540px, (min-width: 750px) 420px, 320px'
IMGH = {'top': 500, 'bottom': 500, 'shoes': 500}

items, seen = [], {}
vid = 7401000000
for li, (key, name, m, desc, prods) in enumerate(LOOKS):
    for p in prods:
        pid = p[0]
        if pid in seen: continue
        vs = []
        for s in p[5]:
            vid += 1; vs.append({'id': vid, 'a': True, 'o': [s]})
        seen[pid] = {'id': pid, 'name': p[1], 'type': p[2], 'price': p[3], 'legend': p[4], 'sizes': p[5], 'image': f'img/p{m}-{p[6]}.webp', 'variants': vs}
        items.append(seen[pid])
catalog = {'looks': [{'name': l[1], 'description': l[3], 'image': MODEL_L.format(l[2]), 'products': [p[0] for p in l[4]]} for l in LOOKS], 'items': items}

def model_img(m, name, extra=''):
    return (f'<img src="{MODEL.format(m)}" srcset="{MODEL.format(m)} 640w, {MODEL_L.format(m)} 1080w" sizes="{SIZES}" '
            f'loading="eager" decoding="async" width="1100" height="1956" draggable="false" data-model-image alt="{esc(name)}"{extra}>')

def figure(m, name, inner):
    return f'<span class="rw__shadow"></span><div class="rw__figure" style="--rw-ar:0.5625"><div class="rw__art">{model_img(m, name)}{inner}</div></div>'

bodies, heroes, ticks, panels = [], [], [], []
for i, (key, name, m, desc, prods) in enumerate(LOOKS):
    N = f'{i+1:02d}'
    label = f'Look {i+1}: {name}'
    bodies.append(f'<div class="rw__model" data-rw-model data-index="{i}" aria-hidden="true">{figure(m, name, f"<button class=\"rw__hit\" type=\"button\" data-rw-go=\"{i}\" aria-label=\"{esc(label)}\" tabindex=\"-1\"></button>")}</div>')
    pins = pins_for(m)
    pin_html = ''.join(
        f'<button class="rw__pin" type="button" data-rw-pin="{n+1}" data-tip="{esc(p[1])}" style="left:{x}%;top:{y}%;--pi:{n+1}" aria-label="{n+1}: {esc(p[1])}" tabindex="-1"><span class="rw__pin-dot">{n+1}</span></button>'
        for n, (p, (x, y)) in enumerate(zip(prods, pins)))
    zoom = f'<button class="rw__zoom" type="button" data-rw-zoom aria-label="View look: {esc(name)}" tabindex="-1"></button>'
    heroes.append(f'<div class="rw__hero{" is-on" if i == 0 else ""}" data-rw-hero data-index="{i}" data-name="{esc(name)}" data-label="{esc(label)}" data-probe="{MODEL.format(m)}"><div class="rw__morph">{figure(m, name, zoom + "<div class=\"rw__pins\">" + pin_html + "</div>")}</div></div>')
    ticks.append(f'<button class="rw__tick" type="button" data-rw-tick="{i}" aria-current="{"true" if i == 0 else "false"}" aria-label="{esc(label)}"><span class="rw__tick-bar"></span><span class="rw__tick-label">{N}<span class="rw__tick-name">&nbsp;&nbsp;{esc(name)}</span></span></button>')
    rows = []
    total = 0
    for n, p in enumerate(prods, 1):
        it = seen[p[0]]; total += it['price']
        pid = f'Picker-{key}-{n}'; rname = f'Opt-{key}-{n}-1'
        pills = ''.join(f'<label class="rw__pill"><input type="radio" name="{rname}" value="{esc(s)}" data-rw-option="0"{" checked" if j == 0 else ""}><span class="rw__pill-label">{esc(s)}</span></label>' for j, s in enumerate(it['sizes']))
        variants = json.dumps(it['variants'], separators=(',', ':'))
        tag = '<span class="rw__tag"><span class="rw__tag-text">New</span></span>' if p[7] else ''
        rows.append(f'''<li class="rw__item" data-rw-card="{n}" style="--i:{n}" data-title="{esc(it['name'])}">{tag}<a class="rw__media" href="#{key}" data-rw-open tabindex="-1" aria-hidden="true"><img src="{it['image']}" loading="lazy" decoding="async" alt="" width="400" height="500"><span class="rw__num">{n}</span></a><div class="rw__info"><span class="rw__type">OSTHIR · {esc(it['type'])}</span><button class="rw__name" type="button" data-rw-open>{esc(it['name'])}</button><span class="rw__price"><span>{money(it['price'])}</span></span></div><button class="rw__add" type="button" data-rw-add aria-expanded="false" aria-controls="{pid}" aria-label="Add to bag: {esc(it['name'])}" data-added-label="Added to bag: {esc(it['name'])}"><svg class="rw__i-plus" width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.3" aria-hidden="true"><path d="M12 4v16M4 12h16"/></svg><svg class="rw__i-check" width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M4.5 12.5l5 5L19.5 7"/></svg><svg class="rw__i-spin" width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.5" stroke-linecap="round" aria-hidden="true"><path d="M12 3a9 9 0 1 1-9 9"/></svg></button><div class="rw__picker" id="{pid}" data-rw-picker hidden><div class="rw__picker-head"><img src="{it['image']}" alt="" width="160" height="200" loading="lazy"><div><span class="rw__picker-title">{esc(it['name'])}</span><span class="rw__picker-price">{money(it['price'])}</span></div><button class="rw__pick-close" type="button" data-rw-pick-close aria-label="Close size picker"><svg width="16" height="16" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.5" aria-hidden="true"><path d="M5 5l14 14M19 5L5 19"/></svg></button></div><fieldset class="rw__opt"><legend class="rw__opt-name">{esc(it['legend'])}</legend><div class="rw__values">{pills}</div></fieldset><button class="rw__confirm" type="button" data-rw-confirm><span data-rw-confirm-label data-add="Add to bag">Add to bag</span><span class="rw__sr"> — {esc(it['name'])}</span></button><script type="application/json" data-rw-variants>{variants}</script></div></li>''')
    bundle = round(total * 0.9 / 10) * 10
    panels.append(f'''<div class="rw__look-panel{" is-in" if i == 0 else ""}" data-rw-panel="{i}"{"" if i == 0 else " hidden"}><div class="rw__mhead"><span class="rw__mhead-title">{esc(name)}</span><span class="rw__label">3 pieces</span></div><ul class="rw__items" role="list">{"".join(rows)}</ul><div class="rw__bundle has-rule"><p class="rw__msg" data-rw-msg role="status" aria-live="polite"></p><div class="rw__bundle-row"><div class="rw__bundle-copy"><span class="rw__bundle-title">Complete the look</span><span class="rw__bundle-note">Bundle all 3 and save 10%</span></div><div class="rw__bundle-price"><s>{money(total)}</s><strong>{money(bundle)}</strong></div></div><button class="rw__cta" type="button" data-rw-all><span class="rw__cta-add">Add full look to bag</span><span class="rw__cta-m">Add full look — {money(bundle)}</span><span class="rw__cta-done">Full look in your bag</span><svg class="rw__i-arrow" width="22" height="12" viewBox="0 0 26 14" fill="none" stroke="currentColor" stroke-width="1.4" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M1 7h24M19 1l6 6-6 6"/></svg><svg class="rw__i-spin" width="16" height="16" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" aria-hidden="true"><path d="M12 3a9 9 0 1 1-9 9"/></svg></button></div><template data-rw-pieces-text>3 pieces</template></div>''')

css = open('/home/claude/rwbuild/style.css').read().replace('__INTER__', base64.b64encode(open(f'{REF}/inter-600.woff2', 'rb').read()).decode())
js = open('/home/claude/rwbuild/app.js').read().replace('__CATALOG__', json.dumps(catalog, ensure_ascii=False, separators=(',', ':')))
word = open('/home/claude/rwbuild/osthir-word.svg').read().replace('<svg ', '<svg aria-hidden="true" focusable="false" ')

TOKENS = ('--rw-c-stage:#ffffff;--rw-c-panel:#ffffff;--rw-c-text:#151413;--rw-c-muted:#66625c;--rw-c-accent:#0e0e0e;--rw-c-on-accent:#ffffff;--rw-c-line:#c8c8c8;--rw-card:#DFDFDF;'
          '--rw-hf:var(--font-heading--family, inherit);--rw-hw:400;--rw-h-d:46px;--rw-h-m:24px;--rw-sub-d:12px;--rw-sub-m:12px;--rw-eyebrow-d:11px;--rw-eyebrow-m:10px;--rw-label-d:10px;--rw-label-m:9px;'
          '--rw-chip-d:17px;--rw-chip-m:18px;--rw-ph-d:18px;--rw-ph-m:16px;--rw-pt-size-d:13px;--rw-pt-size-m:12px;--rw-price-d:12px;--rw-price-m:12px;--rw-opt-d:11px;--rw-opt-m:11px;--rw-total-d:16px;--rw-total-m:16px;'
          '--rw-thumb-d:92px;--rw-thumb-m:62px;--rw-tag-top:18px;--rw-tag-left:0px;--rw-thumb-radius:0px;--rw-morph:900ms;--rw-bar-r:20px;--rw-panel-w:380px;--rw-panel-pad-d:32px;--rw-radius:0px;--rw-max:none;--rw-speed:5s;--rw-ax:40%;'
          '--rw-btn-radius:0px;--rw-pill-radius:30px;--rw-add-radius:20px')

page = f'''<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<meta name="theme-color" content="#ffffff">
<title>OSTHIR · Try the Look (Webbo concept demo)</title>
<meta name="description" content="Six looks, styled head to toe. Explore the runway, open a look, and tap a pin to see the piece.">
<meta name="robots" content="noindex">
<link rel="icon" href="../assets/favicon.svg" type="image/svg+xml">
<link rel="preload" as="image" href="{MODEL.format(LOOKS[0][2])}" fetchpriority="high">
<style>{css}</style>
</head>
<body>
<header class="site-header">
  <a href="./" class="brand" aria-label="OSTHIR home">{word}</a>
  <nav aria-label="Main navigation">
    <a class="nav-home" href="./">Home</a>
    <a href="./" aria-current="page">Runway</a>
    <a class="webbo" href="https://webbostudioz.github.io/"><i></i><span class="w-long">Concept demo by Webbo</span><span class="w-short">Webbo demo</span></a>
  </nav>
  <button id="open-bag" type="button" aria-label="Open bag"><svg width="22" height="24" viewBox="0 0 24 26" fill="none" stroke="currentColor" stroke-width="1.3" aria-hidden="true"><path d="M4 8h16l1 16H3L4 8zM8 8V6a4 4 0 0 1 8 0v2"/></svg><span data-cart-count>0</span></button>
</header>
<main>
<runway-section id="osthir-runway" class="rw rw--add-icon rw--popup rw--list has-dividers has-border" data-feel="balanced" data-blur="true" data-mblur="true" data-style="ring" data-mstyle="classic" data-fit="true" data-height-mode="original" data-height-vh="100" data-mheight-mode="custom" data-mheight-vh="109" data-reflect="false" data-autoplay="true" data-speed="5000" data-after-add="stay" data-bundle-code="" data-msg-choose="Pick a size for: [items]" data-msg-error="Couldn’t add to bag. Please try again." data-msg-soldout="Sold out" style="{TOKENS}">
<div class="rw__sticky"><div class="rw__grid">
<div class="rw__left">
  <div class="rw__head"><div class="rw__intro"><h2 class="rw__title">Try the Look.</h2><p class="rw__sub">Six looks, styled head to toe. Tap a pin to see the piece.</p></div><span class="rw__sr" aria-live="polite" aria-atomic="true" data-rw-live></span></div>
  <div class="rw__stage" data-rw-stage tabindex="0" role="region" aria-roledescription="carousel" aria-label="Try the Look. — use arrow keys or swipe to change look">
    <div class="rw__actors" data-rw-actors>{"".join(bodies)}</div>
    <div class="rw__heroes" data-rw-heroes>{"".join(heroes)}</div>
    <span class="rw__sweep"></span>
    <span class="rw__cursor" data-rw-cursor><span class="rw__cursor-in"><span class="rw__cursor-label rw__cursor-drag">Drag</span><span class="rw__cursor-label rw__cursor-view">View</span></span></span>
    <span class="rw__walk"><span class="rw__walk-line"></span></span>
  </div>
  <div class="rw__controls">
    <button class="rw__icon" type="button" data-rw-prev aria-label="Previous look"><svg width="26" height="14" viewBox="0 0 26 14" fill="none" stroke="currentColor" stroke-width="1.3" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M25 7H1M7 1L1 7l6 6"/></svg></button>
    <div class="rw__ticks">{"".join(ticks)}</div>
    <button class="rw__icon rw__auto" type="button" data-rw-auto aria-pressed="false" aria-label="Autoplay"><svg class="rw__i-play" width="14" height="14" viewBox="0 0 24 24" fill="currentColor" aria-hidden="true"><path d="M7 4.5v15l12.5-7.5z"/></svg><svg class="rw__i-pause" width="14" height="14" viewBox="0 0 24 24" fill="currentColor" aria-hidden="true"><path d="M6.5 4.5h3.5v15H6.5zM14 4.5h3.5v15H14z"/></svg></button>
    <button class="rw__icon" type="button" data-rw-next aria-label="Next look"><svg width="26" height="14" viewBox="0 0 26 14" fill="none" stroke="currentColor" stroke-width="1.3" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M1 7h24M19 1l6 6-6 6"/></svg></button>
  </div>
  <div class="rw__lb" data-rw-lb data-word="Look" role="region" aria-label="View look" aria-hidden="true">
    <div class="rw__lb-stage" data-rw-lb-stage></div>
    <div class="rw__lb-top"><p class="rw__lb-cap"><span class="rw__lb-kicker" data-rw-lb-kicker></span><span class="rw__lb-name" data-rw-lb-name></span></p><button class="rw__lb-close" type="button" data-rw-zoom-close aria-label="Close"><svg width="16" height="16" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.5" aria-hidden="true"><path d="M5 5l14 14M19 5L5 19"/></svg></button></div>
    <p class="rw__lb-hint">Tap a dot to shop the piece</p>
  </div>
</div>
<aside class="rw__panel has-rule" aria-label="In this look"><div class="rw__panel-inner">
  <div class="rw__panel-head"><h3 class="rw__panel-title">In this look</h3><span class="rw__label" data-rw-pieces>3 pieces</span></div>
  {"".join(panels)}
</div></aside>
</div></div>
</runway-section>
</main>
<dialog id="bag-dialog" aria-labelledby="bag-title">
  <div class="bag-heading"><h2 id="bag-title">Your bag</h2><button id="close-bag" type="button" aria-label="Close bag">×</button></div>
  <p class="bag-note">A demo bag for the OSTHIR concept. Nothing is ordered or paid here.</p>
  <div id="bag-items"></div>
  <p id="bag-total"></p>
  <button id="checkout-bag" type="button" disabled>Checkout</button>
  <p class="bag-pay">bKash · Nagad · Visa / Mastercard · Cash on delivery</p>
</dialog>
<div id="bag-status" role="status" aria-live="polite"></div>
<script>{js}</script>
</body>
</html>
'''
open(OUT, 'w').write(page)
print('ok', len(page), [pins_for(l[2]) for l in LOOKS][:2])
