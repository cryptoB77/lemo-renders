import { defs } from "./kit.mjs"; import * as C from "./cast.mjs"; import { POSES } from "./poses.mjs"; import { shot } from "./render.mjs";
const K = { tamu: 1, haru: 1, bek: .95 }; let s = "";
["hero", "shock"].forEach((p, j) => ["tamu", "haru", "bek"].forEach((c, i) => s += `<g filter="url(#k)" transform="translate(${450 + i * 850} ${1300 + j * 1450}) scale(${K[c]})">${C[c](POSES[c][p])}</g>`));
await shot(`<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 2600 2850" width="1300" height="1425"><defs>${defs}<filter id="k" x="-50%" y="-50%" width="200%" height="200%"><feColorMatrix values="0 0 0 0 0.1  0 0 0 0 0.06  0 0 0 0 0.1  0 0 0 1 0"/></filter></defs><rect width="2600" height="2850" fill="#fff"/>${s}</svg>`, 1300, 1425, process.argv[2]);
