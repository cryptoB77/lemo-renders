// silly-science-1 · THE WORLD: dune ground + haul road + the statue on its sledge + dressing + one light preset + living elements.
//   const W = mountWorld(scene, gl);  await W.load();   (inside delayRender: the sky HDRI)
//   every frame:  place the camera;  const e = W.update(F, cam);  W.siteLight(W.chars, e);
// W.chars is a group on the road, scaled to D_SCALE: the characters (in D) go there at C6.
import * as THREE from "three";
import { staticFile } from "remotion";
import { inkOutline, INK } from "../../kit/ink";
import { texBase, texturesReady } from "../../kit/materials";
import { Ropes, ropeMat, ropeTime } from "../../kit/rope";
import { applySiteLight } from "../../kit/character/paint";
import { flatPaint } from "../../kit/painted_wood";
import * as S7 from "./story";
import { mountLights, skyUrl, type Lights, type CharacterLight } from "./lights";
import { buildGround, buildRoad, buildStatue, buildSledge, buildBoard, buildPalm, buildTufts, buildBaskets, buildJug, buildBowl, groundHeight, sandMaterial, buildLeeks, buildPapyrus, buildCloth, buildWater, buildSledgeLoad } from "./set";
import { D_SCALE, ROAD, STATUE, SLEDGE, BOARD, PALMS, ROPE_THICK, ROPE_THIN, MOUND, WET, moundAt, ropePoints, CORNER_BASKETS, JUG_AT, BOWL_AT, TAMU_AT, BEK_AT, SEED, BASKET, COILS, CLOTH_BASKET } from "./layout";

export type World = ReturnType<typeof mountWorld>;

