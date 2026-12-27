// Crow court · THE WORLD (first pass: plain floor and sky; the full set replaces it at C4)
import * as THREE from "three";
export const mountWorld = (scene: THREE.Scene, _gl: THREE.WebGLRenderer, _url: (p: string) => string) => {
  scene.background = new THREE.Color("#94D5FB"); scene.add(new THREE.HemisphereLight("#fff", "#caa", 2.4));
  const f = new THREE.Mesh(new THREE.PlaneGeometry(300, 80), new THREE.MeshStandardMaterial({ color: "#E5C58A" })); f.rotation.x = -Math.PI / 2; f.position.x = 20; scene.add(f);
  return { load: async () => {}, update: (_F: number, _cam: THREE.PerspectiveCamera) => {}, figureLight: (_F: number) => ({ dir: [0.3, 0.8, 0.5] as [number, number, number] }) };
};
