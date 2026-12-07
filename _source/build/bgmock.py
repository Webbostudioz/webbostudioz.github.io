# Background mockups: React Bits Grainient and Dark Veil, ported to plain WebGL2, in Webbo colours.
import sys
sys.path.insert(0, '/home/claude/webbo-build')
OUT = '/home/claude/webbo-canvas/project/'
exec(open('/home/claude/webbo-build/heroes.py').read().split('PICKS_JS =')[0])  # BASE, FONTS, NAV, page()

# ---- shaders (from React Bits, trimmed to what the mockups use) ----
VERT = """#version 300 es
out vec2 vUv;
void main(){ vec2 p = vec2(float((gl_VertexID << 1) & 2), float(gl_VertexID & 2)); vUv = p; gl_Position = vec4(p * 2.0 - 1.0, 0.0, 1.0); }"""

GRAIN_FRAG = r"""#version 300 es
precision highp float;
uniform float uAspect; uniform float uTime; uniform vec3 uRamp[8]; uniform int uCount;
uniform vec2 uDir; uniform float uExtent; uniform float uSoftness; uniform float uFlow; uniform float uScale; uniform float uSilk;
uniform vec2 uSeed; uniform float uContrast; uniform float uSaturation;
in vec2 vUv; out vec4 outColor;
vec2 hash2(vec2 p){ vec3 q = fract(vec3(p.xyx) * vec3(0.1031, 0.103, 0.0973)); q += dot(q, q.yzx + 33.33); return fract((q.xx + q.yz) * q.zy) * 2.0 - 1.0; }
float noise(vec2 p){ vec2 i = floor(p); vec2 f = fract(p); vec2 u = f*f*f*(f*(f*6.0-15.0)+10.0);
  float a = dot(hash2(i), f); float b = dot(hash2(i + vec2(1.0,0.0)), f - vec2(1.0,0.0)); float c = dot(hash2(i + vec2(0.0,1.0)), f - vec2(0.0,1.0)); float d = dot(hash2(i + vec2(1.0,1.0)), f - vec2(1.0,1.0));
  return 0.5 + 0.5 * mix(mix(a,b,u.x), mix(c,d,u.x), u.y); }
vec2 drift(vec2 p, float t){ vec2 w1 = vec2(noise(p*0.85 + vec2(t*0.11, t*0.07)), noise(p*0.85 + vec2(4.1,1.7) - vec2(t*0.08, t*0.12)));
  vec2 w2 = vec2(noise(p*1.55 + w1*1.8 + vec2(1.3,7.1) + t*0.05), noise(p*1.55 + w1*1.8 + vec2(6.4,2.2) - t*0.06)); return (w1-0.5)*1.1 + (w2-0.5)*0.55; }
vec2 warp(vec2 p){ vec2 q = p / uScale; q += vec2(-uDir.y, uDir.x) * uTime * 0.45; return p + drift(q + uSeed, uTime) * uFlow * uScale; }
float coord(vec2 p){ vec2 w = warp(p); return dot(w, uDir) / uExtent + 0.5; }
vec3 labToRgb(vec3 lab){ float l = lab.x + 0.3963377774*lab.y + 0.2158037573*lab.z; float m = lab.x - 0.1055613458*lab.y - 0.0638541728*lab.z; float s = lab.x - 0.0894841775*lab.y - 1.2914855480*lab.z;
  l = l*l*l; m = m*m*m; s = s*s*s; return vec3(4.0767416621*l - 3.3077115913*m + 0.2309699292*s, -1.2684380046*l + 2.6097574011*m - 0.3413193965*s, -0.0041960863*l - 0.7034186147*m + 1.7076147010*s); }
vec3 encode(vec3 c){ c = clamp(c, 0.0, 1.0); return mix(c*12.92, 1.055*pow(c, vec3(1.0/2.4)) - 0.055, step(0.0031308, c)); }
void main(){
  vec2 p = (vUv - 0.5) * vec2(uAspect, 1.0);
  float raw = coord(p); float s = clamp(raw, 0.0, 1.0);
  float scaled = s * float(uCount - 1); int index = int(min(floor(scaled), float(uCount - 2))); float f = scaled - float(index);
  float edge = max(uSoftness * 0.5, fwidth(scaled) * 0.75); float shaped = smoothstep(0.5 - edge, 0.5 + edge, f);
  vec3 from = uRamp[0]; vec3 to = uRamp[1];
  for (int i = 0; i < 7; i++) { if (i == index) { from = uRamp[i]; to = uRamp[i + 1]; } }
  vec3 lab = mix(from, to, shaped);
  if (uSilk > 0.0) { vec2 grad = vec2(coord(p + vec2(0.004, 0.0)) - raw, coord(p + vec2(0.0, 0.004)) - raw) / 0.004;
    vec2 slope = grad * sin(3.14159265 * clamp(raw, 0.0, 1.0)) * uSilk * 4.0; vec3 normal = normalize(vec3(-slope, 1.0)); vec3 light = normalize(vec3(-uDir.y, uDir.x, 1.2));
    float diffuse = dot(normal, light) - light.z; lab = uRamp[0] + (lab - uRamp[0]) * (1.0 + (diffuse * 0.35 + max(diffuse, 0.0) * diffuse * 0.6) * uSilk); }
  lab.x = (lab.x - 0.55) * uContrast + 0.55; lab.yz *= uSaturation;
  outColor = vec4(encode(labToRgb(lab)), 1.0);
}"""

