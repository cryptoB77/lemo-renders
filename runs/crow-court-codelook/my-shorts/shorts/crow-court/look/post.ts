// Code look · THE PAINTED PICTURE. The 3D court is drawn once per frame with its depth, then turned into a painting: contact shade from the depth,
// ink lines of uneven thickness where surfaces break, brush strokes that stick to the world, the figures' coloured shadows laid over it, a palette
// knife filter that merges small tones, soft focus far and very near. The painted figures (canvases) go in by depth, sunlight wraps round them,
// then beams, glow, grade. All of it is written here; no picture is loaded.
import * as THREE from "three";
import { grainTile } from "./painter";
const V = "varying vec2 v; void main(){ v = uv; gl_Position = vec4(position.xy, 0.0, 1.0); }";
const COMMON = `precision highp float; precision highp sampler2D; varying vec2 v;
float h21(vec2 p){ p = fract(p * vec2(123.34, 345.45)); p += dot(p, p + 34.345); return fract(p.x * p.y); }
float vn(vec2 p){ vec2 i = floor(p), f = fract(p); f = f*f*(3.0-2.0*f); return mix(mix(h21(i), h21(i+vec2(1,0)), f.x), mix(h21(i+vec2(0,1)), h21(i+vec2(1,1)), f.x), f.y); }
float h31(vec3 p){ p = fract(p * vec3(0.1031, 0.1030, 0.0973)); p += dot(p, p.yzx + 33.33); return fract((p.x + p.y) * p.z); }
float vn3(vec3 p){ vec3 i = floor(p), f = fract(p); f = f*f*(3.0-2.0*f); vec2 e = vec2(0,1); return mix(mix(mix(h31(i+e.xxx),h31(i+e.yxx),f.x),mix(h31(i+e.xyx),h31(i+e.yyx),f.x),f.y),mix(mix(h31(i+e.xxy),h31(i+e.yxy),f.x),mix(h31(i+e.xyy),h31(i+e.yyy),f.x),f.y),f.z); }
float fbm(vec2 p){ float s = 0.0, a = 0.5; for (int i = 0; i < 4; i++) { s += a*vn(p); p = p*2.03 + 7.1; a *= 0.5; } return s; }
uniform float near, far; float vz(float d){ return near * far / (far - d * (far - near)); }`;
export const LAYERS = 5;   // 0 far people, 1 tiger, 2 crow, 3 boy, 4 paws, dust, front bits
const COMBINE = `${COMMON}
uniform sampler2D tC, tD, tG, tL[${LAYERS}]; uniform vec2 px; uniform mat4 iP, W, PV; uniform vec3 cam, fwd, sunD, shD; uniform float T, inkW, lz[${LAYERS}], aoR; uniform vec3 anc[${LAYERS}];
vec3 wpos(vec2 u, float d){ vec4 p = iP * vec4(u*2.0-1.0, d*2.0-1.0, 1.0); return (W * vec4(p.xyz/p.w, 1.0)).xyz; }
vec3 tone(vec3 c){ c *= 1.02; float s = 0.76, d = 0.15, x = min(c.r, min(c.g, c.b)), o = x < 0.08 ? x - 6.25*x*x : 0.04; c -= o; float p = max(c.r, max(c.g, c.b)); if (p >= s) { float dd = 1.0 - s, np = 1.0 - dd*dd/(p + dd - s); c *= np/p; float g = 1.0 - 1.0/(d*(p-np)+1.0); c = mix(c, vec3(np), g); } return pow(max(c, 0.0), vec3(1.0/2.2)); }
vec3 sky(vec3 d){ float h = max(d.y, 0.0); vec3 c = mix(vec3(0.97,0.94,0.84), vec3(0.52,0.81,0.98), smoothstep(0.0,0.13,h)); c = mix(c, vec3(0.36,0.71,0.96), smoothstep(0.12,0.5,h)); c = mix(c, vec3(0.30,0.62,0.90), smoothstep(0.65,1.0,h));
  vec2 uv = d.xz/(h + 0.4)*1.9 + vec2(T*0.012 + 3.3, 1.7); float w = fbm(uv*vec2(1.0,1.7) + 2.7), e = fbm(uv*4.0 + 9.0), m = smoothstep(0.48,0.66,w + 0.16*(e-0.5)); float up = fbm(uv*vec2(1.0,1.7) + 2.7 + vec2(0.16,0.2)); vec3 cl = mix(vec3(0.78,0.84,0.95), vec3(1.0,0.975,0.91), smoothstep(-0.03,0.1,w-up+0.03)); c = mix(c, cl, m*0.7);
  float b = fbm(uv*vec2(9.0,2.2) + 4.0); c *= 0.97 + 0.07*b; float s = max(dot(d, sunD), 0.0); c = mix(c, vec3(1.0,0.95,0.78), 0.26*pow(s, 7.0) + 0.3*pow(s, 40.0)); return c; }
void main(){ vec4 q = texture2D(tC, v); float d = texture2D(tD, v).r, a = clamp(q.a, 0.0, 1.0), z = vz(d); vec3 P = wpos(v, d), ray = normalize(wpos(v, 0.9) - cam); vec3 c = sky(ray);
  if (a > 0.003) { vec3 s = tone(q.rgb / max(a, 0.001) * step(0.001, a)); 
    vec3 dx = dFdx(P), dy = dFdy(P), n = normalize(cross(dx, dy)); if (dot(n, ray) > 0.0) n = -n;
    // brush strokes that belong to the surface, not to the lens
    vec3 an = abs(n); vec2 g = an.y > max(an.x, an.z) ? P.xz : an.x > an.z ? P.zy : P.xy; float br = texture2D(tG, g*0.9).r - 0.5, br2 = texture2D(tG, g*0.31 + 0.37).r - 0.5; float wear = vn3(P*1.3) - 0.5; if (n.y > 0.7) s = min(s*mix(vec3(1.0), vec3(1.24,1.2,1.06), smoothstep(0.2, 0.5, s.r)), 1.0);
    s *= 1.0 + (br*0.6 + br2*0.75) * (0.45 + 0.4*dot(s, vec3(0.33))); s = mix(s, s*vec3(1.05,1.0,0.94), clamp(wear*1.4 + 0.3, 0.0, 1.0)); s = mix(s, s*vec3(0.9,0.93,1.12), clamp(-wear*1.6, 0.0, 0.6));
    // contact shade: how much of the near space is filled
    float o = 0.0, R = aoR; float an0 = h21(gl_FragCoord.xy)*6.283; for (int i = 0; i < 14; i++) { float fi = float(i), r = (fi + 0.6)/14.0, t = an0 + fi*2.4; vec2 u = v + vec2(cos(t), sin(t)) * r * R / z * vec2(px.x/px.y, 1.0); float zz = vz(texture2D(tD, u).r), dz = z - zz; o += smoothstep(0.012, 0.07, dz) * smoothstep(0.75, 0.2, dz); } o /= 14.0; s = mix(s, s*vec3(0.42,0.27,0.40), clamp(o*1.5, 0.0, 0.88));
    // the figures' shadows: walk from the surface towards the light until the ray meets the figure's plane
    float sh = 0.0; for (int i = 1; i < ${LAYERS}; i++) { float den = dot(-shD, fwd); float t = dot(anc[i] - P, fwd) / den; if (t > 0.02 && t < 5.0) { vec3 Q = P - shD*t; vec4 k = PV * vec4(Q, 1.0); vec2 u = k.xy/k.w*0.5 + 0.5; float lod = clamp(1.4 + t*0.85, 0.0, 6.0), al = 0.0; if (u.x > -0.1 && u.x < 1.1 && u.y > -0.1 && u.y < 1.1) { 
        ${Array.from({ length: LAYERS }, (_, i) => `if (i == ${i}) al = textureLod(tL[${i}], u, lod).a;`).join(" ")} } sh = max(sh, smoothstep(0.12, 0.85, al) * (0.86 - 0.08*min(t, 2.5))); } }
    s = mix(s, s*vec3(0.44,0.33,0.52) + vec3(0.02,0.0,0.03), sh);
    // ink: raw depth is linear across any flat face, so its second difference is zero there and jumps where the surface breaks
    float nz = vn3(P*vec3(5.0,5.0,5.0)), nz2 = vn3(P*17.0), r = inkW * (0.35 + 1.25*nz + 0.35*nz2) * clamp(2.6/z + 0.42, 0.5, 1.7); vec2 e = px*r; float k = 0.0, kc = 0.0; for (int i = 0; i < 4; i++) { float t = float(i)*0.7854 + 0.2; vec2 w = vec2(cos(t), sin(t))*e; float l = (texture2D(tD, v+w).r + texture2D(tD, v-w).r - 2.0*d) / (1.0 - d + 1e-7); k = max(k, l); kc = max(kc, -l); }
    float ln = smoothstep(0.0035, 0.011, k)*0.62; ln = max(ln, smoothstep(0.03, 0.08, k)); 
    float hl = 0.0; { vec2 w = e*2.1*normalize(vec2(-0.6, 0.8)); float l = (texture2D(tD, v+w).r + texture2D(tD, v-w).r - 2.0*d) / (1.0 - d + 1e-7); hl = smoothstep(0.004, 0.014, l); }
    s = mix(s, min(s*1.35 + vec3(0.16,0.11,0.04), 1.0), hl*(1.0-ln)*0.55*(1.0-sh));
    float fz = smoothstep(26.0, 7.0, z); s = mix(s, s*0.16 + vec3(0.075,0.025,0.03)*0.8, ln*(0.35 + 0.6*fz));
    // air: far things go lighter and warmer
    s = mix(s, vec3(0.965,0.915,0.80), clamp((z-5.5)/28.0, 0.0, 0.40)); c = mix(c, s, a); }
  gl_FragColor = vec4(c, 1.0); }`;
