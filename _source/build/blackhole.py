"""A real-looking black hole for the hero intro (WebGL), with three blast styles.

Runs after hero_live.py / work_alt.py / intro_logo.py and patches Main.dc.html + HomePhone.dc.html.
  PAL   = 'gold' (Interstellar-like hot gas) or 'lime' (brand-tinted gas)
  BLAST = 'nova' (supernova shock) · 'power' (lime power-on wave) · 'quasar' (jets, then the shock)
The light is traced through the hole's gravity, so the disk bends over and under the shadow,
the side spinning toward you is brighter, and background stars are lensed into a ring.
If WebGL isn't available the old CSS hole stays, untouched. Previews can override with
window.__webboBH = {pal, blast, off}.
"""
import os, re

OUT = '/home/claude/webbo-canvas/project/'
_hl = open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'hero_live.py')).read()
T = float(re.search(r'^T = ([\d.]+)', _hl, re.M).group(1))
PAL = os.environ.get('PAL', 'lime')       # live: lime
BLAST = os.environ.get('BLAST', 'nova')    # live: nova
SKY = os.environ.get('SKY', 'reveal')  # behind the blast: 'plain' · 'nebula' · 'aurora' · 'reveal'

FRAG = r'''precision highp float;
uniform vec2 uC; uniform float uQ, uRs, uT, uB, uTau, uMode, uPal, uSky, uJet, uL, uForm, uRing, uBg;
uniform vec2 uSh;
const float RIN = 3.0; const float ROUT = 12.0;
float h13(vec3 p){ p = fract(p * .1031); p += dot(p, p.zyx + 31.32); return fract((p.x + p.y) * p.z); }
float h11(float n){ return fract(sin(n) * 43758.5453); }
float vn(vec3 x){ vec3 i = floor(x), f = fract(x); f = f * f * (3. - 2. * f);
  return mix(mix(mix(h13(i), h13(i + vec3(1,0,0)), f.x), mix(h13(i + vec3(0,1,0)), h13(i + vec3(1,1,0)), f.x), f.y),
             mix(mix(h13(i + vec3(0,0,1)), h13(i + vec3(1,0,1)), f.x), mix(h13(i + vec3(0,1,1)), h13(i + vec3(1,1,1)), f.x), f.y), f.z); }
float fbm(vec3 p){ float s = 0., a = .5; for (int i = 0; i < 4; i++){ s += a * vn(p); p = p * 2.03 + vec3(1.7, 9.2, 3.1); a *= .5; } return s; }
vec3 pal(float t){
  t = clamp(t, 0., 1.); vec3 a, b, c, d;
  if (uPal < .5){ a = vec3(.5,.13,.02); b = vec3(1.,.5,.14); c = vec3(1.,.82,.55); d = vec3(1.,.97,.92); }
  else { a = vec3(.13,.25,.01); b = vec3(.6,.9,.1); c = vec3(.86,1.,.5); d = vec3(.97,1.,.9); }
  return t < .4 ? mix(a, b, t / .4) : t < .75 ? mix(b, c, (t - .4) / .35) : mix(c, d, (t - .75) / .25);
}
float sq(float x){ return x * x; }
vec2 rot(vec2 p, float a){ float c = cos(a), s = sin(a); return vec2(c * p.x - s * p.y, s * p.x + c * p.y); }
const vec3 LIME = vec3(.784, 1., .239);

void main(){
  vec2 p = gl_FragCoord.xy / uQ - uC - uSh;      // CSS px from the centre, y up
  vec2 pr = rot(p, -.1396);                       // the disk is tilted -8deg, like the old one
  vec3 col = vec3(0.); float a = 0.;
  float Rs = uRs;
  float e = .12;                                   // we sit about 7 degrees above the disk
  vec3 C = 34. * vec3(0., sin(e), cos(e));
  vec3 f = -normalize(C), rt = vec3(1., 0., 0.), up = vec3(0., cos(e), -sin(e));
  vec3 dfl = vec3(0.);                             // how far the hole bent this pixel's light
  if (Rs > .35) {
    vec2 u = pr / Rs; float ru = length(u);
    if (ru < 17.) {
      vec3 pos = C + rt * u.x + up * u.y, vel = f;
      vec3 hc = cross(pos, vel); float h2 = dot(hc, hc);
      bool fell = false;
      for (int i = 0; i < 220; i++){
        float r2 = dot(pos, pos), r = sqrt(r2);
        if (r < 1.) { fell = true; break; }
        if (r > 38. && dot(pos, vel) > 0.) break;
        float dt = clamp(.07 * r - .03, .02, 1.4);
        vel += -1.5 * h2 * pos / (r2 * r2 * r) * dt;
        vec3 np = pos + vel * dt;
        if (pos.y * np.y < 0.) {
          vec3 hit = mix(pos, np, pos.y / (pos.y - np.y));
          float x = length(hit.xz);
          if (x > RIN * .85 && x < ROUT) {
            float phi = atan(hit.z, hit.x), om = 7. / pow(x, 1.5);
            float ang = phi - uT * om + 1.5 * log(x);                    // turns the same way the gas moves, in trailing spiral arms
            float n = fbm(vec3(cos(ang) * 2.4, sin(ang) * 2.4, x * 3.2 + uT * .12));
            float n2 = vn(vec3(cos(ang) * 7., sin(ang) * 7., x * 11. - uT * .6));
            float den = (smoothstep(.22, .8, n) * .8 + .2) * (.72 + .28 * n2);
            float thr = mix(.95, -.35, uForm);
            den *= smoothstep(thr, thr + .2, n * .7 + n2 * .3);                                  // wisps first, then the whole disk
            den *= smoothstep(mix(ROUT + 1., RIN * .6, uForm) - 1.5, mix(ROUT + 1., RIN * .6, uForm) + 1., x);  // gas arrives from outside, then reaches the hole
            for (int k = 0; k < 3; k++) {                                // hot spots riding the orbit
              float rs = k == 0 ? 3.7 : k == 1 ? 4.7 : 6.3;
              float ps = float(k) * 2.2 + uT * 7. / pow(rs, 1.5);
              float dp = atan(sin(phi - ps), cos(phi - ps));
              den += exp(-sq(dp * x / 1.3) - sq((x - rs) / .32)) * (1.3 - .25 * float(k)) * smoothstep(.55, 1., uForm);
            }
            float prof = pow(RIN / x, 2.2) * smoothstep(RIN * .85, RIN * 1.12, x) * (1. - smoothstep(ROUT - 5., ROUT, x));
            prof *= .85 + .3 * vn(vec3(phi * 1.3, x * 2., uT * 1.7));     // the inner edge flickers
            vec3 vd = normalize(vec3(-hit.z, 0., hit.x));
            float be = clamp(sqrt(.5 / max(x - 1., .3)), 0., .62);
            float g = sqrt(1. - be * be) / (1. - be * dot(vd, -normalize(vel))) * sqrt(max(1. - 1. / x, .05));
            float I = prof * den * pow(g, 3.) * uB;
            col += (1. - a) * pal(.22 + .45 * prof + .38 * (g - .8)) * I * 1.7;
            a += (1. - a) * clamp(den * prof * 1.6, 0., .92);
          }
        }
        pos = np;
        if (a > .985) break;
      }
      float pxu = 1. / (Rs * uQ), rc = 2.598;
      float shadow = 1. - smoothstep(rc - pxu, rc + pxu, ru);
      if (fell && ru >= rc + pxu) fell = false;                  // skimming light escapes: it becomes the photon ring below
      a = max(a, shadow);
      if (!fell) dfl = normalize(vel) - f;
    }
    float th = atan(u.y, u.x);
    float shim = .7 + .3 * vn(vec3(cos(th) * 3., sin(th) * 3., uT * 1.6));
    col += pal(.92) * (exp(-sq((ru - 2.66) / (.05 + 1. / (Rs * uQ)))) * .85 + exp(-sq((ru - 2.7) / .22)) * .18) * shim * max(uB, uRing) * smoothstep(.35, 3., Rs);
    // the soft light the hot gas throws around it
    float gl = exp(-max(ru - 2.6, 0.) * .55) * .2 + exp(-ru * .12) * .05;
    col += pal(.55) * gl * uB * (1. - .97 * a) * smoothstep(.35, 8., Rs);
  }
  // stars over the whole sky, fixed on the screen, bent around the hole as it grows
  if (uSky > 0.) {
    vec3 sd = normalize(f + dfl + (rt * pr.x + up * pr.y) * 6.7e-4);
    vec3 sp = sd * 90., ci = floor(sp); float hs = h13(ci);
    if (hs > .982) {
      vec3 cp = ci + .5 + .7 * (vec3(h13(ci + 3.1), h13(ci + 7.7), h13(ci + 1.9)) - .5);
      float dd = length(sp - cp), pc = .075 + .03 * fract(hs * 77.);
      col += (1. - a) * vec3(.9, .95, 1.) * exp(-dd * dd / (pc * pc)) * (.35 + 3. * (hs - .982) / .018) * uSky * (.7 + .3 * sin(uT * 2. + hs * 90.));
    }
  }

  float t = uTau, dpx = length(p), d = dpx / uL, ang = atan(p.y, p.x);
  // quasar: two jets of light along the spin axis, before and through the blast
  if (uMode > 1.5 && uJet > 0.) {
    float jy = abs(pr.y), jw = 1.6 + jy * .016;
    float Lj = t < 0. ? 40. + 260. * uJet : 300. + 2400. * (1. - exp(-t * 3.2));
    float core = exp(-pr.x * pr.x / (jw * jw)), halo = exp(-abs(pr.x) / (jw * 7.)) * .3;
    float knots = .55 + .45 * vn(vec3(jy * .018 - uT * 1.4 - max(t, 0.) * 9., pr.y > 0. ? 1. : 7., 0.));
    float jf = t < 0. ? uJet : 1. - smoothstep(.15, 1., t);
    col += mix(vec3(1.), pal(.8), .35) * (core * 1.4 + halo) * knots * (1. - smoothstep(Lj * .6, Lj, jy)) * jf;
  }
  if (t > 0.) {
    float fade = 1. - smoothstep(.15, 1.7, t);
    if (uMode > .5 && uMode < 1.5) {
      // power-on: a lime pulse switches the screen on, lighting a grid as it passes
      float fl = smoothstep(0., .02, t) * exp(-t * 5.);
      col += vec3(.86, 1., .6) * fl * (exp(-d * 6.) * 2.2 + exp(-d * 2.5) * .12);
      float R0 = 1.25 * (1. - exp(-t * 2.2));
      for (int k = 0; k < 3; k++){
        float tk = t - .11 * float(k);
        if (tk > 0.) {
          float Rk = 1.25 * (1. - exp(-tk * (2.2 - .35 * float(k))));
          float ring = exp(-sq((d - Rk) / .0032)) * 1.3 + exp(-sq((d - Rk) / .03)) * .35;
          col += LIME * ring * (1. - smoothstep(.2, 1.4, tk)) * (1. - .25 * float(k));
        }
      }
      vec2 gp = abs(fract(p / 44.) - .5) * 44.;
      float grid = max(exp(-gp.x * gp.x / 1.1), exp(-gp.y * gp.y / 1.1));
      float wave = exp(-sq((d - R0) / .09)) + .22 * (1. - smoothstep(R0 - .45, R0, d)) * step(d, R0);
      col += LIME * grid * wave * .55 * (1. - smoothstep(.3, 1.3, t));
    } else {
      // supernova, filmed like a real camera would: a white-hot point, a lens flare streak,
      // a razor-thin shock ring with a soft glow behind it, and fine debris; over in under a second
      float k = uMode > 1.5 ? .85 : 1.;
      vec3 hot = mix(vec3(1., .98, .94), pal(.85), .2);
      float fl = smoothstep(0., .02, t) * exp(-t * 7.);
      col += hot * fl * (exp(-d * 7.) * 3. + exp(-d * 2.5) * .22) * k;
      float f2 = smoothstep(0., .02, t) * exp(-t * 4.);
      float ay = abs(p.y);
      col += mix(hot, pal(.8), .45) * f2 * (exp(-ay / 2.2) * 1.2 + exp(-ay / 14.) * .25) * exp(-abs(p.x) / (uL * .6)) * k;   // anamorphic flare
      col += pal(.62) * exp(-t * 3.) * exp(-d * 12.) * .8 * smoothstep(0., .04, t) * k;                                      // ember
      float R = 1.3 * (1. - exp(-t * 3.5)), w = .0025 + .008 * t, f1 = 1. - smoothstep(.05, .9, t);
      vec3 rc = vec3(exp(-sq((d - R * 1.003) / w)), exp(-sq((d - R) / w)), exp(-sq((d - R * .997) / w)));
      col += rc * hot * 1.6 * f1 * k;
      col += pal(.7) * exp(-max(R - d, 0.) / .05) * step(d, R) * .28 * f1 * k;                                                // glow just behind the shock
      vec3 nq = vec3(cos(ang) * 4., sin(ang) * 4., d * 12. - t * 3.);
      float rg = 1. - abs(2. * fbm(nq) - 1.); rg = pow(rg, 8.);
      col += pal(.75) * rg * smoothstep(R * .82, R * .97, d) * step(d, R) * .6 * f1 * k;                                       // a few filaments at the front
      float N = 150., bi = floor((ang / 6.2832 + .5) * N), hb = h11(bi * 1.37 + .4);
      float ac = (bi + .5) / N * 6.2832 - 3.1416, perp = abs(sin(ang - ac)) * dpx;
      float head = (.4 + 1.1 * hb) * (1. - exp(-t * 2.8)) * uL, len = max((30. + 140. * hb) * (1. - exp(-t * 7.)), 1.);
      float along = smoothstep(head - len, head, dpx) * step(dpx, head);
      col += mix(hot, pal(.75), .5) * along * exp(-perp * perp / (.6 + hb)) * step(.6, hb) * (1. - smoothstep(.15, 1., t)) * 1.2 * k;
    }
  }
  // ---- what sits behind it all (uBg: 0 plain · 1 nebula · 2 aurora · 3 reveal)
  vec3 bg = vec3(0.); float bgA = 0.;
  float tt = max(t, 0.);
  if (uBg > .5 && uBg < 1.5) {
    // deep-space dust: faint while the hole forms, then lit by the blast as the light sweeps outward through it
    vec2 q = p / 430.;
    float n1 = fbm(vec3(q * 1.2, 1.7 + uT * .015)), n2 = fbm(vec3(q * 2.7 + 4., 3.1 - uT * .01));
    float cl = smoothstep(.42, .86, n1) * (.55 + .45 * n2);
    float fil = pow(1. - abs(2. * fbm(vec3(q * 3.4, 6.)) - 1.), 7.) * smoothstep(.35, .7, n1);
    float Rl = 1.7 * (1. - exp(-tt * 2.4));
    float lit = .16 * uSky + .25 * exp(-d * 2.2) * uB
              + step(0., t) * (exp(-sq((d - Rl) / .16)) * 1.5 + 2.2 * exp(-tt * 3.) * exp(-d * 1.4)) * (1. - smoothstep(.8, 1.9, tt));
    vec3 dust = mix(vec3(.05, .09, .08), pal(.42), n2) * cl + pal(.8) * fil * .6;
    float on = 1. - smoothstep(.9, 1.9, tt);
    bg = dust * lit * on * 1.3; bgA = clamp(max(bg.r, max(bg.g, bg.b)), 0., 1.);
  } else if (uBg > 1.5 && uBg < 2.5 && t > 0.) {
    // lime ribbons of light flowing across the sky after the blast, then settling into the site's glow
    vec2 q = p / uL;
    float inten = smoothstep(.05, .45, t) * (1. - smoothstep(1., 2.3, t));
    for (int k = 0; k < 3; k++) {
      float fk = float(k);
      float c = .28 * sin(q.x * (1.6 + .4 * fk) + t * (1.1 + .3 * fk) + fk * 2.) + .2 * (fbm(vec3(q.x * 1.3, t * .35, fk * 3.)) - .5) + .12 - fk * .17;
      float dy = q.y - c;
      float band = exp(-sq(dy / (.018 + .01 * fk))) * 1.1 + exp(-max(-dy, 0.) / .22) * step(dy, 0.) * .45 * (.5 + .5 * vn(vec3(q.x * 34., t * 1.5, fk)));
      vec3 ac = mix(vec3(.15, .9, .6), LIME, .65 + .35 * sin(q.x * 2. + fk));
      bg += ac * band * (.55 - .12 * fk) * (1. - smoothstep(.2, 1.15, abs(q.x - .1 * fk)));
    }
    bg *= inten * .75; bgA = clamp(max(bg.r, max(bg.g, bg.b)), 0., 1.);
  } else if (uBg > 2.5 && t > 0.) {
    // the shock wipes the dark sky away and uncovers the page behind
    float Rr = uMode > .5 && uMode < 1.5 ? 1.25 * (1. - exp(-t * 2.2)) : 1.3 * (1. - exp(-t * 3.5));
    float m = smoothstep(Rr - .006, Rr + .006, d);
    bg = vec3(.0353, .0353, .0431) * m; bgA = m;
  }
  col = 1. - exp(-col * 1.25);
  col += (h13(vec3(gl_FragCoord.xy, uT)) - .5) / 160.;  // dither: no banding in the soft glow
  col = max(col, 0.);
  float ca = clamp(max(a, max(col.r, max(col.g, col.b))), 0., 1.);
  bg = 1. - exp(-bg * 1.25);
  gl_FragColor = vec4(col + bg * (1. - ca), clamp(ca + bgA * (1. - ca), 0., 1.));
}'''