def veil_field():
    src = open('/home/claude/davidhdev/react-bits/src/ts-default/Backgrounds/DarkVeil/DarkVeil.tsx').read()
    i = src.index('const FIELD = `') + len('const FIELD = `'); j = src.index('}`;', i) + 1
    return src[i:j]
VEIL_FIELD = veil_field()
VEIL_COMP = r"""#version 300 es
precision highp float;
uniform sampler2D uField; uniform vec2 uResolution; uniform vec3 uColor; uniform float uGain; uniform float uGlow; uniform float uGrain; uniform float uTime; uniform float uOpacity;
out vec4 outColor;
float hash(vec2 p){ p = fract(p * vec2(123.34, 456.21)); p += dot(p, p + 45.32); return fract(p.x * p.y); }
float level(vec2 uv, float lod){ return textureLod(uField, uv, lod).b; }
void main(){
  vec2 uv = gl_FragCoord.xy / uResolution;
  float base = clamp(level(uv, 0.0), 0.0, 1.0);
  float glow = level(uv, 2.0) * 0.4 + level(uv, 3.0) * 0.3 + level(uv, 4.0) * 0.2 + level(uv, 5.0) * 0.1;
  float energy = pow(base, 2.2) * uGain + pow(glow, 2.2) * uGlow * uGain;
  vec3 light = uColor * energy; light += uColor * energy * energy * 0.35;
  float grain = (hash(gl_FragCoord.xy + fract(uTime * 7.31) * 113.0) - 0.5) * uGrain;
  float peak = max(light.r, max(light.g, light.b));
  vec3 color = 1.0 - exp(-light); color = pow(color, vec3(1.0 / 2.2));
  color = clamp(color + grain * peak, 0.0, 1.0) * uOpacity;
  outColor = vec4(color, max(color.r, max(color.g, color.b)));
}"""

def js_str(s):
    return '`' + s.replace('\\', '\\\\').replace('`', '\\`').replace('${', '\\${') + '`'