/** dressing = the C6 additive set dressing (false reproduces the approved C5 still byte for byte) */
export const mountWorld = (scene: THREE.Scene, gl: THREE.WebGLRenderer, dressing = false) => {
  texBase(staticFile("tex/"));
  gl.toneMapping = THREE.NeutralToneMapping;      // painted colours come out painted (ACES greys them)
  gl.toneMappingExposure = 1.0; gl.localClippingEnabled = true;

  const root = new THREE.Group();
  const L: Lights = mountLights(scene, gl);

  // ---- L1/L2 ground and road ----
  root.add(buildGround());
  root.add(buildRoad());

  // ---- P3/P4 hero: the statue on its sledge, standing on the road ----
  const haul = new THREE.Group();                       // the sledge + statue move together later (C7)
  const sledge = buildSledge(); haul.add(sledge);
  const statue = buildStatue();
  statue.position.set(0.1, SLEDGE.runner + SLEDGE.deck + 0.05, 0);   // plinth ON the pad top (it floated 5 cm: reviewer S3)
  haul.add(statue);
  haul.position.set(STATUE.at[0], ROAD.rise, STATUE.at[1]);
  root.add(haul);

  // ---- P5/P6 the two haul ropes, from the runner noses forward (-x) down the road ----
  const R = new Ropes();
  R.coil([COILS[0][0], ROAD.rise + 0.02, COILS[0][1]], COILS[0][2], 7, 0.022);                 // L0 foreground coil, cut by the frame edge
  const ropes = R.mesh(ropeMat("#c9a46a", { pitch: 0.9 }));
  root.add(ropes);
  const ropeGeo = new THREE.Group(); ropeGeo.name = "haul-ropes";
  for (const side of [-1, 1]) {                     // CB2: the V comes from layout.ropePoints (towards -x, the temple)
    const curve = new THREE.CatmullRomCurve3(ropePoints(side).map((p) => new THREE.Vector3(...p)));
    const m = new THREE.Mesh(new THREE.TubeGeometry(curve, 40, ROPE_THICK.radius, 7, false), ropeMat("#c9a46a", { pitch: 0.9 }));
    m.castShadow = true; ropeGeo.add(m);
  }
  { // P6 the thin rope, lying slack beside the road ready for the second haul
    const a = new THREE.Vector3(-6.6, ROAD.rise + 0.03, -1.9), b = new THREE.Vector3(-13.2, ROAD.rise + 0.03, -2.6);
    const curve = new THREE.CatmullRomCurve3([a, a.clone().lerp(b, 0.5).setZ(-2.0), b]);
    const m = new THREE.Mesh(new THREE.TubeGeometry(curve, 30, ROPE_THIN.radius, 6, false), ropeMat("#d8b878", { pitch: 0.9 }));
    m.castShadow = true; ropeGeo.add(m);
  }
  root.add(ropeGeo);

  // ---- L0/L2 dressing ----
  const board = buildBoard(); board.position.set(BOARD.at[0], groundHeight(BOARD.at[0], BOARD.at[1]), BOARD.at[1]); root.add(board);
  PALMS.forEach((p, i) => { const g = buildPalm(p.height, p.fronds, SEED + 20 + i); g.position.set(p.at[0], groundHeight(p.at[0], p.at[1]), p.at[1]); root.add(g); });
  const tufts = buildTufts(); root.add(tufts);
  const baskets = buildBaskets();
  // three of the five baskets belong in the foreground dense corner, not scattered down the road
  CORNER_BASKETS
    .forEach(([bx, bz], i) => { const b = baskets.children[i]; if (b) { b.position.set(bx, groundHeight(bx, bz), bz); } });
  root.add(baskets);
  // C6 set dressing (anti-sepia, additive; the C5 set itself does not move): leeks in every basket, papyrus bundles on the sand
  // basket 2 (the corner basket between the loop camera and the jug) gets a blue cloth, not leeks: its leeks hid the jug (round 1)
  if (dressing) { baskets.children.forEach((b, i) => b.add(i === CLOTH_BASKET ? buildCloth() : buildLeeks(SEED + 40 + i))); root.add(buildPapyrus()); root.add(buildWater()); sledge.add(buildSledgeLoad()); }
  // C6 CS2 (C4 reviewer, carried): seeded reed tufts grew through the corner baskets. In the film world each tuft is pushed
  // straight away from its nearest basket OR rope coil until its blades' bounding box clears it by 4 cm (K8). Four tufts move. The set-only
  // composition (the approved C5 still) is left exactly as approved.
  if (dressing) { root.updateMatrixWorld(true);
    tufts.children.forEach((t) => { for (let it = 0; it < 40; it++) {
      const bb = new THREE.Box3().setFromObject(t); let worst = 9, dir = new THREE.Vector2();
      const obst = [...baskets.children.map((b) => [b.position.x, b.position.z, BASKET.radius]), ...COILS];   // round 1: coils too
      obst.forEach(([ox, oz, orad]) => { const c = new THREE.Vector2(ox, oz);
        const q = new THREE.Vector2(THREE.MathUtils.clamp(c.x, bb.min.x, bb.max.x), THREE.MathUtils.clamp(c.y, bb.min.z, bb.max.z));
        const gap = q.distanceTo(c) - orad;
        if (gap < worst) { worst = gap; dir = new THREE.Vector2(t.position.x - c.x, t.position.z - c.y).normalize(); } });
      if (worst >= 0.04) break;
      t.position.x += dir.x * 0.03; t.position.z += dir.y * 0.03; t.position.y = groundHeight(t.position.x, t.position.z); t.updateMatrixWorld(true); } });
  }

  // the two cool props sit in the set until the cast picks them up at C6
  const jug = buildJug(); jug.position.set(JUG_AT[0], ROAD.rise, JUG_AT[1]); root.add(jug);
  const bowl = buildBowl(); bowl.position.set(BOWL_AT[0], ROAD.rise, BOWL_AT[1]); root.add(bowl);

  // ---- P18 the wet patch Tamu pours (darker, slight sheen) ----
  const wet = new THREE.Mesh(new THREE.PlaneGeometry(WET.size[0], WET.size[1]),
    new THREE.MeshStandardMaterial({ color: "#8a6a3e", roughness: 0.42, metalness: 0, transparent: true, opacity: 0.0 }));
  wet.rotation.x = -Math.PI / 2; wet.position.set(WET.at[0], ROAD.rise + 0.012, WET.at[1]); wet.name = "wet"; root.add(wet);

  // ---- P17 the sand mountain in front of the sledge (grows f780-1140) ----
  // a UNIT hemisphere scaled to (rx, ry, rz) from layout.moundAt: the old radius-1.5 sphere grew to 2.0 m, not 1.35 m
  // C8 owner O61 "a lighter, grainy sand surface with a rougher top so it reads as piled sand, not a boulder" (set-art change approved for the mound only)
  const moundGeo = new THREE.SphereGeometry(1, 56, 22, 0, Math.PI * 2, 0, Math.PI / 2);
  { const p = moundGeo.attributes.position as THREE.BufferAttribute, h = (a: number, b: number) => { const v = Math.sin(a * 127.1 + b * 311.7) * 43758.5453; return v - Math.floor(v); };
    for (let i = 0; i < p.count; i++) { const x = p.getX(i), y = p.getY(i), z = p.getZ(i), top = Math.max(0, y - 0.35) / 0.65;
      const n = (h(Math.round(x * 9), Math.round(z * 9)) - 0.5) * 0.05 + (h(Math.round(x * 23), Math.round(z * 23)) - 0.5) * 0.03, k = 1 + n * (0.35 + 1.0 * top);
      p.setXYZ(i, x * k, y * k, z * k); }
    p.needsUpdate = true; moundGeo.computeVertexNormals(); }
  const moundTex = (() => { const c = document.createElement("canvas"); c.width = c.height = 256; const x = c.getContext("2d")!;
    x.fillStyle = "#fbf2dc"; x.fillRect(0, 0, 256, 256); let sd = 7; const r = () => { sd = (sd * 16807) % 2147483647; return sd / 2147483647; };
    for (let i = 0; i < 9000; i++) { const g = r(); x.fillStyle = g < 0.5 ? "rgba(206,182,136,0.5)" : g < 0.8 ? "rgba(255,248,226,0.7)" : "rgba(176,150,108,0.4)"; x.fillRect(r() * 256, r() * 256, 1 + r() * 1.6, 1 + r() * 1.6); }
    const t = new THREE.CanvasTexture(c); t.colorSpace = THREE.SRGBColorSpace; t.wrapS = t.wrapT = THREE.RepeatWrapping; t.repeat.set(7, 3); return t; })();
  const mound = new THREE.Mesh(moundGeo, new THREE.MeshStandardMaterial({ map: moundTex, roughness: 1, metalness: 0, emissive: "#6b5532", emissiveIntensity: 0.28 })   /* O61 lighter: lifts the backlit shade side */);
  mound.scale.set(MOUND.rx[0], 0.001, MOUND.rz[0]); mound.position.set(moundAt(0).x, ROAD.rise, 0); mound.castShadow = true; mound.receiveShadow = true; mound.name = "mound"; root.add(mound);

  let berm2Ref: THREE.Object3D | null = null;
  // ---- L0 FOREGROUND (set_spec depth layer L0, 0.6-2.5 m): a dune shoulder and a dense corner,
  //      placed on the sight line of the loop-mark camera so they are CUT BY THE FRAME EDGE. ----
  {
    const berm = new THREE.Mesh(new THREE.SphereGeometry(1.15, 22, 12, 0, Math.PI * 2, 0, Math.PI / 2), sandMaterial());
    berm.scale.set(1.7, 0.55, 1.05); berm.position.set(-2.56, ROAD.rise - 0.42, -5.60);
    berm.rotation.y = 0.5; berm.receiveShadow = true; berm.castShadow = true; berm.name = "berm";
    root.add(berm);
    const berm2 = new THREE.Mesh(new THREE.SphereGeometry(1.0, 20, 10, 0, Math.PI * 2, 0, Math.PI / 2), sandMaterial());
    berm2.scale.set(1.5, 0.48, 1.0); berm2.position.set(-6.07, ROAD.rise - 0.38, -0.60);
    berm2.rotation.y = -0.7; berm2.receiveShadow = true; berm2.castShadow = true; berm2.name = "berm2";
    root.add(berm2); berm2Ref = berm2;
    // a dense corner: coiled rope + baskets + reeds, all within 2-3 m of the lens
    const C = new Ropes();
    C.coil([COILS[1][0], ROAD.rise + 0.02, COILS[1][1]], COILS[1][2], 8, 0.024);
    C.coil([COILS[2][0], ROAD.rise + 0.02, COILS[2][1]], COILS[2][2], 6, 0.020);
    root.add(C.mesh(ropeMat("#c9a46a", { pitch: 0.9 })));
  }

  // ---- living world: blown sand streamers off the crests + a far caravan (set_spec 5) ----
  const streamers: THREE.Mesh[] = [];
  for (let i = 0; i < 2; i++) {
    const m = new THREE.Mesh(new THREE.PlaneGeometry(90, 2.6, 24, 1), new THREE.MeshBasicMaterial({ color: "#f0d9ab", transparent: true, opacity: 0.16 - i * 0.05, depthWrite: false, fog: true }));
    m.position.set(10, 3.4 + i * 1.6, -46 - i * 22); m.name = "streamer"; streamers.push(m); root.add(m);
  }
  const caravan = new THREE.Group(); caravan.name = "caravan";
  { const dark = flatPaint("#9a7b55", 0.9);
    for (let i = 0; i < 5; i++) { const b = new THREE.Mesh(new THREE.BoxGeometry(0.9, 1.5, 0.5), dark); b.position.set(i * 2.1, 0.75, 0); caravan.add(b); } }
  caravan.position.set(-40, groundHeight(-40, -120) + 0.4, -120); caravan.scale.setScalar(1.6); root.add(caravan);

  // the world has almost no ink lines (look_and_light 5); only the statue silhouette gets a thin far line
  // NO ink outline on the statue: it drew every internal box edge and made the carving read as stacked crates.

  root.traverse((o) => { const m = o as THREE.Mesh; if (m.isMesh && m.name !== "streamer") m.receiveShadow = true; });
  scene.add(root);

  // the characters' group: on the road, 1 unit = 1 D
  const chars = new THREE.Group(); chars.scale.setScalar(D_SCALE); chars.position.y = ROAD.rise; root.add(chars);

  return {
    root, L, chars, haul, statue, sledge, mound, wet, caravan, ropeGeo, ropes, jug, bowl,
    load: async () => { await L.load(skyUrl(staticFile)); await texturesReady(); },
    /** everything that depends on the camera or the frame. Returns what the characters read. */
    update: (F: number, cam: THREE.PerspectiveCamera) => {
      const t = F / 30;
      const e = L.frame();
      L.light.fit(cam, 30, 16); scene.userData.camera = cam;
      ropeTime.value = t;
      // living elements
      streamers.forEach((m, i) => { m.position.x = 10 + ((t * (5.5 + i * 2.5)) % 120) - 60; (m.material as THREE.MeshBasicMaterial).opacity = (0.16 - i * 0.05) * (0.75 + 0.25 * Math.sin(t * 0.7 + i)); });
      caravan.position.x = -40 + ((t * 1.25) % 150);
      // the sand mountain grows across its frame window
      const md = moundAt(F);
      mound.visible = md.k > 0.01;                   // a zero-height sphere drew a hard crescent on the sand at f0
      mound.scale.set(md.rx, Math.max(0.02, md.ry), md.rz); mound.position.set(md.x, ROAD.rise, md.z);
      // the wet patch appears when Tamu pours (the first beat)
      (wet.material as THREE.MeshStandardMaterial).opacity = THREE.MathUtils.clamp((F - 8) / 36, 0, 1) * 0.72;
      INK.color.set("#4a293b");
      return { ...e, night: 0 };
    },
    /** CB1 measurement aid, never used in the film: "keyoff" turns the sun off (the true shadow colour of every surface);
     *  "mask" paints flat ids with no light or fog (sand/road/berms/mound red, statue green, all else black). */
    debugMode: (mode: "keyoff" | "mask") => {
      if (mode === "keyoff") { L.light.sun.intensity = 0; return; }
      if (scene.userData.masked) return; scene.userData.masked = true;
      const red = new THREE.MeshBasicMaterial({ color: "#ff0000", fog: false }), green = new THREE.MeshBasicMaterial({ color: "#00ff00", fog: false }), black = new THREE.MeshBasicMaterial({ color: "#000000", fog: false });
      const inStatue = (o: THREE.Object3D) => { for (let p: THREE.Object3D | null = o; p; p = p.parent) if (p.name === "statue") return true; return false; };
      scene.traverse((o) => { const m = o as THREE.Mesh; if (!m.isMesh) return;
        m.material = inStatue(m) ? green : ["dunes", "road", "berm", "berm2", "mound"].includes(m.name) ? red : black; });
      scene.background = new THREE.Color("#000000"); scene.environment = null; scene.fog = null;
    },
    /** C7 (cast on, film world only): the story's world motion at STORY frame Fs (story.ts). Never called for the set-only still. */
    story7: (Fs: number) => {
      haul.position.x = STATUE.at[0] + S7.haulX(Fs);
      const md = S7.mound(Fs); mound.visible = md.visible; mound.scale.set(md.rx, Math.max(0.02, md.ry), md.rz); mound.position.set(md.x, ROAD.rise, md.z);
      if (!(wet.userData as any).soft) {   // C8 owner O55 "dark, soft-edged wet patch present from f0": film only (the set and C6 stills keep theirs)
        const cv = document.createElement("canvas"); cv.width = cv.height = 128; const cx = cv.getContext("2d")!;
        const g = cx.createRadialGradient(64, 64, 8, 64, 64, 63); g.addColorStop(0, "rgba(255,255,255,1)"); g.addColorStop(0.55, "rgba(255,255,255,0.92)"); g.addColorStop(1, "rgba(255,255,255,0)");
        cx.fillStyle = g; cx.fillRect(0, 0, 128, 128); const am = new THREE.CanvasTexture(cv);
        wet.material = new THREE.MeshStandardMaterial({ color: "#7a5a36", roughness: 1, metalness: 0, transparent: true, opacity: 0, alphaMap: am, depthWrite: false });
        (wet.userData as any).soft = true;
      }
      const wp = S7.wetPatch(Fs); (wet.material as THREE.MeshStandardMaterial).opacity = wp.opacity; wet.scale.set(wp.scale, wp.scale, 1); wet.visible = wp.opacity > 0.005;
      ropeGeo.children.forEach((c, i) => { c.visible = i === 2 && !S7.inW1(Fs); });   // the C6 thick ropes: drawn per frame by props7; the thin one lies in the set until W1
      ropes.visible = !S7.roadCleared(Fs); if (berm2Ref) berm2Ref.visible = !S7.roadCleared(Fs);
      jug.visible = false; bowl.visible = false;                             // carried: props7 draws them where the hands are
    },
    siteLight: (group: THREE.Object3D, e: { character: CharacterLight }) => {
      applySiteLight(group, { color: e.character.color, ambient: e.character.ambient, lamps: [] });
    },
  };
};
