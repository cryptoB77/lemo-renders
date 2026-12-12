// Shared by the render pre-pass (Node) and the composition (browser): ease so the camera starts at full speed
// and lands softly (sine ease-out). Keeps ground sampling and camera in step.
export const progress = (u) => Math.sin(u * Math.PI / 2);