ENGINE = '''
  // ---- WebGL helpers: React Bits Grainient and Dark Veil, ported to plain WebGL2 ----
  glProgram(gl, frag) {
    const sh = (t, s) => { const x = gl.createShader(t); gl.shaderSource(x, s); gl.compileShader(x); if (!gl.getShaderParameter(x, gl.COMPILE_STATUS)) throw new Error(gl.getShaderInfoLog(x)); return x; };
    const p = gl.createProgram(); gl.attachShader(p, sh(gl.VERTEX_SHADER, this.SRC.VERT)); gl.attachShader(p, sh(gl.FRAGMENT_SHADER, frag)); gl.linkProgram(p);
    if (!gl.getProgramParameter(p, gl.LINK_STATUS)) throw new Error(gl.getProgramInfoLog(p));
    const u = {}; const n = gl.getProgramParameter(p, gl.ACTIVE_UNIFORMS);
    for (let i = 0; i < n; i++) { const a = gl.getActiveUniform(p, i); const nm = a.name.replace(/\\[0\\]$/, ''); u[nm] = gl.getUniformLocation(p, nm); }
    return { p, u };
  }
  toLab(hex) {
    const h = hex.replace('#', ''); const c = [0, 2, 4].map((i) => parseInt(h.slice(i, i + 2), 16) / 255);
    const L = (v) => (v <= 0.04045 ? v / 12.92 : ((v + 0.055) / 1.055) ** 2.4); const [r, g, b] = c.map(L);
    const l = Math.cbrt(0.4122214708 * r + 0.5363325363 * g + 0.0514459929 * b), m = Math.cbrt(0.2119034982 * r + 0.6806995451 * g + 0.1073969566 * b), s = Math.cbrt(0.0883024619 * r + 0.2817188376 * g + 0.6299787005 * b);
    return [0.2104542553 * l + 0.793617785 * m - 0.0040720468 * s, 1.9779984951 * l - 2.428592205 * m + 0.4505937099 * s, 0.0259040371 * l + 0.7827717662 * m - 0.808675766 * s];
  }
  sizeCanvas(cv, res) {
    res *= this.bgMul || 1;
    let w = Math.max(1, Math.round(cv.clientWidth * res)), h = Math.max(1, Math.round(cv.clientHeight * res));
    const k = Math.min(1, Math.sqrt((this.bgCap || 1300000) / (w * h))); w = Math.max(1, Math.round(w * k)); h = Math.max(1, Math.round(h * k));
    if (cv.width !== w || cv.height !== h) { cv.width = w; cv.height = h; }
    return [w, h];
  }
  grainient(cv, o) {
    const gl = cv.getContext('webgl2', { antialias: false, premultipliedAlpha: true }); if (!gl) return null;
    const P = this.glProgram(gl, this.SRC.GRAIN); const ramp = new Float32Array(24); o.colors.forEach((c, i) => ramp.set(this.toLab(c), i * 3));
    let time = 0;
    return (dt) => {
      const [w, h] = this.sizeCanvas(cv, o.res || 0.5); const aspect = w / h; const rad = (o.angle * Math.PI) / 180;
      time += dt * o.speed * 0.16;
      gl.viewport(0, 0, w, h); gl.useProgram(P.p); const u = P.u;
      gl.uniform1f(u.uAspect, aspect); gl.uniform1f(u.uTime, time); gl.uniform3fv(u.uRamp, ramp); gl.uniform1i(u.uCount, o.colors.length);
      gl.uniform2f(u.uDir, Math.sin(rad), Math.cos(rad)); gl.uniform1f(u.uExtent, aspect * Math.abs(Math.sin(rad)) + Math.abs(Math.cos(rad)));
      gl.uniform1f(u.uSoftness, 1); gl.uniform1f(u.uFlow, o.flow); gl.uniform1f(u.uScale, o.scale); gl.uniform1f(u.uSilk, o.silk);
      gl.uniform2f(u.uSeed, (o.variation || 0) * 3.17, (o.variation || 0) * 1.91); gl.uniform1f(u.uContrast, o.contrast || 1); gl.uniform1f(u.uSaturation, o.saturation || 1);
      gl.drawArrays(gl.TRIANGLES, 0, 3);
    };
  }
  veil(cv, o) {
    const gl = cv.getContext('webgl2', { antialias: false, premultipliedAlpha: true }); if (!gl) return null;
    const F = this.glProgram(gl, this.SRC.VF), C = this.glProgram(gl, this.SRC.VC);
    const tex = gl.createTexture(), fb = gl.createFramebuffer(); let tw = 0, th = 0, clock = 0;
    const tint = (() => { const h = o.color.replace('#', ''); return [0, 2, 4].map((i) => { const v = parseInt(h.slice(i, i + 2), 16) / 255; return v <= 0.04045 ? v / 12.92 : ((v + 0.055) / 1.055) ** 2.4; }); })();
    return (dt) => {
      const [w, h] = this.sizeCanvas(cv, o.res || 1); clock += dt * o.speed;
      const fw = Math.max(1, Math.round(w * 0.5)), fh = Math.max(1, Math.round(h * 0.5));
      if (fw !== tw || fh !== th) { tw = fw; th = fh; gl.bindTexture(gl.TEXTURE_2D, tex); gl.texImage2D(gl.TEXTURE_2D, 0, gl.RGBA8, tw, th, 0, gl.RGBA, gl.UNSIGNED_BYTE, null);
        gl.texParameteri(gl.TEXTURE_2D, gl.TEXTURE_MIN_FILTER, gl.LINEAR_MIPMAP_LINEAR); gl.texParameteri(gl.TEXTURE_2D, gl.TEXTURE_MAG_FILTER, gl.LINEAR);
        gl.texParameteri(gl.TEXTURE_2D, gl.TEXTURE_WRAP_S, gl.CLAMP_TO_EDGE); gl.texParameteri(gl.TEXTURE_2D, gl.TEXTURE_WRAP_T, gl.CLAMP_TO_EDGE);
        gl.bindFramebuffer(gl.FRAMEBUFFER, fb); gl.framebufferTexture2D(gl.FRAMEBUFFER, gl.COLOR_ATTACHMENT0, gl.TEXTURE_2D, tex, 0); }
      const vw = cv.clientWidth, vh = cv.clientHeight, ang = ((o.rotation || 0) * Math.PI) / 180;
      gl.bindFramebuffer(gl.FRAMEBUFFER, fb); gl.viewport(0, 0, tw, th); gl.useProgram(F.p); let u = F.u;
      gl.uniform2f(u.uView, vw, vh); gl.uniform2f(u.uScale, vw / tw, vh / th); gl.uniform1f(u.uZoom, o.scale); gl.uniform2f(u.uTurn, Math.cos(ang), Math.sin(ang));
      gl.uniform1f(u.uTime, clock); gl.uniform1f(u.uFlow, 1); gl.uniform1f(u.uWarp, o.warp || 0); gl.uniform3f(u.uSeed, 0.3948333106474662, 0.36, 0.14);
      gl.uniform4f(u.uPointer, 0, 0, 0, 0.3); gl.uniform2f(u.uDrag, 0, 0); gl.uniform1f(u.uUnfold, 0); gl.uniform1f(u.uDither, 1 / 255);
      gl.drawArrays(gl.TRIANGLES, 0, 3);
      gl.bindTexture(gl.TEXTURE_2D, tex); gl.generateMipmap(gl.TEXTURE_2D);
      gl.bindFramebuffer(gl.FRAMEBUFFER, null); gl.viewport(0, 0, w, h); gl.useProgram(C.p); u = C.u;
      gl.uniform1i(u.uField, 0); gl.uniform2f(u.uResolution, w, h); gl.uniform3fv(u.uColor, tint); gl.uniform1f(u.uGain, 1.15 * (o.brightness || 1));
      gl.uniform1f(u.uGlow, o.glow == null ? 0.4 : o.glow); gl.uniform1f(u.uGrain, 0.03); gl.uniform1f(u.uTime, clock); gl.uniform1f(u.uOpacity, o.opacity == null ? 1 : o.opacity);
      gl.clearColor(0, 0, 0, 0); gl.clear(gl.COLOR_BUFFER_BIT); gl.drawArrays(gl.TRIANGLES, 0, 3);
    };
  }
  pickTier() {
    // background only: the page's own animations are never changed by this
    try {
      if (window.matchMedia && matchMedia('(prefers-reduced-motion: reduce)').matches) return 'still';
      const c = navigator.connection; if (c && c.saveData) return 'still';
      const cores = navigator.hardwareConcurrency || 4, mem = navigator.deviceMemory || 4;
      const phone = window.matchMedia && matchMedia('(max-width: 767px), (pointer: coarse)').matches;
      if (phone && (cores <= 4 || mem <= 3)) return 'low';
      if (!phone && cores <= 2) return 'low';
      return phone ? 'mid' : 'high';
    } catch (e) { return 'mid'; }
  }
  startBackgrounds(list) {
    const T = { high: { fps: 60, mul: 1, veil: true }, mid: { fps: 30, mul: 0.7, veil: true }, low: { fps: 24, mul: 0.5, veil: false }, still: { fps: 0, mul: 0.7, veil: true } };
    let name = this.pickTier();
    const small = window.matchMedia && matchMedia('(max-width: 767px)').matches;
    this.bgMul = T[name].mul; this.bgCap = small ? 450000 : 1300000;
    const mark = () => { try { document.documentElement.setAttribute('data-bg-tier', name); } catch (e) {} };
    mark();
    this.draws = [];
    for (const [id, kind, o] of list) {
      const cv = document.getElementById(id); if (!cv) continue;
      if (kind === 'veil' && !T[name].veil) { cv.style.display = 'none'; continue; }
      try { const d = kind === 'grain' ? this.grainient(cv, o) : this.veil(cv, o); if (d) this.draws.push({ kind, cv, d }); else cv.classList.add('nogl'); }
      catch (e) { cv.classList.add('nogl'); cv.setAttribute('data-err', String((e && e.message) || e).slice(0, 400)); }
    }
    let last = performance.now(), lastDraw = 0, frames = 0, slow = 0, win = performance.now();
    const loop = (now) => {
      this.raf = requestAnimationFrame(loop);
      if (document.hidden) { last = now; lastDraw = 0; frames = 0; slow = 0; win = now; return; }
      // while the homepage intro covers the screen, the background rests (and the busy intro never counts as a slow device)
      if (window.__webboHold && lastDraw) { last = now; frames = 0; slow = 0; win = now; return; }
      const t = T[name], gap = t.fps ? 1000 / t.fps : 0;
      if (lastDraw && now - lastDraw < gap - 2) return;
      // if the device keeps missing frames, step the background down (never the page's animations)
      if (lastDraw && t.fps) {
        frames++; if (now - lastDraw > gap * 1.7 + 8) slow++;
        if (now - win > 2500 && frames >= 12) {
          if (slow / frames > 0.45 && (name === 'high' || name === 'mid')) {
            name = name === 'high' ? 'mid' : 'low'; this.bgMul = T[name].mul; mark();
            if (!T[name].veil) this.draws = this.draws.filter((x) => { if (x.kind !== 'veil') return true; x.cv.style.display = 'none'; return false; });
          }
          frames = 0; slow = 0; win = now;
        }
      }
      const dt = Math.min(0.05, (now - last) / 1000); last = now; lastDraw = now;
      for (const x of this.draws) { try { x.d(dt); } catch (e) {} }
      if (!t.fps) cancelAnimationFrame(this.raf);  // still: one frame, no motion
    };
    this.raf = requestAnimationFrame(loop);
  }
  componentWillUnmount() { cancelAnimationFrame(this.raf); }
'''
CONSTS = ('this.SRC = { VERT: ' + js_str(VERT) + ', GRAIN: ' + js_str(GRAIN_FRAG) + ', VF: ' + js_str(VEIL_FIELD) + ', VC: ' + js_str(VEIL_COMP) + ' };')

