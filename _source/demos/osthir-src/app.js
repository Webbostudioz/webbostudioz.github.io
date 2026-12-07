(() => {
'use strict';
const CATALOG = __CATALOG__;
const reduce = matchMedia('(prefers-reduced-motion: reduce)').matches;
const clamp = (v, a, b) => Math.min(b, Math.max(a, v));
const money = v => '৳' + Math.round(v).toLocaleString('en-US');
const wait = ms => new Promise(r => setTimeout(r, ms));

/* ---------- toast ---------- */
const statusEl = document.getElementById('bag-status');
let toastT = 0;
function toast(msg) {
  if (!statusEl) return;
  statusEl.textContent = msg;
  statusEl.classList.add('is-on');
  clearTimeout(toastT);
  toastT = setTimeout(() => statusEl.classList.remove('is-on'), 2500);
}

/* ---------- styling bag (local only) ---------- */
const Bag = (() => {
  const KEY = 'osthir-styling-bag-v1';
  const byVariant = new Map();
  for (const it of CATALOG.items) for (const v of it.variants) byVariant.set(v.id, { item: it, v });
  let entries = [];
  try {
    const raw = JSON.parse(localStorage.getItem(KEY) || '[]');
    if (Array.isArray(raw)) entries = raw.filter(e => e && Number.isSafeInteger(e.id) && Number.isSafeInteger(e.quantity) && e.quantity >= 1 && e.quantity <= 20 && byVariant.has(e.id)).slice(0, 50);
  } catch (e) { entries = []; }
  const save = () => { try { localStorage.setItem(KEY, JSON.stringify(entries)); } catch (e) {} };
  const dlg = document.getElementById('bag-dialog');
  const list = document.getElementById('bag-items');
  const total = document.getElementById('bag-total');
  const checkout = document.getElementById('checkout-bag');

  function render() {
    const count = entries.reduce((s, e) => s + e.quantity, 0);
    document.querySelectorAll('[data-cart-count]').forEach(el => { el.textContent = count; });
    if (!list) return;
    list.textContent = '';
    if (!entries.length) {
      const p = document.createElement('p');
      p.className = 'bag-note';
      p.textContent = 'Your bag is empty. Choose a size beside a piece to save it.';
      list.append(p);
      total.textContent = '';
      checkout.disabled = true;
      return;
    }
    let sum = 0;
    for (const e of entries) {
      const { item, v } = byVariant.get(e.id);
      sum += item.price * e.quantity;
      const row = document.createElement('div'); row.className = 'bag-row';
      const img = document.createElement('img'); img.src = item.image; img.alt = item.name; img.width = 60; img.height = 80;
      const d = document.createElement('div');
      const h = document.createElement('h3'); h.textContent = item.name;
      const p = document.createElement('p'); p.textContent = `${item.legend} ${v.o[0]} · Quantity ${e.quantity} · ${money(item.price)}`;
      d.append(h, p);
      const rm = document.createElement('button'); rm.type = 'button'; rm.textContent = '×'; rm.setAttribute('aria-label', 'Remove ' + item.name);
      rm.addEventListener('click', () => { entries = entries.filter(x => x !== e); save(); render(); });
      row.append(img, d, rm);
      list.append(row);
    }
    total.textContent = 'Subtotal ' + money(sum);
    checkout.disabled = false;
  }

  async function add(items) {
    await wait(reduce ? 0 : 420);
    for (const it of items) {
      const m = byVariant.get(it.id);
      if (!m || !m.v.a) throw new Error('Please choose an available size.');
    }
    for (const it of items) {
      const ex = entries.find(e => e.id === it.id);
      if (ex) ex.quantity = Math.min(20, ex.quantity + 1);
      else if (entries.length < 50) entries.push({ id: it.id, quantity: 1 });
    }
    save(); render();
    toast(items.length > 1 ? 'Look saved to your bag' : 'Piece saved to your bag');
  }

  document.getElementById('open-bag')?.addEventListener('click', () => { render(); try { dlg.showModal(); } catch (e) { dlg.setAttribute('open', ''); } });
  document.getElementById('close-bag')?.addEventListener('click', () => dlg.close());
  dlg?.addEventListener('click', e => {
    const r = dlg.getBoundingClientRect();
    if (e.target === dlg && (e.clientX < r.left || e.clientX > r.right || e.clientY < r.top || e.clientY > r.bottom)) dlg.close();
  });
  checkout?.addEventListener('click', () => toast('Demo only. On the real OSTHIR site this opens bKash, Nagad or card checkout.'));
  render();
  return { add };
})();

/* ---------- runway section ---------- */
class RunwaySection extends HTMLElement {
  connectedCallback() {
    if (this._on) return;
    this._on = true;
    this.setup();
  }
  disconnectedCallback() { if (this._on) this.teardown(); this._on = false; }

  setup() {
    const q = s => this.querySelector(s), qa = s => [...this.querySelectorAll(s)];
    const ds = this.dataset;
    this.speed = +ds.speed || 5000;
    this.blurOn = ds.blur === 'true';
    this.msgChoose = ds.msgChoose || 'Pick a size for: [items]';
    this.msgError = ds.msgError || 'Couldn’t add to bag. Please try again.';
    this.K = 95; this.C = 2 * Math.sqrt(95);
    this.stage = q('[data-rw-stage]');
    this.actors = q('[data-rw-actors]');
    this.heroes = qa('[data-rw-hero]');
    this.ticks = qa('[data-rw-tick]');
    this.panels = qa('[data-rw-panel]');
    this.live = q('[data-rw-live]');
    this.pieces = q('[data-rw-pieces]');
    this.autoBtn = q('[data-rw-auto]');
    this.lb = q('[data-rw-lb]');
    this.lbStage = q('[data-rw-lb-stage]');
    this.lbKicker = q('[data-rw-lb-kicker]');
    this.lbName = q('[data-rw-lb-name]');
    this.lbClose = q('[data-rw-zoom-close]');
    this.panelEl = q('.rw__panel');
    this.cursor = q('[data-rw-cursor]');

    const orig = qa('[data-rw-model]');
    this.n = orig.length;
    this.N = this.n * Math.ceil(8 / this.n);
    for (let a = this.n; a < this.N; a++) {
      const c = orig[a % this.n].cloneNode(true);
      c.setAttribute('data-rw-clone', '');
      c.dataset.index = a;
      c.querySelectorAll('img').forEach(i => { i.loading = 'lazy'; i.classList.remove('is-decoded'); });
      this.actors.append(c);
    }
    this.bodies = qa('[data-rw-model]').map((el, a) => ({ el, a, look: a % this.n, hit: el.querySelector('.rw__hit'), w: 0, x: 0, g: 0, v: 0, goal: 0, pg: null, trip: false, from: 0, op: -1, blur: -1, z: null, vis: null, pe: null }));

    // cards & pickers
    this.cards = qa('[data-rw-card]');
    for (const card of this.cards) {
      const pk = card.querySelector('[data-rw-picker]');
      card._picker = pk; pk._card = card;
      card._add = card.querySelector('[data-rw-add]');
      try { card._variants = JSON.parse(pk.querySelector('[data-rw-variants]').textContent); } catch (e) { card._variants = []; }
      this.syncOptions(card, true);
    }

    this.index = 0;
    this.start = reduce ? 0 : 1.15;
    this.target = 0; this.cur = -this.start; this.vel = 0;
    this.still = false; this.dragging = false; this.visible = false;
    this.playing = false; this.engaged = false; this.panelHover = false; this.zoomed = false;
    this.raf = 0; this.last = 0;
    this.classList.add('rw--js');

    this.decodeImages(this);
    this.detectFeet();

    this.measure(true);
    this.bodies.forEach(b => { b.goal = this.wrapN(b.a - this.target); b.pg = b.goal; b.x = b.g = b.goal + this.start; });
    this.setIndex(0, true);

    // listeners
    this.onClick = this.onClick.bind(this);
    this.onChange = this.onChange.bind(this);
    this.onKey = this.onKey.bind(this);
    this.frame = this.frame.bind(this);
    this.addEventListener('click', this.onClick);
    this.addEventListener('change', this.onChange);
    this.addEventListener('keydown', this.onKey);
    this.addEventListener('click', e => {
      if (e.target.closest('.rw__panel') && e.target.closest('button,a,input,select,label') && !e.target.closest('[data-rw-pick-close]')) this.engage();
    });

    this.bindDrag();
    this.bindWheel();
    this.bindCursor();
    this.bindPanelHover();

    this._resize = () => { clearTimeout(this._rt); this._rt = setTimeout(() => this.measure(), 120); };
    addEventListener('resize', this._resize);
    this._ro = new ResizeObserver(() => this._resize());
    this._ro.observe(this.stage);
    this._vis = () => { if (!document.hidden) this.kick(); };
    document.addEventListener('visibilitychange', this._vis);
    this._io = new IntersectionObserver(es => { this.visible = es[0].isIntersecting; if (this.visible) this.kick(); }, { threshold: 0 });
    this._io.observe(this);

    if (reduce) this.classList.add('is-revealed');
    else {
      this._io2 = new IntersectionObserver(es => {
        if (!es[0].isIntersecting) return;
        this._io2.disconnect();
        requestAnimationFrame(() => requestAnimationFrame(() => this.classList.add('is-revealed')));
      }, { threshold: 0, rootMargin: '0px 0px -22% 0px' });
      this._io2.observe(this);
    }

    if (this.dataset.autoplay === 'true' && !reduce) this.play(true);
    else this.play(false);
  }

  teardown() {
    cancelAnimationFrame(this.raf); cancelAnimationFrame(this._craf);
    clearTimeout(this.timer); clearTimeout(this._rt); clearTimeout(this._lbT);
    this._ro?.disconnect(); this._io?.disconnect(); this._io2?.disconnect();
    removeEventListener('resize', this._resize);
    document.removeEventListener('visibilitychange', this._vis);
    this.closeSheet();
    this.host?.remove(); this.host = null;
  }

  wrapN(v) { const N = this.N; return ((v % N) + N) % N; }

  decodeImages(root) {
    root.querySelectorAll('[data-model-image]').forEach(img => {
      if (img.classList.contains('is-decoded')) return;
      const done = () => img.classList.add('is-decoded');
      const go = () => { if (img.decode) img.decode().then(done, () => { if (img.naturalWidth) done(); }); else done(); };
      if (img.complete && img.naturalWidth) go(); else img.addEventListener('load', go, { once: true });
    });
  }

  detectFeet() {
    this.heroes.forEach((hero, i) => {
      const url = hero.dataset.probe;
      if (!url) return;
      const im = new Image();
      im.crossOrigin = 'anonymous';
      im.onload = () => {
        try {
          const w = 48, h = Math.max(1, Math.round(48 * im.naturalHeight / im.naturalWidth));
          const cv = document.createElement('canvas'); cv.width = w; cv.height = h;
          const cx = cv.getContext('2d', { willReadFrequently: true });
          cx.drawImage(im, 0, 0, w, h);
          const d = cx.getImageData(0, 0, w, h).data;
          let last = -1;
          for (let y = h - 1; y >= 0 && last < 0; y--) for (let x = 0; x < w; x++) if (d[(y * w + x) * 4 + 3] > 40) { last = y; break; }
          if (last < 0) return;
          const foot = clamp((h - 1 - last) / h, 0, 0.4).toFixed(4);
          hero.style.setProperty('--rw-foot', foot);
          this.bodies.forEach(b => { if (b.look === i) b.el.style.setProperty('--rw-foot', foot); });
        } catch (e) { /* keep 0 */ }
      };
      im.src = url;
    });
  }

  headerHeight() {
    let h = 0;
    document.querySelectorAll('.site-header').forEach(el => {
      if (el.contains(this)) return;
      const r = el.getBoundingClientRect();
      if (r.height && getComputedStyle(el).display !== 'none') h += r.height;
    });
    return h;
  }

  measure(first) {
    const vw = innerWidth;
    const phone = vw <= 749;
    const modeChanged = phone !== this.phone;
    this.phone = phone;
    this.mode = phone ? 'classic' : 'ring';
    let frameH;
    if (!phone) frameH = Math.max(380, innerHeight - this.headerHeight());
    else {
      if (!this.vh || vw !== this.vw || Math.abs(innerHeight - this.vh) >= 160) { this.vh = innerHeight; this.vw = vw; }
      frameH = this.vh * clamp(109, 50, 120) / 100;
    }
    this.style.setProperty('--rw-frame-h', Math.round(frameH) + 'px');
    const r = this.stage.getBoundingClientRect();
    this.W = r.width; this.H = r.height;
    this.fs = this.mode === 'ring' ? 1.08 : 1;
    this.style.setProperty('--rw-fs', this.fs);
    const mh = this.mode === 'ring' ? Math.max(200, Math.round((this.H - 34 - 18) / 1.08)) : Math.max(200, Math.round(this.H - (phone ? 24 : 36) - 18));
    this.stage.style.setProperty('--rw-model-h', mh + 'px');
    let hx, hy;
    if (this.mode === 'ring') { hx = 0.5 * this.W; hy = 34; }
    else { hx = 0.3 * this.W; hy = 22; }
    this.hx = hx; this.hy = hy;
    this.stage.style.setProperty('--rw-hx', hx + 'px');
    this.stage.style.setProperty('--rw-hy', hy + 'px');
    this.style.setProperty('--rw-ax', (this.W ? (hx / this.W * 100).toFixed(2) : 40) + '%');
    this.bodies.forEach(b => { b.w = b.el.offsetWidth; });
    this.unit = this.mode === 'ring' ? Math.max(phone ? 90 : 120, 0.3 * this.W) : Math.max(90, this.W * 0.32 * 1.6);
    if (modeChanged && !first) {
      if (!phone) this.closeSheet();
      this.bodies.forEach(b => { b.goal = this.wrapN(b.a - this.target); b.pg = b.goal; b.x = b.g = b.goal; b.v = 0; b.trip = false; });
      this.cur = this.target; this.vel = 0;
      this.cards.forEach(c => { if (c.classList.contains('is-picking')) this.closePicker(c); });
    }
    if (this.zoomed) this.sizeLB();
    this.setStill(false);
    this.kick();
  }

  /* ---- placement ---- */
  put(b, x, bottom, s, op, blur, z) {
    const hw = b.w * s / 2;
    if (x + hw < -4 || x - hw > this.W + 4) op = 0;
    b.el.style.transform = `translate3d(${x.toFixed(2)}px,${(-bottom).toFixed(2)}px,0) translateX(-50%) scale(${s.toFixed(4)})`;
    const o = +op.toFixed(3);
    if (o !== b.op) { b.el.style.opacity = o; b.op = o; }
    if (z !== b.z) { b.el.style.zIndex = z; b.z = z; }
    const vis = o < 0.01 ? 'hidden' : '';
    if (vis !== b.vis) { b.el.style.visibility = vis; b.vis = vis; }
    const pe = o < 0.5 ? 'none' : '';
    if (pe !== b.pe) { b.el.style.pointerEvents = pe; b.pe = pe; }
    let bl = this.blurOn ? Math.round(blur * 10) / 10 : 0;
    if (bl <= 0.05) bl = 0;
    if (bl !== b.blur) { b.el.style.filter = bl ? `blur(${bl}px)` : ''; b.blur = bl; }
  }

  renderRing() {
    const { W, H, fs } = this, mob = this.phone;
    const cx = 0.5 * W, R = (mob ? 0.72 : 0.62) * W, P = (mob ? 1.9 : 1.65) * W, floor = H - 34, hor = 0.36 * H;
    const step = 2 * Math.PI / this.N, TAU = 2 * Math.PI;
    for (const b of this.bodies) {
      let ph = ((b.a - this.cur) * step) % TAU;
      if (ph <= -Math.PI) ph += TAU;
      if (ph > Math.PI) ph -= TAU;
      const z = R * (1 - Math.cos(ph));
      const persp = P / (P + z);
      const sl = Math.abs(ph) / step;
      const scale = persp * (1 + (fs - 1) * clamp(1 - sl, 0, 1));
      const x = cx + R * Math.sin(ph) * persp;
      const feet = hor + (floor - hor) * persp;
      const blur = sl <= 1 ? 1.8 * sl : Math.min(1.8 + (sl - 1) * 2, 6.5);
      let op = clamp((Math.cos(ph) + 0.55) / 0.3, 0, 1);
      if (this.still && sl < 0.02) op = 0;
      this.put(b, x, H - feet, scale, op, blur, Math.round(scale * 1000));
    }
  }

  stepClassic(dt) {
    const { K, C, N } = this;
    let settled = true;
    for (const b of this.bodies) {
      const goal = this.wrapN(b.a - this.target);
      if (b.pg !== null && Math.abs(goal - b.pg) > N / 2) { b.trip = true; b.from = b.x; }
      b.pg = goal; b.goal = goal;
      if (reduce) { b.x = b.g = goal; b.v = 0; b.trip = false; continue; }
      const tau = this.dragging ? 0.016 : b.trip ? 0.1 : 0.03 + 0.04 * Math.min(goal, 4);
      b.g += (goal - b.g) * (1 - Math.exp(-dt / tau));
      const h = dt / 3;
      for (let i = 0; i < 3; i++) { const acc = -K * (b.x - b.g) - C * b.v; b.v += acc * h; b.x += b.v * h; }
      if (b.trip && Math.abs(b.x - goal) < 0.02) b.trip = false;
      if (!b.trip && Math.abs(b.x - goal) < 0.0006 && Math.abs(b.v) < 0.0006 && Math.abs(b.g - goal) < 0.0006) { b.x = b.g = goal; b.v = 0; }
      else settled = false;
    }
    return settled;
  }

  renderClassic() {
    const W = this.W;
    const ax = 0.3, ay = 22, sx = 0.32, sy = 22, sr = 0.76, ex = 0.55, d = 4;
    for (const b of this.bodies) {
      let k = b.x, e = -1;
      if (b.trip) {
        const span = b.goal - b.from;
        const u = clamp(Math.abs(b.x - b.from) / Math.max(1e-6, Math.abs(span)), 0, 1);
        if (span > 0) { if (u < 0.5) e = 2 * u * 1.4; else k = b.goal + 2 * (1 - u); }
        else { if (u < 0.5) k = b.from + 2 * u; else e = 2 * (1 - u) * 1.4; }
      } else if (k < 0) e = Math.min(-k, 1.4);
      if (e >= 0) {
        this.put(b, W * (ax - ex * e), ay - 22 * e, 1 + 0.14 * e, Math.max(0, 1 - 1.05 * e), 4 * Math.min(e, 1), 1100);
      } else {
        let op = k <= d - 1 ? 1 - 0.13 * k : Math.max(0, 0.61 * (d - k));
        if (this.still && Math.abs(k) < 0.02) op = 0;
        this.put(b, W * (ax + sx * k), ay + sy * k, Math.pow(sr, k), op, Math.min(0.9 * k, 3.2), 1000 - Math.round(10 * k));
      }
    }
  }

  render() { if (this.mode === 'ring') this.renderRing(); else this.renderClassic(); }

  setStill(v) {
    if (v === this.still) return;
    this.still = v;
    this.classList.toggle('rw--still', v);
  }

  kick() {
    if (this.raf || !this.visible || document.hidden) return;
    this.last = 0;
    this.raf = requestAnimationFrame(this.frame);
  }

  frame(t) {
    this.raf = 0;
    const dt = this.last ? Math.min(0.034, (t - this.last) / 1000) : 1 / 60;
    this.last = t;
    let settled;
    if (this.mode === 'ring') {
      if (reduce) { this.cur = this.target; this.vel = 0; settled = true; }
      else {
        const h = dt / 3;
        for (let i = 0; i < 3; i++) { const acc = -this.K * (this.cur - this.target) - this.C * this.vel; this.vel += acc * h; this.cur += this.vel * h; }
        settled = Math.abs(this.cur - this.target) <= 0.0005 && Math.abs(this.vel) <= 0.0005;
        if (settled) { this.cur = this.target; this.vel = 0; }
      }
    } else settled = this.stepClassic(dt);
    settled = settled && !this.dragging;
    this.setStill(settled);
    this.render();
    if (!settled && this.visible && !document.hidden) this.raf = requestAnimationFrame(this.frame);
  }

  /* ---- index ---- */
  rankOf(a) {
    const T = Math.round(this.target);
    if (this.mode === 'ring') { let k = this.wrapN(a - T); if (k > this.N / 2) k -= this.N; return k; }
    return this.wrapN(a - T);
  }

  updateRanks() {
    const lim = this.mode === 'ring' ? 2 : 3;
    for (const b of this.bodies) {
      const k = this.rankOf(b.a);
      const on = k !== 0 && Math.abs(k) <= lim;
      b.hit.tabIndex = on ? 0 : -1;
      if (on) b.el.removeAttribute('aria-hidden'); else b.el.setAttribute('aria-hidden', 'true');
    }
  }

  setIndex(i, silent) {
    const n = this.n;
    i = ((Math.round(i) % n) + n) % n;
    const changed = i !== this.index;
    this.index = i;
    this.updateRanks();
    this.kick();
    if (changed || silent) {
      if (!silent) {
        this.closeLB();
        if (this.phone) this.closeSheet();
        if (!reduce) { this.stage.classList.remove('is-sweep'); void this.stage.offsetWidth; this.stage.classList.add('is-sweep'); }
        if (this.live) this.live.textContent = this.heroes[i].dataset.label;
      }
      this.style.setProperty('--rw-progress', ((i + 1) / n).toFixed(3));
      this.heroes.forEach((h, j) => {
        h.classList.toggle('was', h.classList.contains('is-on') && j !== i);
        h.classList.toggle('is-on', j === i);
        h.setAttribute('aria-hidden', j === i ? 'false' : 'true');
        const z = h.querySelector('[data-rw-zoom]'); if (z) z.tabIndex = j === i ? 0 : -1;
      });
      this.ticks.forEach((t, j) => { t.setAttribute('aria-current', j === i ? 'true' : 'false'); t.classList.toggle('is-past', j < i); });
      this.panels.forEach((p, j) => { p.hidden = j !== i; if (!silent) p.classList.remove('is-in'); });
      if (!silent) { void this.panels[i].offsetWidth; this.panels[i].classList.add('is-in'); }
      const tpl = this.panels[i].querySelector('template[data-rw-pieces-text]');
      if (this.pieces) {
        this.pieces.textContent = tpl ? tpl.content.textContent.trim() : '';
        if (!silent) { this.pieces.classList.remove('is-swap'); void this.pieces.offsetWidth; this.pieces.classList.add('is-swap'); }
      }
      this.clearHot();
    }
    this.restart();
  }

  moveTo(T) { this.target = T; this.setStill(false); this.setIndex(T); this.kick(); }
  next() { this.moveTo(Math.round(this.target) + 1); }
  prev() { this.moveTo(Math.round(this.target) - 1); }
  go(i) { let d = ((i - this.index) % this.n + this.n) % this.n; if (d > this.n / 2) d -= this.n; this.moveTo(Math.round(this.target) + d); }

  /* ---- autoplay ---- */
  play(on) {
    this.playing = on;
    this.classList.toggle('is-playing', on);
    this.autoBtn?.classList.toggle('is-playing', on);
    this.autoBtn?.setAttribute('aria-pressed', on ? 'true' : 'false');
    this.autoBtn?.setAttribute('aria-label', on ? 'Pause autoplay' : 'Autoplay');
    this.restart();
  }
  restart() {
    clearTimeout(this.timer);
    this.ticks.forEach(t => t.classList.remove('is-run'));
    if (!this.playing) return;
    void this.offsetWidth;
    this.ticks[this.index]?.classList.add('is-run');
    this.timer = setTimeout(() => {
      if (this.playing && this.visible && !this.dragging && !document.hidden && !this.panelHover && !this.zoomed && !this.engaged) this.next();
      else this.restart();
    }, this.speed);
  }
  engage() { if (this.engaged && !this.playing) return; this.engaged = true; this.play(false); }

  /* ---- input ---- */
  bindDrag() {
    const st = this.stage;
    let p = null;
    st.addEventListener('pointerdown', e => {
      if (e.pointerType === 'mouse' && e.button !== 0) return;
      p = { x: e.clientX, y: e.clientY, t: this.target, id: e.pointerId, s: [{ x: e.clientX, time: e.timeStamp }], drag: false, type: e.pointerType };
    });
    st.addEventListener('pointermove', e => {
      if (!p || e.pointerId !== p.id) return;
      if (e.pointerType === 'mouse' && !(e.buttons & 1)) { end(e); return; }
      const dx = e.clientX - p.x, dy = e.clientY - p.y;
      p.s.push({ x: e.clientX, time: e.timeStamp }); if (p.s.length > 6) p.s.shift();
      if (!p.drag) {
        if (Math.abs(dx) > 8 && Math.abs(dx) > 1.2 * Math.abs(dy)) {
          p.drag = true; this.dragging = true; this.classList.add('is-dragging');
          try { st.setPointerCapture(p.id); } catch (err) {}
          this.setStill(false);
        } else if (Math.abs(dy) > 10) { p = null; return; }
        else return;
      }
      this.target = p.t - dx / this.unit;
      this.kick();
    });
    const end = e => {
      if (!p || (e && e.pointerId !== p.id)) return;
      const q = p; p = null;
      if (!q.drag) return;
      this.dragging = false; this.classList.remove('is-dragging');
      try { st.releasePointerCapture(q.id); } catch (err) {}
      const f = q.s[0], l = q.s[q.s.length - 1];
      const vx = l.time > f.time ? (l.x - f.x) / (l.time - f.time) : 0;
      const dx = (e ? e.clientX : l.x) - q.x;
      const sign = -1, from = Math.round(q.t);
      if (this.phone) {
        if (Math.abs(dx) > 30 || Math.abs(vx) > 0.3) this.moveTo(from + sign * (dx > 0 ? 1 : -1));
        else this.moveTo(from);
      } else {
        let i = Math.round(this.target + sign * vx * 160 / this.unit);
        if (i === from && Math.abs(vx) > 0.3) i = from + (vx < 0 ? 1 : -1);
        i = clamp(i, from - 2, from + 2);
        this.moveTo(i);
      }
      this.suppressUntil = performance.now() + 60;
    };
    st.addEventListener('pointerup', end);
    st.addEventListener('pointercancel', end);
    this.addEventListener('click', e => { if (this.suppressUntil && performance.now() < this.suppressUntil) { e.stopPropagation(); e.preventDefault(); } }, true);
  }

  bindWheel() {
    let acc = 0, lock = 0;
    this.stage.addEventListener('wheel', e => {
      if (Math.abs(e.deltaX) <= Math.abs(e.deltaY)) return;
      e.preventDefault();
      if (performance.now() < lock) return;
      acc += e.deltaX;
      if (Math.abs(acc) > 45) { if (acc > 0) this.next(); else this.prev(); acc = 0; lock = performance.now() + 520; }
    }, { passive: false });
  }

  bindCursor() {
    const cur = this.cursor;
    if (!cur) return;
    if (!matchMedia('(hover: hover) and (pointer: fine)').matches) { cur.remove(); this.cursor = null; return; }
    this.classList.add('rw--cursor');
    let x = 0, y = 0, tx = 0, ty = 0, on = false;
    const k = reduce ? 1 : 0.18;
    const loop = () => {
      this._craf = 0;
      x += (tx - x) * k; y += (ty - y) * k;
      if (Math.hypot(tx - x, ty - y) < 0.2) { x = tx; y = ty; }
      cur.style.transform = `translate3d(${x}px,${y}px,0)`;
      if (x !== tx || y !== ty) this._craf = requestAnimationFrame(loop);
    };
    this.stage.addEventListener('pointermove', e => {
      if (e.pointerType !== 'mouse') return;
      const r = this.stage.getBoundingClientRect();
      tx = e.clientX - r.left; ty = e.clientY - r.top;
      if (!on) { x = tx; y = ty; on = true; cur.classList.add('is-on'); }
      const t = e.target;
      cur.classList.toggle('is-view', !this.dragging && !!t.closest('.rw__zoom'));
      cur.classList.toggle('is-link', !this.dragging && !!t.closest('.rw__pin, .rw__hit'));
      if (!this._craf) this._craf = requestAnimationFrame(loop);
    });
    this.stage.addEventListener('pointerleave', () => { on = false; cur.classList.remove('is-on', 'is-link', 'is-view'); });
  }

  bindPanelHover() {
    const pnl = this.panelEl;
    pnl.addEventListener('pointerenter', e => { if (e.pointerType === 'mouse') this.panelHover = true; });
    pnl.addEventListener('pointerleave', e => { if (e.pointerType === 'mouse') { this.panelHover = false; this.restart(); } });
    pnl.addEventListener('pointerover', e => {
      if (e.pointerType !== 'mouse') return;
      const card = e.target.closest('[data-rw-card]');
      if (card && !card.classList.contains('is-hot')) this.hot(+card.dataset.rwCard, false);
    });
    pnl.addEventListener('pointerout', e => {
      if (e.pointerType !== 'mouse') return;
      const card = e.target.closest('[data-rw-card]');
      if (card && !card.contains(e.relatedTarget)) this.clearHot();
    });
  }

  onKey(e) {
    if (e.key === 'Escape') {
      if (this.sheetCard) { const c = this.sheetCard; this.closeSheet(); c._add.focus({ preventScroll: true }); e.preventDefault(); return; }
      if (this.zoomed) { this.closeLB(); e.preventDefault(); }
      return;
    }
    if (e.target === this.stage) {
      if (e.key === 'ArrowRight') { e.preventDefault(); this.next(); }
      else if (e.key === 'ArrowLeft') { e.preventDefault(); this.prev(); }
    }
  }

  onClick(e) {
    const t = e.target;
    const c = s => t.closest(s);
    let el;
    if (c('[data-rw-pick-close]')) { this.closeSheet(); return; }
    if (c('[data-rw-zoom-close]')) { this.closeLB(); return; }
    if (this.zoomed && (t === this.lb || t === this.lbStage)) { this.closeLB(); return; }
    if (c('[data-rw-zoom]')) { this.openLB(); return; }
    if (c('[data-rw-next]')) { this.next(); return; }
    if (c('[data-rw-prev]')) { this.prev(); return; }
    if ((el = c('[data-rw-tick]'))) { this.go(+el.dataset.rwTick); return; }
    if (c('[data-rw-auto]')) { if (!this.playing) this.engaged = false; this.play(!this.playing); return; }
    if ((el = c('[data-rw-pin]'))) { this.engage(); this.hot(+el.dataset.rwPin, true); return; }
    if ((el = c('[data-rw-go]'))) {
      const body = el.closest('[data-rw-model]');
      const k = this.rankOf(+body.dataset.index);
      if (k !== 0 && Math.abs(k) < 6) this.moveTo(Math.round(this.target) + k);
      else if (k === 0) this.openLB();
      return;
    }
    if ((el = c('[data-rw-confirm]'))) { const card = el.closest('[data-rw-picker]')._card; card.dataset.touched = '1'; this.addCards([card], null); return; }
    if ((el = c('[data-rw-add]'))) { const card = el.closest('[data-rw-card]'); this.togglePicker(card); return; }
    if ((el = c('[data-rw-open]'))) { const card = el.closest('[data-rw-card]'); if (!card.classList.contains('is-picking')) this.togglePicker(card); this.hot(+card.dataset.rwCard, false); return; }
    if ((el = c('[data-rw-all]'))) { this.addAll(el.closest('[data-rw-panel]')); return; }
  }

  onChange(e) {
    const pk = e.target.closest('[data-rw-picker]');
    this.engage();
    if (!pk) return;
    const card = pk._card;
    card.dataset.touched = '1';
    this.syncOptions(card, false);
  }

  syncOptions(card, initial) {
    const pk = card._picker;
    const sets = [...pk.querySelectorAll('fieldset.rw__opt')];
    const sel = sets.map(f => (f.querySelector('input:checked') || {}).value);
    const vs = card._variants;
    sets.forEach((f, oi) => {
      f.querySelectorAll('.rw__pill').forEach(pill => {
        const val = pill.querySelector('input').value;
        const ok = vs.some(v => v.a && v.o[oi] === val && v.o.every((o, j) => j === oi || o === sel[j]));
        pill.classList.toggle('is-unavailable', !ok);
      });
    });
    const match = vs.find(v => v.o.every((o, j) => o === sel[j]));
    const btn = pk.querySelector('[data-rw-confirm]');
    const lab = pk.querySelector('[data-rw-confirm-label]');
    const ok = !!(match && match.a);
    btn.disabled = !ok;
    lab.textContent = ok ? lab.dataset.add : (this.dataset.msgSoldout || 'Sold out');
    if (ok) card.dataset.selected = match.id; else delete card.dataset.selected;
  }

  /* ---- hot linking ---- */
  clearHot() { this.querySelectorAll('.is-hot').forEach(x => x.classList.remove('is-hot')); }
  hot(n, scroll) {
    this.clearHot();
    const root = this.zoomed && this.lbModel ? this.lbModel : this.heroes[this.index];
    root?.querySelector(`[data-rw-pin="${n}"]`)?.classList.add('is-hot');
    const card = this.panels[this.index].querySelector(`[data-rw-card="${n}"]`);
    if (!card) return;
    card.classList.add('is-hot');
    if (scroll) this.reveal(card);
  }
  reveal(card) {
    const list = card.parentElement;
    const behavior = reduce ? 'auto' : 'smooth';
    if (list.scrollWidth > list.clientWidth + 1) {
      const cr = card.getBoundingClientRect(), lr = list.getBoundingClientRect();
      list.scrollTo({ left: list.scrollLeft + cr.left - lr.left - 20, behavior });
    } else if (list.scrollHeight > list.clientHeight + 1) {
      list.scrollTo({ top: card.offsetTop - list.offsetTop - 12, behavior });
    } else {
      const r = card.getBoundingClientRect();
      if (r.top < 0 || r.bottom > innerHeight - 140) scrollBy({ top: r.top - 0.3 * innerHeight, behavior });
    }
  }

  /* ---- pickers ---- */
  togglePicker(card) {
    if (card.classList.contains('is-added') || card.classList.contains('is-loading')) return;
    if (card.classList.contains('is-picking')) this.closePicker(card);
    else this.openPicker(card);
  }
  openPicker(card) {
    const pk = card._picker;
    if (this.phone) { this.closeSheet(); this.openSheet(card); }
    else {
      pk.hidden = false;
      pk.classList.remove('is-open'); void pk.offsetWidth; pk.classList.add('is-open');
      this.reveal(card);
    }
    card.classList.add('is-picking');
    card._add.setAttribute('aria-expanded', 'true');
    (pk.querySelector('input:checked') || pk.querySelector('input'))?.focus({ preventScroll: true });
  }
  closePicker(card) {
    if (this.sheetCard === card) { this.closeSheet(); return; }
    card._picker.hidden = true;
    card._picker.classList.remove('is-open');
    card.classList.remove('is-picking');
    if (card._add.hasAttribute('aria-expanded')) card._add.setAttribute('aria-expanded', 'false');
  }
  ensureHost() {
    if (this.host) return this.host;
    const host = document.createElement('div');
    host.className = 'rw-sheet-host';
    const cs = getComputedStyle(this);
    ['--rw-panel', '--rw-text', '--rw-muted', '--rw-line', '--rw-accent', '--rw-on-accent', '--rw-btn-bg', '--rw-btn-fg', '--rw-btn-radius', '--rw-pill-radius', '--rw-bar-r', '--rw-thumb-radius', '--rw-pt-size', '--rw-price', '--rw-opt', '--rw-ease', '--rw-ease-sheet', '--rw-ease-spring'].forEach(v => host.style.setProperty(v, cs.getPropertyValue(v)));
    host.style.fontFamily = cs.fontFamily; host.style.color = cs.color;
    const scrim = document.createElement('button');
    scrim.className = 'rw__pick-scrim'; scrim.type = 'button';
    scrim.setAttribute('data-rw-pick-close', ''); scrim.tabIndex = -1; scrim.setAttribute('aria-hidden', 'true');
    host.append(scrim);
    host.addEventListener('click', this.onClick);
    host.addEventListener('change', this.onChange);
    host.addEventListener('keydown', this.onKey);
    document.body.append(host);
    this.host = host;
    return host;
  }
  openSheet(card) {
    const host = this.ensureHost();
    const pk = card._picker;
    host.append(pk);
    pk.hidden = false;
    this.sheetCard = card;
    this.classList.add('rw--picking');
    requestAnimationFrame(() => host.classList.add('is-open'));
  }
  closeSheet() {
    const card = this.sheetCard;
    if (!card) return;
    this.sheetCard = null;
    const pk = card._picker;
    pk.hidden = true;
    card.append(pk);
    this.host?.classList.remove('is-open');
    this.classList.remove('rw--picking');
    card.classList.remove('is-picking');
    if (card._add.hasAttribute('aria-expanded')) card._add.setAttribute('aria-expanded', 'false');
  }

  msg(panel, text) {
    const m = panel.querySelector('[data-rw-msg]');
    if (!m) return;
    m.textContent = text || '';
    m.classList.remove('is-in');
    if (text) { void m.offsetWidth; m.classList.add('is-in'); }
  }

  async addCards(cards, cta) {
    const panel = cards[0].closest('[data-rw-panel]');
    cards.forEach(c => c.classList.add('is-loading'));
    if (cta) { cta.classList.add('is-loading'); cta.disabled = true; }
    try {
      await Bag.add(cards.map(c => ({ id: +c.dataset.selected, quantity: 1 })));
      cards.forEach(c => this.markAdded(c));
    } catch (err) {
      cards.forEach(c => c.classList.remove('is-loading'));
      this.msg(panel, (err && err.message) || this.msgError);
    } finally {
      if (cta) { cta.classList.remove('is-loading'); cta.disabled = false; }
    }
    this.checkComplete(panel);
  }
  markAdded(card) {
    if (card.classList.contains('is-picking')) this.closePicker(card);
    card.classList.remove('is-loading', 'is-picking');
    card.classList.add('is-added');
    card._add.setAttribute('aria-label', card._add.dataset.addedLabel);
    card._add.removeAttribute('aria-expanded');
    if (!reduce && navigator.vibrate && this.phone) { try { navigator.vibrate(12); } catch (e) {} }
  }
  addAll(panel) {
    const cta = panel.querySelector('[data-rw-all]');
    if (panel.classList.contains('is-complete') || cta.classList.contains('is-loading')) return;
    this.msg(panel, '');
    const cards = [...panel.querySelectorAll('[data-rw-card]')].filter(c => !c.classList.contains('is-added'));
    const ready = cards.filter(c => c.dataset.touched === '1' && c.dataset.selected);
    const pending = cards.filter(c => !ready.includes(c));
    if (ready.length) this.addCards(ready, cta);
    if (pending.length) {
      const list = this.phone ? pending.slice(0, 1) : pending;
      list.forEach(c => { if (!c.classList.contains('is-picking')) this.openPicker(c); });
      if (!this.phone) this.reveal(pending[0]);
      this.msg(panel, this.msgChoose.replace('[items]', pending.map(c => c.dataset.title).join(', ')));
    }
  }
  checkComplete(panel) {
    const cards = [...panel.querySelectorAll('[data-rw-card]')];
    if (cards.length >= 2 && cards.every(c => c.classList.contains('is-added'))) {
      panel.classList.add('is-complete');
      this.msg(panel, '');
    }
  }

  /* ---- popup ---- */
  sizeLB() {
    if (!this.lbModel) return;
    const sr = this.lbStage.getBoundingClientRect();
    const h = Math.max(160, Math.min(sr.height, sr.width / 0.5625));
    this.lbModel.style.setProperty('--rw-model-h', h + 'px');
    this.lbModel.querySelectorAll('img').forEach(i => { i.sizes = Math.round(h * 0.5625) + 'px'; });
  }
  openLB() {
    if (this.zoomed) return;
    this.engage();
    this.clearHot();
    clearTimeout(this._lbT);
    const hero = this.heroes[this.index];
    const wrap = document.createElement('div');
    wrap.className = 'rw__lb-model';
    const fig = hero.querySelector('.rw__figure').cloneNode(true);
    fig.querySelector('[data-rw-zoom]')?.remove();
    fig.querySelectorAll('.rw__pin').forEach(p => { p.tabIndex = 0; });
    fig.querySelectorAll('img').forEach(i => { i.loading = 'eager'; i.classList.add('is-decoded'); });
    wrap.append(hero.querySelector('.rw__shadow').cloneNode(true), fig);
    const foot = hero.style.getPropertyValue('--rw-foot');
    if (foot) wrap.style.setProperty('--rw-foot', foot);
    this.lbStage.textContent = '';
    this.lbStage.append(wrap);
    this.lbModel = wrap;
    this.sizeLB();
    const num = String(this.index + 1).padStart(2, '0');
    this.lbKicker.textContent = (this.lb.dataset.word || 'Look') + ' ' + num;
    this.lbName.textContent = hero.dataset.name;
    this.zoomed = true;
    this.classList.add('rw--zoom');
    this.lb.setAttribute('aria-hidden', 'false');
    if (!reduce) {
      const a = hero.querySelector('.rw__figure').getBoundingClientRect();
      const b = fig.getBoundingClientRect();
      const at = `translate3d(${(a.left - b.left).toFixed(1)}px,${(a.bottom - b.bottom).toFixed(1)}px,0) scale(${(a.height / b.height).toFixed(4)})`;
      wrap.style.transformOrigin = '0 100%';
      wrap.style.transition = 'none';
      wrap.style.transform = at;
      void wrap.offsetWidth;
      wrap.style.transition = '';
      wrap.style.transform = '';
      this.lbAt = at;
    }
    this.lbClose.focus({ preventScroll: true });
  }
  closeLB() {
    if (!this.zoomed) return;
    this.zoomed = false;
    const wrap = this.lbModel;
    const hadFocus = this.lb.contains(document.activeElement);
    if (wrap && !reduce) {
      const hero = this.heroes[this.index];
      const fig = wrap.querySelector('.rw__figure');
      wrap.style.transform = '';
      const a = hero.querySelector('.rw__figure').getBoundingClientRect();
      const b = fig.getBoundingClientRect();
      wrap.style.transform = (a.height && b.height) ? `translate3d(${(a.left - b.left).toFixed(1)}px,${(a.bottom - b.bottom).toFixed(1)}px,0) scale(${(a.height / b.height).toFixed(4)})` : (this.lbAt || '');
    }
    this.classList.remove('rw--zoom');
    this.lb.setAttribute('aria-hidden', 'true');
    this.clearHot();
    this._lbT = setTimeout(() => { if (!this.zoomed) { this.lbStage.textContent = ''; this.lbModel = null; } }, reduce ? 0 : 950);
    if (hadFocus) this.stage.focus({ preventScroll: true });
    this.restart();
  }
}
customElements.define('runway-section', RunwaySection);
})();
