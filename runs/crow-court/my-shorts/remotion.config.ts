// RENDER LOCK (2026-12-27): a video render only runs through ricks-tools/render.py, which checks the shots first.
import { Config } from "@remotion/cli/config";
if (process.argv.includes("render") && process.env.RICKS_GATE !== "passed") {
  console.error("REFUSED: render through  python3 -I ricks-tools/render.py  (it runs the shot checks and the half-size lock).");
  process.exit(2);
}
Config.setOverwriteOutput(true);