GRAIN_OPTS = "{ colors: ['#09090B', '#0B1107', '#121C09', '#22330D', '#4C6E17', '#94C22A'], angle: 55, speed: 1, flow: 0.8, scale: 1, silk: 0.35, contrast: 1, saturation: 1, res: 0.5 }"
VEIL_OPTS = "{ color: '#B8F03A', speed: 0.5, scale: 1, rotation: 0, brightness: 0.5, glow: 0.4, opacity: 0.72, res: 0.75 }"

CSS = ('.nogl{background:radial-gradient(900px 600px at 85% 0%,rgba(200,255,61,.18),rgba(9,9,11,0) 70%),#09090B}'
       '.glass{background:rgba(14,14,18,.58);-webkit-backdrop-filter:blur(14px);backdrop-filter:blur(14px);border:1px solid rgba(244,244,240,.08)}')

def hero(label):
    return '''  <section style="position: relative; height: 860px; overflow: hidden">
    <canvas id="bgA" aria-hidden="true" style="position: absolute; inset: 0; width: 100%; height: 100%; display: block"></canvas>
    <div aria-hidden="true" class="grain" style="position: absolute; inset: 0; opacity: .06; pointer-events: none"></div>
    ''' + NAV + '''
    <span style="position: absolute; right: 56px; bottom: 32px; z-index: 6; padding: 7px 13px; border-radius: 999px; background: rgba(9,9,11,.7); border: 1px solid #2E2E36; font-size: 12px; font-weight: 600; color: #C9C9CF">''' + label + '''</span>
    <div style="position: relative; z-index: 4; padding: 150px 56px 0; display: flex; flex-direction: column; align-items: flex-start; max-width: 900px">
      <span style="font-size: 13px; font-weight: 600; letter-spacing: .18em; color: #C8FF3D">WEB STUDIO · DHAKA</span>
      <h1 style="margin: 22px 0 0; font-family: 'Space Grotesk', sans-serif; font-size: 92px; font-weight: 700; letter-spacing: -.055em; line-height: .98">What do you run?<br><span style="color: #A9A9B2">We’ll show you its </span><span style="color: #C8FF3D">website.</span></h1>
      <p style="margin: 28px 0 0; max-width: 560px; font-size: 18px; line-height: 1.6; color: #C9C9CF">Websites for Dhaka’s shops, cafés, events and creators. Free first mockup, ready in 10–15 days on average.</p>
      <div style="margin-top: 34px; display: flex; gap: 10px"><button type="button" class="pl" aria-pressed="true">A shop</button><button type="button" class="pl" aria-pressed="false">A café</button><button type="button" class="pl" aria-pressed="false">An event</button><button type="button" class="pl" aria-pressed="false">I'm a creator</button></div>
      <a href="#mockup" class="cta" style="margin-top: 26px">Get a free mockup →</a>
    </div>
  </section>'''