JS = r'''
  glMount() {
    try {
      if (this.hhSeen || this.state.hhSkip) return;
      const cfg = Object.assign({ pal: '__PAL__', blast: '__BLAST__', sky: '__SKY__' }, window.__webboBH || {});
      if (cfg.off) return;
      const cam = document.querySelector('#top .hh-cam'), top = document.getElementById('top'); if (!cam || !top) return;
      const cv = document.createElement('canvas'); cv.setAttribute('aria-hidden', 'true');
      cv.style.cssText = 'position:absolute;left:0;top:-160px;width:100%;height:max(calc(100% + 250px),calc(100vh + 220px));pointer-events:none;display:block';
      const gl = cv.getContext('webgl', { alpha: true, premultipliedAlpha: true, antialias: false, depth: false, stencil: false, powerPreference: 'high-performance' });
      if (!gl) return;
      const sh = (ty, src) => { const s = gl.createShader(ty); gl.shaderSource(s, src); gl.compileShader(s); if (!gl.getShaderParameter(s, gl.COMPILE_STATUS)) throw new Error(gl.getShaderInfoLog(s)); return s; };
      const pg = gl.createProgram();
      gl.attachShader(pg, sh(gl.VERTEX_SHADER, 'attribute vec2 a;void main(){gl_Position=vec4(a,0.,1.);}'));
      gl.attachShader(pg, sh(gl.FRAGMENT_SHADER, __FRAG__));
      gl.linkProgram(pg); if (!gl.getProgramParameter(pg, gl.LINK_STATUS)) throw new Error('link');
      gl.useProgram(pg);
      const bf = gl.createBuffer(); gl.bindBuffer(gl.ARRAY_BUFFER, bf); gl.bufferData(gl.ARRAY_BUFFER, new Float32Array([-1, -1, 3, -1, -1, 3]), gl.STATIC_DRAW);
      const al = gl.getAttribLocation(pg, 'a'); gl.enableVertexAttribArray(al); gl.vertexAttribPointer(al, 2, gl.FLOAT, false, 0, 0);
      const U = {}; ['uC', 'uQ', 'uRs', 'uT', 'uB', 'uTau', 'uMode', 'uPal', 'uSky', 'uJet', 'uL', 'uSh', 'uForm', 'uRing', 'uBg'].forEach((k) => { U[k] = gl.getUniformLocation(pg, k); });
      const mode = cfg.blast === 'power' ? 1 : cfg.blast === 'quasar' ? 2 : 0;
      const bgm = cfg.sky === 'nebula' ? 1 : cfg.sky === 'aurora' ? 2 : cfg.sky === 'reveal' ? 3 : 0;
      gl.uniform1f(U.uMode, mode); gl.uniform1f(U.uPal, cfg.pal === 'lime' ? 1 : 0); gl.uniform1f(U.uBg, bgm);
      cam.appendChild(cv);
      const css = document.createElement('style'); css.id = 'hh-gl-css';
      // the old drawn hole, its flash, rings and sparks make way for the real one
      css.textContent = '#top .hh-bh,#top .hh-flash,#top .hh-ring,#top .hh-spk{visibility:hidden !important}' +
        // reveal: the page's dark sky drops at the blast and the canvas draws it instead, so the shock can wipe it away
        (bgm === 3 ? '@keyframes hh-bdx{0%,99%{opacity:1}100%{opacity:0}}.hh-bd{animation-name:hh-bdx !important;animation-duration:' + (__T__ + .03) + 's !important}' : '') +
        (mode === 1 ? '' : '@keyframes hh-shake{0%,100%{transform:none}8%{transform:translate(-16px,11px)}17%{transform:translate(14px,-12px)}28%{transform:translate(-11px,-6px)}40%{transform:translate(8px,8px)}55%{transform:translate(-5px,2px)}72%{transform:translate(3px,-2px)}86%{transform:translate(-1px,1px)}}.hh-shake{animation-duration:.9s !important}');
      document.head.appendChild(css);
      this.glOn = true; this.glCv = cv; this.glCss = css;
      const T = __T__, ph = !!this.hhPhone;
      let q = Math.min(window.devicePixelRatio || 1, ph ? 1.5 : 1.25), W = 0, H = 0, hcy = 0, hk = 1;
      const size = () => {
        const r = cv.getBoundingClientRect(); W = Math.max(1, Math.round(r.width * q)); H = Math.max(1, Math.round(r.height * q));
        if (cv.width !== W) cv.width = W; if (cv.height !== H) cv.height = H; gl.viewport(0, 0, W, H);   // resizing clears it, so only when needed
        const cs = getComputedStyle(document.getElementById('top') || top); hcy = parseFloat(cs.getPropertyValue('--hcy')) || (ph ? 400 : 380); hk = parseFloat(cs.getPropertyValue('--hk')) || 1;
        gl.uniform1f(U.uQ, q); gl.uniform2f(U.uC, r.width / 2, r.height - (hcy + 160)); gl.uniform1f(U.uL, Math.hypot(r.width, r.height) / 2);
      };
      size(); this.glSize = size; window.addEventListener('resize', size);
      // when the board redraws its markup, put the canvas straight back (before the next paint, so it never blinks)
      try { this.glMo = new MutationObserver(() => { if (!cv.isConnected) { const c2 = document.querySelector('#top .hh-cam'); if (c2) c2.appendChild(cv); } });
        this.glMo.observe(document.body, { childList: true, subtree: true }); } catch (e) {}
      // the hole's birth: a speck that grows smoothly, swells as it feeds, then collapses into the blast
      const ss0 = (a, b, x) => { const u = Math.min(1, Math.max(0, (x - a) / (b - a))); return u * u * (3 - 2 * u); };
      const TS = 1.15, TF = 2.25;
      const scale = (t) => {
        if (t < TS || t >= T) return 0;
        const u = Math.min(1, (t - TS) / (TF - TS));
        let s = .015 + .985 * (1 - Math.pow(1 - u, 3));
        s *= 1 + .06 * ss0(TF, T - .45, t) + .07 * ss0(T - .45, T - .2, t);
        if (t > T - .2) s *= 1 - Math.pow((t - (T - .2)) / .2, 1.8);
        return Math.max(0, s);
      };
      const kicks = (this.hhD && this.hhD.clutter || []).map((c) => parseFloat(c.d) + parseFloat(c.du) * .9);
      const holeR = (ph ? 74 * .42 : 74);
      const ss = (a, b, x) => { const u = Math.min(1, Math.max(0, (x - a) / (b - a))); return u * u * (3 - 2 * u); };
      const t0 = performance.now(); let last = t0, dtime = 0, n = 0, slow = 0, off = 0;
      const loop = (now) => {
        this.glRaf = requestAnimationFrame(loop);
        // follow the page's own intro clock (the camera drift), so the hole, the cards and the logo stay in step
        try { const ce = document.querySelector('#top .hh-cam'), an = ce && ce.getAnimations ? ce.getAnimations()[0] : null;
          if (an && an.currentTime != null && an.currentTime / 1000 < T - .02) off = an.currentTime / 1000 - (now - t0) / 1000; } catch (e) {}
        const t = (now - t0) / 1000 + off, dt = Math.min(.05, (now - last) / 1000); last = now;
        if (t > T + 2) { this.glStop(); return; }
        // the board can redraw its markup: put the canvas back where it belongs
        if (!cv.isConnected) { const c2 = document.querySelector('#top .hh-cam'); if (!c2) return; c2.appendChild(cv); size(); }
        if (cv.offsetParent === null) { this.glStop(); return; }  // skipped: the intro is hidden
        if (document.hidden) return;
        const col = ss(T - .45, T, t);
        const form = ss(TS + .15, TS + 1.55, t);
        dtime += dt * (.15 + .85 * form) * (1 + 5 * col);
        let en = 0; for (const k of kicks) { const d = t - k; if (d >= 0 && d < 1.4) en += Math.exp(-d / .38); }
        const tau = t - T;
        const amp = tau > 0 && tau < 1 ? (mode === 1 ? 4 : 11) * Math.exp(-tau * 4.5) : 0;
        gl.uniform1f(U.uRs, holeR * hk * scale(t) / 2.6);
        gl.uniform1f(U.uT, dtime);
        gl.uniform1f(U.uForm, form); gl.uniform1f(U.uRing, .45 * ss(TS, TS + .35, t) * (1 - ss(T - .1, T, t)));
        gl.uniform1f(U.uB, ss(TS + .2, TS + 1.4, t) * (1 + Math.min(en, 2) * .45) * (1 + 2.5 * col) * (1 + .1 * Math.sin(t * 2.6)));  // the glow breathes
        gl.uniform1f(U.uTau, tau);
        gl.uniform1f(U.uSky, ss(.9, 1.6, t) * (1 - (bgm === 1 ? ss(T + .9, T + 1.9, t) : ss(T - .15, T, t))));
        gl.uniform1f(U.uJet, mode === 2 ? ss(T - .32, T, t) : 0);
        gl.uniform2f(U.uSh, amp * Math.sin(tau * 70), amp * Math.cos(tau * 53));
        gl.drawArrays(gl.TRIANGLES, 0, 3);
        // too slow on this device? draw fewer pixels
        if (t > 1.3 && n < 24) { n++; if (dt > .034) slow++; if (n === 24 && slow > 12 && q > .5) { q *= .62; size(); } }
      };
      this.glRaf = requestAnimationFrame(loop);
    } catch (e) { this.glStop(true); }
  }
  glStop(failed) {
    cancelAnimationFrame(this.glRaf);
    if (this.glSize) window.removeEventListener('resize', this.glSize);
    try { if (this.glMo) this.glMo.disconnect(); } catch (e) {} this.glMo = null;
    try { if (this.glCv) { const x = this.glCv.getContext('webgl'); const l = x && x.getExtension('WEBGL_lose_context'); this.glCv.remove(); if (l) l.loseContext(); } } catch (e) {}
    try { if (failed && this.glCss) this.glCss.remove(); } catch (e) {}
    this.glCv = this.glCss = this.glSize = null; this.glOn = false;
  }
'''


def patch(name):
    p = OUT + name
    s = open(p).read()
    assert 'glMount' not in s, name + ' already patched'
    js = JS.replace('__PAL__', PAL).replace('__BLAST__', BLAST).replace('__SKY__', SKY).replace('__T__', '%.2f' % T).replace('__FRAG__', '`' + FRAG + '`')
    s = s.replace('class Component extends DCLogic {\n', 'class Component extends DCLogic {\n' + js, 1)
    a = '  componentDidMount() {\n'; assert s.count(a) == 1
    s = s.replace(a, a + '    this.glMount();\n', 1)
    a = '  componentWillUnmount() { '; assert s.count(a) == 1
    s = s.replace(a, a + 'this.glStop(); ', 1)
    a = '  hhStreams() {\n'; assert s.count(a) == 1
    s = s.replace(a, a + '    if (this.glOn) return;\n', 1)
    open(p, 'w').write(s)
    print(name, PAL, BLAST, len(s))


if __name__ == '__main__':
    patch('Main.dc.html')
    patch('HomePhone.dc.html')
