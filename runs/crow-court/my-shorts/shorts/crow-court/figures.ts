// Crow court · SIMPLE FIGURES for the camera plan (first pass: plain boxes of the true height)
import * as THREE from "three";
import { people } from "./shots";
export const standIns = (F: number, _cam: THREE.PerspectiveCamera, _light: { dir: [number, number, number] }) => {
  const group = new THREE.Group(), m = new THREE.MeshStandardMaterial({ color: "#1f8c85" });
  for (const p of people(F)) { const b = new THREE.Mesh(new THREE.BoxGeometry(p.h * 0.3, p.h, 0.12), m); b.position.set(p.x, p.y + p.h / 2, p.z); group.add(b); }
  return { group, dispose: () => { group.children.forEach((o) => (o as THREE.Mesh).geometry.dispose()); m.dispose(); } };
};