def section(canvas_id, label):
    cv = ('<canvas id="' + canvas_id + '" aria-hidden="true" style="position: absolute; inset: 0; width: 100%; height: 100%; display: block"></canvas>\n    <div aria-hidden="true" class="grain" style="position: absolute; inset: 0; opacity: .05; pointer-events: none"></div>') if canvas_id else ''
    tag = ('<span style="position: absolute; right: 56px; bottom: 32px; z-index: 6; padding: 7px 13px; border-radius: 999px; background: rgba(9,9,11,.7); border: 1px solid #2E2E36; font-size: 12px; font-weight: 600; color: #C9C9CF">' + label + '</span>') if label else ''
    cards = ''
    for t, d, b in [('Shops', 'Product pages and checkout with bKash, Nagad, card or cash on delivery.', 'Order #2041 · Paid'),
                    ('Cafés', 'A menu people can order from, with table booking and pickup times.', 'Table for 4 · 8:00 PM'),
                    ('Events', 'Tickets, access codes and QR check-in at the door.', 'VIP · 18 / 40 left')]:
        cards += '''<div class="glass" style="flex: 1; border-radius: 22px; padding: 28px; display: flex; flex-direction: column; gap: 12px; min-height: 250px">
          <span style="width: 40px; height: 40px; border-radius: 12px; background: rgba(200,255,61,.12); border: 1px solid rgba(200,255,61,.35)"></span>
          <h3 style="margin: 8px 0 0; font-family: 'Space Grotesk', sans-serif; font-size: 28px; letter-spacing: -.03em">''' + t + '''</h3>
          <p style="margin: 0; color: #B4B4BC; font-size: 15px; line-height: 1.6">''' + d + '''</p>
          <span style="margin-top: auto; align-self: flex-start; padding: 7px 12px; border-radius: 999px; background: rgba(9,9,11,.6); border: 1px solid #2E2E36; font-size: 12.5px; font-weight: 600; color: #E4E4E0">● ''' + b + '''</span>
        </div>'''
    return '''  <section style="position: relative; height: 700px; overflow: hidden; border-top: 1px solid rgba(244,244,240,.05)">
    ''' + cv + '''
    ''' + tag + '''
    <div style="position: relative; z-index: 4; padding: 110px 56px 0">
      <span style="font-size: 13px; font-weight: 600; letter-spacing: .18em; color: #C8FF3D">WHAT WE BUILD</span>
      <h2 style="margin: 16px 0 44px; font-family: 'Space Grotesk', sans-serif; font-size: 56px; font-weight: 700; letter-spacing: -.045em; line-height: 1">Sites that sell, book and check people in.</h2>
      <div style="display: flex; gap: 18px">''' + cards + '''</div>
    </div>
  </section>'''

