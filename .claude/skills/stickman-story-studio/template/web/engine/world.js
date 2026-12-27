// Generic stage for every short: painted sky dome, camera-relative sun (two-tone shading), fog = horizon, painted
// cloud billboards, lit character cards with contact shadows, effect cards. The story module builds its sets once
// (build(root)) and returns a per-frame spec (frame(f)); World.update() poses everything from that spec.
// Adapted from the repo's bridge world.ts, with all bridge-specific geometry removed.
import * as THREE from "three";
import { cloudHD, ctex } from "./paint.js";
import { Pen, bodyFront, bodySide, fxContact, fxShadow } from "./toon.js";
import { LIGHTS, LOOK } from "./lights.js";
import { TONE, CHAR, untone } from "./shade.js";
import { NOINK } from "./ink.js";
import { Pool, Actor, Fx } from "./cast.js";
import { alive } from "./life.js";

const V = (x, y, z) => new THREE.Vector3(x, y, z);
const q = (v, n = 120) => Math.round(v * n) / n;
const fkey = (o) => JSON.stringify(o, (_k, v) => (typeof v === "number" ? q(v) : v));
/** drawing resolution by distance (canvas w, h, scale from the 600 x 1000 design) */
const tier = (d) => d < 3.2 ? [1440, 2400, 2.4] : d < 6.5 ? [960, 1600, 1.6] : d < 16 ? [480, 800, 0.8] : [240, 400, 0.4];

const discTex = () => ctex("sunDisc", 128, 128, (g) => {
  const gr = g.createRadialGradient(64, 64, 58, 64, 64, 64); gr.addColorStop(0, "rgba(255,255,255,1)"); gr.addColorStop(1, "rgba(255,255,255,0)");
  g.fillStyle = gr; g.fillRect(0, 0, 128, 128);
});

export class World {
  constructor(story) {
    this.story = story;
    this.root = new THREE.Group();
    this.pool = new Pool(); this.actors = []; this.fxs = [];
    this.fog = new THREE.Fog("#bccbec", 25, 420);
    const R = this.root;
    this.skyMat = new THREE.ShaderMaterial({
      uniforms: { c0: { value: new THREE.Color() }, c1: { value: new THREE.Color() }, c2: { value: new THREE.Color() },
        c3: { value: new THREE.Color() }, c4: { value: new THREE.Color() }, e: { value: new THREE.Vector4() } },
      vertexShader: "varying vec3 vP; void main(){ vP = normalize(position); gl_Position = projectionMatrix * modelViewMatrix * vec4(position, 1.0); }",
      fragmentShader: `uniform vec3 c0, c1, c2, c3, c4; uniform vec4 e; varying vec3 vP;
        void main(){ float el = asin(clamp(normalize(vP).y, -1.0, 1.0));
          vec3 c = mix(c0, c1, smoothstep(0.0, e.x, el)); c = mix(c, c2, smoothstep(e.x, e.y, el));
          c = mix(c, c3, smoothstep(e.y, e.z, el)); c = mix(c, c4, smoothstep(e.z, e.w, el)); gl_FragColor = vec4(c, 1.0); }`,
      side: THREE.BackSide, depthWrite: false, fog: false,
    });
    this.sky = new THREE.Mesh(new THREE.SphereGeometry(1100, 48, 24), this.skyMat);
    this.sky.renderOrder = -1; this.sky.frustumCulled = false; this.sky.layers.set(NOINK); R.add(this.sky);
    this.sunDisc = new THREE.Sprite(new THREE.SpriteMaterial({ map: discTex(), color: new THREE.Color(6.0, 4.4, 2.4), fog: false, depthWrite: false }));
    this.sunDisc.frustumCulled = false; this.sunDisc.layers.set(NOINK); R.add(this.sunDisc);
    this.hemi = new THREE.HemisphereLight("#cfe6ff", "#6c5c8c", 1.1);
    this.sun = new THREE.DirectionalLight("#fff0d6", 2.6);
    this.sun.castShadow = true; this.sun.shadow.mapSize.set(4096, 4096);
    R.add(this.hemi, this.sun, this.sun.target);
    // painted clouds on a ring
    this.cloudMaps = {};
    for (const k of Object.keys(LOOK)) this.cloudMaps[k] = [0, 1, 2, 3].map((i) => cloudHD(i, LOOK[k].cloud));
    this.clouds = [];
    for (let i = 0; i < 12; i++) {
      const a = (i / 12) * Math.PI * 2 + 0.3, d = 560 + (i % 3) * 70;
      const m = new THREE.Mesh(new THREE.PlaneGeometry(1, 1), new THREE.MeshBasicMaterial({ map: this.cloudMaps.day[i % 4], color: new THREE.Color(1.1, 1.1, 1.1), transparent: true, depthWrite: false, fog: false }));
      const w = 140 + (i % 4) * 35;
      m.position.set(Math.cos(a) * d, 70 + (i % 4) * 34, Math.sin(a) * d); m.scale.set(w, w / 2, 1);
      m.layers.set(NOINK); this.clouds.push(m); R.add(m);
    }
    this.frustum = new THREE.Frustum(); this.m4 = new THREE.Matrix4(); this.v = new THREE.Vector3(); this.sph = new THREE.Sphere();
    story.build(R, this);
  }
  actor(i) { while (this.actors.length <= i) this.actors.push(new Actor(this.root)); return this.actors[i]; }
  fx(i) { while (this.fxs.length <= i) this.fxs.push(new Fx(this.root)); return this.fxs[i]; }

