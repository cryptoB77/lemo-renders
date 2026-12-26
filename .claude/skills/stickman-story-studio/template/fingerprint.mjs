// One fingerprint of everything that draws the picture (web/ without the approval and gate records).
import fs from "fs"; import path from "path"; import crypto from "crypto";
export const sha = (b) => crypto.createHash("sha256").update(b).digest("hex");
export const RECORDS = ["half-approval.json", "gate.json"];
export const sources = (s) => { const own = path.resolve("web", "engine", s), list = [];
  const walk = (d) => { for (const n of fs.readdirSync(d).sort()) { const f = path.join(d, n);
    if (fs.statSync(f).isDirectory()) walk(f); else if (!RECORDS.includes(n) && !(path.basename(d) === "chapters" && f !== own)) list.push(f); } };
  walk(path.resolve("web")); return list; };
export const fingerprint = (s) => sha(sources(s).map((f) => path.relative(".", f) + ":" + sha(fs.readFileSync(f))).join("\n"));