def board(title, body, bgs):
    script = ('class Component extends DCLogic {\n  componentDidMount() {\n    ' + CONSTS + '\n    this.startBackgrounds([' + ', '.join(bgs) + ']);\n  }\n' + ENGINE +
              '  renderVals() { return {}; }\n}')
    full = ('<div style="position: relative; background: #09090B; color: #F4F4F0; font-family: Inter, system-ui, sans-serif; overflow: hidden">\n' + body + '\n</div>')
    return page(title, CSS, full, script, h=1560)

# 1) Grainient everywhere: one canvas behind the whole board
g_body = ('''  <canvas id="bgAll" aria-hidden="true" style="position: absolute; inset: 0; width: 100%; height: 100%; display: block"></canvas>
''' + hero('Grainient · whole page').replace('<canvas id="bgA" aria-hidden="true" style="position: absolute; inset: 0; width: 100%; height: 100%; display: block"></canvas>', '')
          + '\n' + section(None, ''))
# 2) Dark Veil everywhere
v_body = g_body.replace('Grainient · whole page', 'Dark Veil · whole page')
# 3) Both: Grainient behind the hero, Dark Veil behind the section
b_body = (hero('Grainient · hero').replace('<canvas id="bgA" aria-hidden="true" style="position: absolute; inset: 0; width: 100%; height: 100%; display: block">', '<canvas id="bgA" aria-hidden="true" style="position: absolute; inset: 0; width: 100%; height: 100%; display: block; -webkit-mask-image: linear-gradient(#000 62%, transparent); mask-image: linear-gradient(#000 62%, transparent)">')
          + '\n' + section('bgB', 'Dark Veil · section').replace('<canvas id="bgB" aria-hidden="true" style="position: absolute; inset: 0; width: 100%; height: 100%; display: block">', '<canvas id="bgB" aria-hidden="true" style="position: absolute; inset: 0; width: 100%; height: 100%; display: block; -webkit-mask-image: linear-gradient(transparent, #000 35%); mask-image: linear-gradient(transparent, #000 35%)">').replace('border-top: 1px solid rgba(244,244,240,.05)', 'border-top: 0'))