  /** sun direction: az degrees from the camera's forward axis (+90 = screen right), el degrees up */
  sunDir(cam, az, el) {
    const fw = new THREE.Vector3(); cam.getWorldDirection(fw); fw.y = 0; fw.normalize();
    const A = THREE.MathUtils.degToRad(az), E = THREE.MathUtils.degToRad(el);
    const hx = fw.x * Math.cos(A) - fw.z * Math.sin(A), hz = fw.z * Math.cos(A) + fw.x * Math.sin(A);
    return V(hx * Math.cos(E), Math.sin(E), hz * Math.cos(E)).normalize();
  }

  /** sun direction of a shot, the same in every render worker: measured from the shot's first camera key */
  shotSun(cam, shot, az, el) {
    const k = shot?.cam?.[0];
    if (!k) return this.sunDir(cam, az, el);
    const c = cam.clone(); c.position.set(...k.pos); c.up.set(0, 1, 0); c.lookAt(...k.look); c.updateMatrixWorld();
    return this.sunDir(c, az, el);
  }

  update(f, cam, scene) {
    let S = this.story.frame(f, this);   // per-frame spec
    if (this.probe) S = { ...S, cam: this.probe.cam, people: this.probe.noPeople ? [] : S.people, flash: 0 };
    const L = LIGHTS[S.light], K = LOOK[S.light];
    let c = this.camOverride || S.cam;
    // Rick's Clips push: push:[frame, ...] on a shot, on the spoken word: 17% closer over 4 frames, back out over 6
    const shot = !this.probe && !this.camOverride && (this.story.SHOTS || []).find((s) => f >= s.a && f < s.b);
    for (const p of shot?.push || []) {
      const t = f - p, e = t <= 0 || t >= 10 ? 0 : t < 4 ? t / 4 : (10 - t) / 6, k = 1 + 0.17 * e * e * (3 - 2 * e);
      if (e) c = { ...c, pos: c.pos.map((v, i) => c.look[i] + (v - c.look[i]) / k) };
    }
    if (c !== S.cam) S = { ...S, cam: c };
    cam.position.set(...c.pos); cam.up.set(0, 1, 0); cam.lookAt(...c.look); cam.rotateZ(c.roll || 0);
    cam.fov = c.fov; cam.near = 0.1; cam.far = 1500; cam.updateProjectionMatrix(); cam.updateMatrixWorld();
    cam.layers.enable(NOINK);
    const focus = V(...c.look), dist = cam.position.distanceTo(focus);
    // sun frozen per shot: story passes sunKey (shot id) so it does not swim with camera moves
    // From the shot's FIRST CAMERA KEY, never from the frame being drawn (2026-12-27): "the first frame this page saw"
    // differs between render workers and lit every other frame from another angle (shadow flicker, Cadaver Synod).
    const suns = (this._suns ||= new Map());   // one per shot, kept: a cross-fade draws two shots in turn
    if (!suns.has(S.sunKey)) suns.set(S.sunKey, this.shotSun(cam, shot, S.sunAz ?? L.az, S.sunEl ?? L.el));
    const sunDir = suns.get(S.sunKey);
    this.hemi.color.set(L.sky); this.hemi.groundColor.set(L.ground); this.hemi.intensity = L.hemiI;
    this.sun.color.set(L.sunCol); this.sun.intensity = L.sunI;
    const Rr = THREE.MathUtils.clamp(dist * 1.15 + 7, 12, 70);
    this.sun.position.copy(focus).addScaledVector(sunDir, 220); this.sun.target.position.copy(focus);
    const sc = this.sun.shadow.camera;
    sc.left = -Rr; sc.right = Rr; sc.top = Rr; sc.bottom = -Rr; sc.near = 20; sc.far = 480; sc.updateProjectionMatrix();
    this.sun.shadow.bias = L.bias; this.sun.shadow.normalBias = L.normalBias * (Rr / 12);
    TONE.uLitCol.value.set(...L.lit); TONE.uShadeCol.value.set(...L.shade); TONE.uShadeLift.value.set(...L.lift);
    TONE.uLambert.value = L.lambert; TONE.uSideK.value = L.sideK; TONE.uTerm.value = L.term; TONE.uBounce.value.set(...K.bounce); TONE.uSat.value = K.sat;
    CHAR.uCharTint.value.set(...L.charTint); CHAR.uCharShade.value = L.charShade; CHAR.uGrad.value = L.charGrad;
    CHAR.uBodyGrad.value = L.bodyGrad; CHAR.uSideTint.value.set(...L.sideTint);
    const su = this.skyMat.uniforms;
    K.sky.c.forEach((h, i) => untone(h, su["c" + i].value));
    const e = K.sky.e.map((deg) => THREE.MathUtils.degToRad(deg));
    su.e.value.set(e[1], e[2], e[3], e[4]);
    this.sky.position.copy(cam.position); this.sky.visible = S.sky !== false;
    untone(S.fog ?? L.fog, this.fog.color); this.fog.near = S.fogNear ?? L.fogNear; this.fog.far = S.fogFar ?? L.fogFar;
    scene.fog = this.fog; scene.background = S.sky === false ? untone(S.bg ?? "#2a2020") : null;
    this.sunDisc.visible = S.light === "golden" && S.sky !== false;
    if (this.sunDisc.visible) { this.sunDisc.position.copy(cam.position).addScaledVector(sunDir, 900); this.sunDisc.scale.setScalar(2 * 900 * Math.tan(THREE.MathUtils.degToRad(1.7))); }
    for (let i = 0; i < this.clouds.length; i++) {
      const m = this.clouds[i];
      m.visible = S.sky !== false && !this.probe;
      // clouds drift slowly so something always moves
      const a = (i / 12) * Math.PI * 2 + 0.3 + f * 0.00035, d = 560 + (i % 3) * 70;
      m.position.set(Math.cos(a) * d, m.position.y, Math.sin(a) * d);
      m.lookAt(cam.position.x, m.position.y, cam.position.z);
      m.material.map = this.cloudMaps[S.light][i % 4];
    }
    // ---- cast ----
    const right = V(0, 0, 0).setFromMatrixColumn(cam.matrixWorld, 0);
    const places = [], fxs = [...(S.fx || [])];
    for (const P0 of S.people || []) {
      const P = alive(P0, f);
      const sc2 = P.scale ?? 1;
      const d = cam.position.distanceTo(this.v.set(P.x, P.y + 1.2 * sc2, P.z)) / sc2;
      const [w, h, k] = tier(d);
      // light angle on the card from the sun (45 degree steps keep the canvas cache small)
      const mirror = !!P.mirror;
      const sx = sunDir.dot(right) * (mirror ? -1 : 1), sy = -sunDir.y;
      const light = Math.round(Math.atan2(sy, sx) / (Math.PI / 4)) * (Math.PI / 4);
      const opts = { ...P.opts, light, seed: P.seed ?? 1 };
      const key = `${P.side ? "S" : "F"}|${P.okey}|${fkey(opts)}`;
      places.push({ key, x: P.x, y: P.y, z: P.z, scale: sc2, mirror, yaw: P.yaw, roll: P.roll, size: [w, h, k],
        draw: (p) => (P.side ? bodySide(p, P.o, opts) : bodyFront(p, P.o, opts)) });
      if (!P.noBlob) {
        const hl = Math.hypot(sunDir.x, sunDir.z) || 1, ox = -sunDir.x / hl, oz = -sunDir.z / hl, rot = Math.atan2(-ox, -oz);
        const el = Math.asin(Math.min(0.99, Math.max(0.1, sunDir.y)));
        const len = Math.min(2.4, Math.max(0.5, 1.6 / Math.tan(el))) * sc2, hh = len + 0.55 * sc2, cc = 0.3 * hh;
        if (S.sky !== false) fxs.push({ key: "blob|shadow|#8b8fb0", cw: 128, ch: 256, draw: (p) => fxShadow(p, "#8b8fb0"), x: P.x + ox * cc, y: P.y + 0.018, z: P.z + oz * cc, w: 0.72 * sc2, h: hh, flat: true, rot });
        fxs.push({ key: "blob|contact|#5a5c78", cw: 128, ch: 128, draw: (p) => fxContact(p, "#5a5c78"), x: P.x, y: P.y + 0.022, z: P.z, w: 0.6 * sc2, h: 0.45 * sc2, flat: true, rot });
      }
    }
    this.frustum.setFromProjectionMatrix(this.m4.multiplyMatrices(cam.projectionMatrix, cam.matrixWorldInverse));
    let ai = 0; const used = [];
    for (const p of places) {
      const sc2 = p.scale ?? 1;
      if (!this.frustum.intersectsSphere(this.sph.set(this.v.set(p.x, p.y + 1.1 * sc2, p.z), 3.5 * sc2))) continue;
      const a = this.actor(ai++);
      const [w, h, k] = p.size;
      a.r = this.pool.req(p.key, w, h, k, p.draw);
      a.mesh.visible = true; a.mesh.position.set(p.x, p.y, p.z);
      a.mesh.rotation.set(0, p.yaw ?? Math.atan2(cam.position.x - p.x, cam.position.z - p.z), p.roll ?? 0);
      a.mesh.scale.set(p.mirror ? -sc2 : sc2, sc2, sc2);
      a.mesh.castShadow = !!L.actorShadow;
      used.push(a);
    }
    for (let i = ai; i < this.actors.length; i++) this.actors[i].mesh.visible = false;
    let fi = 0; const fused = [];
    for (const p of fxs) {
      if (!this.frustum.intersectsSphere(this.sph.set(this.v.set(p.x, p.y, p.z), Math.max(p.w, p.h)))) continue;
      const e = this.fx(fi++);
      e.r = this.pool.req(p.key, p.cw, p.ch, 1, p.draw);
      e.use(!!p.soft); e.mesh.visible = true; e.mesh.position.set(p.x, p.y, p.z);
      if (p.flat) e.mesh.rotation.set(-Math.PI / 2, 0, p.rot ?? 0);
      else if (p.yaw !== undefined) e.mesh.rotation.set(0, p.yaw, p.rot ?? 0);
      else { e.mesh.quaternion.copy(cam.quaternion); e.mesh.rotateZ(p.rot ?? 0); }
      e.mesh.scale.set(p.w, p.h, 1);
      fused.push(e);
    }
    for (let i = fi; i < this.fxs.length; i++) this.fxs[i].mesh.visible = false;
    this.pool.flush();
    for (const a of used) a.bind();
    for (const e of fused) e.bind();
    return { S, focus };
  }
}