const PAINT = `${COMMON}
uniform sampler2D tC, tD; uniform vec2 px; uniform float focA, focB, nearB;
void main(){ float d = texture2D(tD, v).r, z = vz(d); float coc = smoothstep(focA, focB, z) * 7.5 + smoothstep(nearB, nearB*0.45, z) * 8.0; vec3 c;
  if (coc > 1.2) { vec3 s = vec3(0.0); float w = 0.0; for (int i = 0; i < 40; i++) { float fi = float(i), r = sqrt((fi + 0.5)/40.0)*coc, t = fi*2.39996; vec2 u = v + vec2(cos(t), sin(t))*r*px; float zz = vz(texture2D(tD, u).r), k = zz > z*0.8 ? 1.0 : 0.03; vec3 q = texture2D(tC, u).rgb; k *= 1.0 + 0.9*smoothstep(0.75, 1.0, dot(q, vec3(0.33))); s += q*k; w += k; } c = s/w; }
  else { // palette knife: of eight overlapping neighbourhoods take the calmest
    vec3 m[4]; vec3 s2[4]; for (int k = 0; k < 4; k++) { m[k] = vec3(0.0); s2[k] = vec3(0.0); } const int R = 3; vec3 q;
    for (int j = -R; j <= R; j++) for (int i = -R; i <= R; i++) { q = texture2D(tC, v + vec2(float(i), float(j))*px*1.15).rgb; vec3 qq = q*q; if (i <= 0 && j <= 0) { m[0] += q; s2[0] += qq; } if (i >= 0 && j <= 0) { m[1] += q; s2[1] += qq; } if (i >= 0 && j >= 0) { m[2] += q; s2[2] += qq; } if (i <= 0 && j >= 0) { m[3] += q; s2[3] += qq; } }
    vec3 o = vec3(0.0); float W = 0.0; float n = 16.0; for (int k = 0; k < 4; k++) { vec3 a = m[k]/n, va = abs(s2[k]/n - a*a); float w = 1.0/(1.0 + pow(1400.0*(va.r+va.g+va.b), 3.0)); o += a*w; W += w; } c = mix(texture2D(tC, v).rgb, o/max(W, 1e-9), W > 1e-9 ? 0.8 : 0.0); }
  gl_FragColor = vec4(c, coc); }`;