# 4) Mixed: both layers behind the whole page, blended as light, no boundary anywhere
MIX_CANVASES = '''  <canvas id="bgG" aria-hidden="true" style="position: absolute; inset: 0; width: 100%; height: 100%; display: block; -webkit-mask-image: linear-gradient(#000 0%, #000 30%, rgba(0,0,0,.4) 100%); mask-image: linear-gradient(#000 0%, #000 30%, rgba(0,0,0,.4) 100%)"></canvas>
  <canvas id="bgV" aria-hidden="true" style="position: absolute; inset: 0; width: 100%; height: 100%; display: block; mix-blend-mode: screen; -webkit-mask-image: linear-gradient(rgba(0,0,0,.2) 0%, rgba(0,0,0,.85) 45%, #000 100%); mask-image: linear-gradient(rgba(0,0,0,.2) 0%, rgba(0,0,0,.85) 45%, #000 100%)"></canvas>
  <div aria-hidden="true" class="grain" style="position: absolute; inset: 0; opacity: .06; pointer-events: none"></div>
'''
d_body = (MIX_CANVASES
          + hero('Grainient + Dark Veil · mixed').replace('<canvas id="bgA" aria-hidden="true" style="position: absolute; inset: 0; width: 100%; height: 100%; display: block"></canvas>', '').replace('<div aria-hidden="true" class="grain" style="position: absolute; inset: 0; opacity: .06; pointer-events: none"></div>', '')
          + '\n' + section(None, '').replace('border-top: 1px solid rgba(244,244,240,.05)', 'border-top: 0'))
MIX_GRAIN = GRAIN_OPTS.replace("'#22330D', '#4C6E17', '#94C22A'", "'#1B290B', '#3A5512', '#729A22'")
MIX_VEIL = VEIL_OPTS.replace("opacity: 0.72", "opacity: 0.55").replace("rotation: 0", "rotation: 18")

# 5) Calm mix: same idea, mostly dark; lime only as a thin edge of light
CALM_GRAIN = "{ colors: ['#09090B', '#0A0C09', '#0E120B', '#151D0F', '#223015', '#3E561B', '#6F8F25'], angle: 55, speed: 0.8, flow: 0.8, scale: 1, silk: 0.35, contrast: 1, saturation: 0.85, res: 0.5 }"
CALM_VEIL = "{ color: '#8FAE3C', speed: 0.4, scale: 1, rotation: 18, brightness: 0.45, glow: 0.35, opacity: 0.42, res: 0.75 }"
e_body = d_body.replace('Grainient + Dark Veil · mixed', 'Grainient + Dark Veil · calm mix')

files = {
  'BgCalm.dc.html': board('Webbo background · calm mix', e_body, ["['bgG', 'grain', " + CALM_GRAIN + "]", "['bgV', 'veil', " + CALM_VEIL + "]"]),
  'BgMixed.dc.html': board('Webbo background · Grainient and Dark Veil mixed', d_body, ["['bgG', 'grain', " + MIX_GRAIN + "]", "['bgV', 'veil', " + MIX_VEIL + "]"]),
  'BgGrainient.dc.html': board('Webbo background · Grainient', g_body, ["['bgAll', 'grain', " + GRAIN_OPTS + "]"]),
  'BgDarkVeil.dc.html': board('Webbo background · Dark Veil', v_body, ["['bgAll', 'veil', " + VEIL_OPTS + "]"]),
  'BgBoth.dc.html': board('Webbo background · Grainient + Dark Veil', b_body, ["['bgA', 'grain', " + GRAIN_OPTS + "]", "['bgB', 'veil', " + VEIL_OPTS + "]"]),
}
for n, s in files.items():
    open(OUT + n, 'w').write(s); print(n, len(s))

