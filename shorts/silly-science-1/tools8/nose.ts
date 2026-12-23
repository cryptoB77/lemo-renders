import { nose } from "../story";
console.log([1313, 1350, 1384, 1405, 1424, 1457].map((F) => `${F}:${(nose(F) / 1).toFixed(2)}`).join(" "));