const COMP = `${COMMON}
uniform sampler2D tC, tD, tL[${LAYERS}]; uniform float lz[${LAYERS}], T, beam; uniform vec2 px, sunS, bO; uniform float bA;
void lay(inout vec3 c, sampler2D t, float z, float sz, float wrap){ vec4 q = texture2D(t, v); if (q.a < 0.004) return; float vis = smoothstep(z - 0.02, z + 0.02, sz); vec3 f = q.rgb/max(q.a, 0.004);
  // sunlight from behind bleeds round the edges, plus a clean lit edge on the sun side
  float b1 = textureLod(t, v, 3.2).a, b2 = textureLod(t, v + sunS*7.0*px, 1.6).a; vec3 bg = textureLod(tC, v, 4.5).rgb; f = 1.0 - (1.0 - f)*(1.0 - bg*vec3(1.0,0.9,0.72)*(1.0 - smoothstep(0.45, 1.0, b1))*0.5*wrap); f += vec3(0.42,0.30,0.12)*(1.0 - smoothstep(0.15, 0.8, b2))*wrap;
  // the figure as one solid body: a broad shadow side away from the sun, a warm plane towards it, at two sizes
  vec2 dr = normalize(sunS)*vec2(px.x/px.y, 1.0); float lk = log2(1.0/(px.y*960.0)); float s1 = textureLod(t, v - dr*0.017, 3.6 + lk).a, s2 = textureLod(t, v - dr*0.040, 5.0 + lk).a, l1 = textureLod(t, v + dr*0.012, 3.0 + lk).a; float shd = clamp((1.0 - smoothstep(0.25, 0.95, s1))*0.62 + (1.0 - smoothstep(0.15, 0.9, s2))*0.5, 0.0, 1.0)*wrap, lit = (1.0 - smoothstep(0.3, 0.95, l1))*wrap;
  f = mix(f, f*vec3(0.46,0.33,0.52), shd*0.62); f = 1.0 - (1.0 - f)*(1.0 - vec3(0.34,0.23,0.08)*lit*(1.0 - 0.6*shd));
  c = mix(c, f, q.a*vis); }
void main(){ vec4 e = texture2D(tC, v); vec3 c = e.rgb; float sz = vz(texture2D(tD, v).r); 
  // dark soft halo so a figure lifts off the wall
  for (int i = 0; i < 1; i++) { float h = max(textureLod(tL[3], v + vec2(-4.0, 6.0)*px, 4.6).a, textureLod(tL[2], v + vec2(-3.0, 5.0)*px, 4.6).a*0.7); c = mix(c, c*vec3(0.74,0.66,0.76), h*0.26); }
  lay(c, tL[0], lz[0], sz, 0.6);
  vec2 q = (v - bO)*vec2(px.y/px.x, 1.0); float s = q.x*cos(bA) + q.y*sin(bA), l = -q.x*sin(bA) + q.y*cos(bA); float n = vn(vec2(s*9.0 + T*0.05, 1.0))*0.6 + vn(vec2(s*23.0 - T*0.07, 4.0))*0.4; float bm = smoothstep(-0.42, -0.12, s)*smoothstep(0.30, 0.02, s)*(0.5 + 0.6*n)*smoothstep(-1.5, 0.3, l); vec3 bc = vec3(1.0,0.90,0.68);
  c = 1.0 - (1.0 - c)*(1.0 - bc*bm*beam*0.5);
  lay(c, tL[1], lz[1], sz, 1.0); lay(c, tL[2], lz[2], sz, 1.0); lay(c, tL[3], lz[3], sz, 1.0);
  c = 1.0 - (1.0 - c)*(1.0 - bc*bm*beam*0.16);
  lay(c, tL[4], lz[4], sz, 0.6); gl_FragColor = vec4(c, 1.0); }`;
