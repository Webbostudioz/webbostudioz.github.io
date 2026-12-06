/* dc-lite: a tiny renderer for Webbo pages. Templates use {{holes}}, sc-for and sc-if. */
(function () {
  'use strict';
  var uid = 0;
  var EVENTS = { onclick: 'click', oninput: 'input', onsubmit: 'submit', onmousemove: 'mousemove', onmouseleave: 'mouseleave', onpointerdown: 'pointerdown', onchange: 'change' };

  function parts(str) {
    var out = [], re = /\{\{\s*([^}]+?)\s*\}\}/g, last = 0, m;
    while ((m = re.exec(str))) { if (m.index > last) out.push(str.slice(last, m.index)); out.push({ e: m[1] }); last = re.lastIndex; }
    if (last < str.length) out.push(str.slice(last));
    return out;
  }
  function hasHole(p) { for (var i = 0; i < p.length; i++) if (typeof p[i] !== 'string') return true; return false; }

  function compile(node) {
    var list = [];
    for (var c = node.firstChild; c; c = c.nextSibling) {
      if (c.nodeType === 3) { if (c.data.trim() === '' && c.data.indexOf('\n') >= 0) continue; list.push({ k: 't', id: ++uid, p: parts(c.data) }); continue; }
      if (c.nodeType !== 1) continue;
      if (c.tagName === 'TEMPLATE' && c.hasAttribute('data-sc')) {
        var kind = c.getAttribute('data-sc');
        if (kind === 'for') list.push({ k: 'for', id: ++uid, list: parts(c.getAttribute('data-list'))[0].e, as: c.getAttribute('data-as'), ch: compile(c.content) });
        else list.push({ k: 'if', id: ++uid, v: parts(c.getAttribute('data-value'))[0].e, ch: compile(c.content) });
        continue;
      }
      var attrs = [];
      for (var i = 0; i < c.attributes.length; i++) {
        var a = c.attributes[i];
        if (a.name.indexOf('hint-') === 0) continue;
        attrs.push({ n: a.name, p: parts(a.value) });
      }
      list.push({ k: 'el', id: ++uid, tag: c.tagName.toLowerCase(), ns: c.namespaceURI, attrs: attrs, ch: compile(c) });
    }
    return list;
  }

  function get(scope, expr) {
    if (expr === 'true') return true;
    if (expr === 'false') return false;
    var path = expr.split('.'), v = scope[path[0]];
    for (var i = 1; i < path.length && v != null; i++) v = v[path[i]];
    return v;
  }
  function join(p, scope) {
    if (p.length === 1 && typeof p[0] !== 'string') return get(scope, p[0].e);
    var s = '';
    for (var i = 0; i < p.length; i++) { if (typeof p[i] === 'string') s += p[i]; else { var v = get(scope, p[i].e); s += v == null ? '' : v; } }
    return s;
  }

  function build(list, scope, key, out) {
    for (var i = 0; i < list.length; i++) {
      var d = list[i];
      if (d.k === 't') { out.push({ t: 1, key: key + d.id, text: String(join(d.p, scope) == null ? '' : join(d.p, scope)) }); continue; }
      if (d.k === 'if') { if (get(scope, d.v)) build(d.ch, scope, key + d.id + 'i/', out); continue; }
      if (d.k === 'for') {
        var arr = get(scope, d.list) || [];
        for (var j = 0; j < arr.length; j++) { var s2 = Object.create(scope); s2[d.as] = arr[j]; build(d.ch, s2, key + d.id + '[' + j + ']/', out); }
        continue;
      }
      var v = { tag: d.tag, ns: d.ns, key: key + d.id, attrs: {}, ev: {}, ch: [] };
      for (var a = 0; a < d.attrs.length; a++) {
        var at = d.attrs[a];
        if (EVENTS[at.n]) { v.ev[EVENTS[at.n]] = join(at.p, scope); continue; }
        v.attrs[at.n] = hasHole(at.p) ? join(at.p, scope) : at.p.join('');
      }
      build(d.ch, scope, key + d.id + '/', v.ch);
      out.push(v);
    }
    return out;
  }

  function setAttr(el, n, val) {
    if (val === false || val == null) { el.removeAttribute(n); if (n === 'disabled') el.disabled = false; return; }
    if (val === true) { el.setAttribute(n, ''); return; }
    if (n === 'value' && 'value' in el && el.tagName !== 'BUTTON') { if (String(el.value) !== String(val)) el.value = val; el.setAttribute(n, val); return; }
    if (el.getAttribute(n) !== String(val)) el.setAttribute(n, val);
  }
  function listen(el, type) {
    el.addEventListener(type, function (e) { var h = el.__h && el.__h[type]; if (typeof h === 'function') h(e); });
  }
  function create(v) {
    if (v.t) { var tn = document.createTextNode(v.text); tn.__k = v.key; return tn; }
    var el = v.ns && v.ns !== 'http://www.w3.org/1999/xhtml' ? document.createElementNS(v.ns, v.tag) : document.createElement(v.tag);
    el.__k = v.key; el.__h = {}; el.__a = {};
    for (var n in v.attrs) { setAttr(el, n, v.attrs[n]); el.__a[n] = v.attrs[n]; }
    for (var t in v.ev) { el.__h[t] = v.ev[t]; listen(el, t); }
    for (var i = 0; i < v.ch.length; i++) el.appendChild(create(v.ch[i]));
    return el;
  }
  function patch(el, v) {
    if (v.t) { if (el.data !== v.text) el.data = v.text; return; }
    var old = el.__a || {}, n;
    for (n in old) if (!(n in v.attrs)) el.removeAttribute(n);
    for (n in v.attrs) if (old[n] !== v.attrs[n] || n === 'value') setAttr(el, n, v.attrs[n]);
    el.__a = v.attrs;
    for (var t in v.ev) { if (!(t in el.__h)) listen(el, t); el.__h[t] = v.ev[t]; }
    children(el, v.ch);
  }
  function children(parent, list) {
    var map = {}, kids = [], c;
    for (c = parent.firstChild; c; c = c.nextSibling) { kids.push(c); if (c.__k != null && !(c.__k in map)) map[c.__k] = c; }
    var keep = new Set(), nodes = [];
    for (var j = 0; j < list.length; j++) {
      var v = list[j], node = map[v.key];
      if (node && !keep.has(node) && ((v.t && node.nodeType === 3) || (!v.t && node.nodeType === 1))) patch(node, v);
      else node = create(v);
      keep.add(node); nodes.push(node);
    }
    for (var k = 0; k < kids.length; k++) if (!keep.has(kids[k])) parent.removeChild(kids[k]);
    var ref = parent.firstChild;
    for (var m = 0; m < nodes.length; m++) { if (nodes[m] !== ref) parent.insertBefore(nodes[m], ref); else ref = ref.nextSibling; }
  }

  window.DCLogic = function DCLogic(props) { this.props = props || {}; this.state = {}; };
  window.DCLogic.prototype.setState = function (o) {
    Object.assign(this.state, typeof o === 'function' ? o(this.state) : o);
    if (this.__mount) this.__mount.schedule();
  };

  var st = document.createElement('style');
  st.textContent = '[data-off],[data-off] *,[data-off] *::before,[data-off] *::after{animation-play-state:paused!important}';
  document.head.appendChild(st);

  window.dcMount = function (root, views) {
    var cur = null, inst = null, pending = false, compiled = {};
    function pick() { for (var i = 0; i < views.length; i++) if (!views[i].media || matchMedia(views[i].media).matches) return views[i]; return views[views.length - 1]; }
    function render() {
      pending = false;
      if (!inst) return;
      var vals = inst.renderVals();
      children(root, build(compiled[cur.tpl], vals, cur.tpl + ':', []));
    }
    var raf = window.requestAnimationFrame || function (f) { return setTimeout(f, 16); };
    var api = { schedule: function () { if (!pending) { pending = true; raf(render); } } };
    function start() {
      var v = pick();
      if (cur && v.tpl === cur.tpl) return;
      var keep = inst && cur && v.cls === cur.cls;
      if (inst && !keep && inst.componentWillUnmount) inst.componentWillUnmount();
      cur = v;
      if (!compiled[v.tpl]) compiled[v.tpl] = compile(document.getElementById(v.tpl).content);
      root.innerHTML = '';
      if (!keep) { inst = new v.cls({}); inst.__mount = api; }
      render();
      watch();
      if (!keep && inst.componentDidMount) inst.componentDidMount();
    }
    var io = null;
    function watch() {
      if (!('IntersectionObserver' in window)) return;
      if (!io) io = new IntersectionObserver(function (es) { es.forEach(function (e) { if (e.isIntersecting) e.target.removeAttribute('data-off'); else e.target.setAttribute('data-off', ''); }); }, { rootMargin: '200px 0px' });
      io.disconnect();
      root.querySelectorAll('section').forEach(function (el) { io.observe(el); });
    }
    start();
    views.forEach(function (v) { if (v.media) matchMedia(v.media).addEventListener('change', start); });
  };
})();