# ---- Full homepage with the calm mix: fixed behind everything, content scrolls over it ----
def main_calm():
    src = open('/home/claude/webbo-build/orig/Main.dc.html').read()
    lines = src.split('\n')
    i = next(k for k, l in enumerate(lines) if l.startswith('  <div aria-hidden="true" style="position: absolute; inset: 0; z-index: -1; pointer-events: none; overflow: hidden">'))
    lines[i] = ('  <div aria-hidden="true" style="position: fixed; inset: 0; z-index: -1; pointer-events: none">'
                '<canvas id="bgG" style="position: absolute; inset: 0; width: 100%; height: 100%; display: block; -webkit-mask-image: linear-gradient(#000 0%, #000 30%, rgba(0,0,0,.4) 100%); mask-image: linear-gradient(#000 0%, #000 30%, rgba(0,0,0,.4) 100%)"></canvas>'
                '<canvas id="bgV" style="position: absolute; inset: 0; width: 100%; height: 100%; display: block; mix-blend-mode: screen; -webkit-mask-image: linear-gradient(rgba(0,0,0,.2) 0%, rgba(0,0,0,.85) 45%, #000 100%); mask-image: linear-gradient(rgba(0,0,0,.2) 0%, rgba(0,0,0,.85) 45%, #000 100%)"></canvas>'
                '<div class="grain" style="position: absolute; inset: 0; opacity: .05"></div></div>')
    s = '\n'.join(lines)
    s = s.replace('<title>Webbo · Homepage</title>', '<title>Webbo · Homepage with the calm background</title>', 1)
    s = s.replace('</style>\n</helmet>', CSS + '\n</style>\n</helmet>', 1)
    eng = ENGINE.replace('  componentWillUnmount() { cancelAnimationFrame(this.raf); }\n', '')
    s = s.replace('  componentDidMount() {\n', '  componentDidMount() {\n    ' + CONSTS + "\n    this.startBackgrounds([['bgG', 'grain', " + CALM_GRAIN + "], ['bgV', 'veil', " + CALM_VEIL + ']]);\n', 1)
    s = s.replace('  componentWillUnmount() { ', '  componentWillUnmount() { cancelAnimationFrame(this.raf); ', 1)
    s = s.replace('class Component extends DCLogic {\n', 'class Component extends DCLogic {\n' + eng, 1)
    # no page-wide bands or lines: the fixed background must run through every section
    for x, y in [('<section id="process" style="border-top: 1px solid rgba(244,244,240,.06); border-bottom: 1px solid rgba(244,244,240,.06); background: linear-gradient(180deg, rgba(16,16,21,.55), rgba(13,13,16,.8) 50%, rgba(16,16,21,.55))">', '<section id="process">'),
                 ('<div aria-hidden="true" style="border-top: 1px solid rgba(244,244,240,.06); border-bottom: 1px solid rgba(244,244,240,.06); overflow: hidden; padding: 26px 0;', '<div aria-hidden="true" style="overflow: hidden; padding: 26px 0;')]:
        if 'overflow: hidden; padding: 26px 0;' in x and x not in s: continue  # the strip was removed from the homepage
        assert x in s, x[:40]; s = s.replace(x, y)
    open(OUT + 'MainCalm.dc.html', 'w').write(s)
    print('MainCalm.dc.html', len(s))
main_calm()

def phone_calm():
    src = open('/home/claude/webbo-build/orig/HomePhone.dc.html').read()
    lines = src.split('\n')
    i = next(k for k, l in enumerate(lines) if l.startswith('  <div aria-hidden="true" style="position: absolute; inset: 0; z-index: -1; pointer-events: none; overflow: hidden">'))
    lines[i] = ('  <div aria-hidden="true" style="position: fixed; inset: 0; z-index: -1; pointer-events: none">'
                '<canvas id="bgG" style="position: absolute; inset: 0; width: 100%; height: 100%; display: block; -webkit-mask-image: linear-gradient(#000 0%, #000 30%, rgba(0,0,0,.4) 100%); mask-image: linear-gradient(#000 0%, #000 30%, rgba(0,0,0,.4) 100%)"></canvas>'
                '<canvas id="bgV" style="position: absolute; inset: 0; width: 100%; height: 100%; display: block; mix-blend-mode: screen; -webkit-mask-image: linear-gradient(rgba(0,0,0,.2) 0%, rgba(0,0,0,.85) 45%, #000 100%); mask-image: linear-gradient(rgba(0,0,0,.2) 0%, rgba(0,0,0,.85) 45%, #000 100%)"></canvas>'
                '<div class="grain" style="position: absolute; inset: 0; opacity: .05"></div></div>')
    s = '\n'.join(lines)
    s = s.replace('</style>\n</helmet>', CSS + '\n</style>\n</helmet>', 1)
    eng = ENGINE.replace('  componentWillUnmount() { cancelAnimationFrame(this.raf); }\n', '')
    s = s.replace('  componentDidMount() {\n', '  componentDidMount() {\n    ' + CONSTS + "\n    this.startBackgrounds([['bgG', 'grain', " + CALM_GRAIN + "], ['bgV', 'veil', " + CALM_VEIL + ']]);\n', 1)
    s = s.replace('  componentWillUnmount() { ', '  componentWillUnmount() { cancelAnimationFrame(this.raf); ', 1)
    s = s.replace('class Component extends DCLogic {\n', 'class Component extends DCLogic {\n' + eng, 1)
    x = '<div aria-hidden="true" style="border-top: 1px solid rgba(244,244,240,.06); border-bottom: 1px solid rgba(244,244,240,.06); overflow: hidden;'
    s = s.replace(x, '<div aria-hidden="true" style="overflow: hidden;')  # strip removed; nothing to change if it is gone
    open(OUT + 'PhoneCalm.dc.html', 'w').write(s)
    print('PhoneCalm.dc.html', len(s))
phone_calm()
