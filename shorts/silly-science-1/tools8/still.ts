import { screenMotion } from "../../../checkers/camera_check";
import { filmCam, CUTS8 } from "../camera8";
import { FRAMES, HEIGHT } from "../layout";
const runs: string[] = []; let a = -1, tot = 0;
for (let F = 1; F < FRAMES; F++) { const st = !CUTS8.includes(F) && screenMotion(filmCam(F - 1) as any, filmCam(F) as any, HEIGHT) < 0.5;
  if (st) { tot++; if (a < 0) a = F; } else if (a >= 0) { if (F - a >= 4) runs.push(`${a}-${F - 1}`); a = -1; } }
console.log(tot, (100 * tot / FRAMES).toFixed(1) + "%", HEIGHT, runs.join(" "));