const FINAL = `${COMMON}
uniform sampler2D tC, tG; uniform vec2 px, shake; uniform float T, flash;
void main(){ vec2 u = (v - 0.5)*(1.0 - 2.0*max(abs(shake.x), abs(shake.y))) + 0.5 + shake; vec3 c = texture2D(tC, u).rgb; vec3 b = vec3(0.0); for (int i = 0; i < 3; i++) { vec3 k = textureLod(tC, u, 3.0 + float(i)*1.2).rgb; float l = max(k.r, max(k.g, k.b)); b += k*smoothstep(0.72, 1.0, l); } c = 1.0 - (1.0 - c)*(1.0 - b/3.0*vec3(0.34,0.28,0.18));
  float l = dot(c, vec3(0.3,0.59,0.11)); c = mix(vec3(l), c, 1.13); c = mix(c*vec3(0.95,0.95,1.10), c*vec3(1.025,1.0,0.965), smoothstep(0.12, 0.62, l)); c = mix(c, c*c*(3.0-2.0*c), 0.34);
  vec2 q = v - vec2(0.5, 0.53); float vg = smoothstep(0.95, 0.34, length(q*vec2(0.92,0.86))*1.5); c *= mix(vec3(0.80,0.75,0.80), vec3(1.0), vg); float g = texture2D(tG, v*vec2(2.1,3.7)).r - 0.5; c *= 1.0 + g*0.10; c += (h21(gl_FragCoord.xy + floor(T*30.0)*7.0) - 0.5)*0.012; c += flash; gl_FragColor = vec4(clamp(c, 0.0, 1.0), 1.0); }`;

export type LayerInfo = { canvas: HTMLCanvasElement; z: number; anchor: THREE.Vector3 };
export const mountPost = (gl: THREE.WebGLRenderer, k = 0.75) => {
  const size = gl.getDrawingBufferSize(new THREE.Vector2()), W = size.x, H = size.y, w = Math.round(W * k), h = Math.round(H * k);
  const rt = (x: number, y: number, o: THREE.RenderTargetOptions = {}) => new THREE.WebGLRenderTarget(x, y, { type: THREE.HalfFloatType, minFilter: THREE.LinearFilter, magFilter: THREE.LinearFilter, depthBuffer: false, colorSpace: THREE.NoColorSpace, ...o });
  const A = rt(w, h, { depthBuffer: true, samples: 4 }); A.depthTexture = new THREE.DepthTexture(w, h, THREE.FloatType); const B = rt(w, h), C = rt(w, h, { generateMipmaps: true, minFilter: THREE.LinearMipmapLinearFilter }), D = rt(W, H, { generateMipmaps: true, minFilter: THREE.LinearMipmapLinearFilter });
  const grain = new THREE.CanvasTexture(grainTile()); grain.wrapS = grain.wrapT = THREE.RepeatWrapping; grain.generateMipmaps = true; grain.minFilter = THREE.LinearMipmapLinearFilter; grain.anisotropy = 4;
  const blank = document.createElement("canvas"); blank.width = W; blank.height = H;
  const lt = Array.from({ length: LAYERS }, () => { const t = new THREE.CanvasTexture(blank); t.premultiplyAlpha = true; t.generateMipmaps = true; t.minFilter = THREE.LinearMipmapLinearFilter; t.colorSpace = THREE.NoColorSpace; return t; });
  const sc = new THREE.Scene(), oc = new THREE.OrthographicCamera(-1, 1, 1, -1, 0, 1), quad = new THREE.Mesh(new THREE.PlaneGeometry(2, 2)); quad.frustumCulled = false; sc.add(quad);
  const mat = (f: string, u: Record<string, unknown>) => new THREE.ShaderMaterial({ vertexShader: V, fragmentShader: f, depthTest: false, depthWrite: false, toneMapped: false, uniforms: Object.fromEntries(Object.entries({ near: 0.1, far: 400, ...u }).map(([a, b]) => [a, { value: b }])) });
  const px = new THREE.Vector2(1 / w, 1 / h), PX = new THREE.Vector2(1 / W, 1 / H);
  const mC = mat(COMBINE, { tC: A.texture, tD: A.depthTexture, tG: grain, tL: lt, px, iP: new THREE.Matrix4(), W: new THREE.Matrix4(), PV: new THREE.Matrix4(), cam: new THREE.Vector3(), fwd: new THREE.Vector3(), sunD: new THREE.Vector3(), shD: new THREE.Vector3(), T: 0, inkW: 1.5 * (w / 810), lz: Array(LAYERS).fill(1), anc: Array.from({ length: LAYERS }, () => new THREE.Vector3()), aoR: 0.2 });
  const mP = mat(PAINT, { tC: B.texture, tD: A.depthTexture, px, focA: 6, focB: 16, nearB: 1.1 }), mK = mat(COMP, { tC: C.texture, tD: A.depthTexture, tL: lt, lz: Array(LAYERS).fill(1), T: 0, beam: 1, px: PX, sunS: new THREE.Vector2(-0.6, 0.8), bO: new THREE.Vector2(0.3, 0.8), bA: 0.6 }), mF = mat(FINAL, { tC: D.texture, tG: grain, px: PX, shake: new THREE.Vector2(), T: 0, flash: 0 });
  const pass = (m: THREE.ShaderMaterial, t: THREE.WebGLRenderTarget | null) => { quad.material = m; gl.setRenderTarget(t); gl.render(sc, oc); };
  return { W, H, render: (scene: THREE.Scene, cam: THREE.PerspectiveCamera, L: LayerInfo[], o: { t: number; sun: THREE.Vector3; shadowDir: THREE.Vector3; focus: [number, number]; near: number; beam: number; beamAt: THREE.Vector3; beamA: number; shake: [number, number]; flash?: number }) => {
    const u = mC.uniforms, f = cam.getWorldDirection(new THREE.Vector3()); for (const m of [mC, mP, mK]) { m.uniforms.near.value = cam.near; m.uniforms.far.value = cam.far; }
    L.forEach((l, i) => { if (lt[i].image !== l.canvas) lt[i].image = l.canvas; lt[i].needsUpdate = true; u.lz.value[i] = mK.uniforms.lz.value[i] = l.z; u.anc.value[i].copy(l.anchor); });
    u.iP.value.copy(cam.projectionMatrixInverse); u.W.value.copy(cam.matrixWorld); u.PV.value.multiplyMatrices(cam.projectionMatrix, cam.matrixWorldInverse); u.cam.value.copy(cam.position); u.fwd.value.copy(f); u.sunD.value.copy(o.sun).normalize(); u.shD.value.copy(o.shadowDir).normalize(); u.T.value = o.t;
    mP.uniforms.focA.value = o.focus[0]; mP.uniforms.focB.value = o.focus[1]; mP.uniforms.nearB.value = o.near; const b = o.beamAt.clone().project(cam); mK.uniforms.bO.value.set(b.x * 0.5 + 0.5, b.y * 0.5 + 0.5); mK.uniforms.bA.value = o.beamA; mK.uniforms.beam.value = o.beam; mK.uniforms.T.value = o.t; mF.uniforms.T.value = o.t; mF.uniforms.shake.value.set(...o.shake); mF.uniforms.flash.value = o.flash ?? 0;
    const ac = gl.autoClear, cc = gl.getClearColor(new THREE.Color()), ca = gl.getClearAlpha(); gl.setClearColor(0x000000, 0); gl.autoClear = true; gl.setRenderTarget(A); gl.clear(); gl.render(scene, cam); pass(mC, B); pass(mP, C); pass(mK, D); pass(mF, null); gl.setClearColor(cc, ca); gl.autoClear = ac; } };
};
export type Post = ReturnType<typeof mountPost>;
