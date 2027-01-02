// Produce the same runtime entry point as tsc for the JavaScript examples.
import { mkdirSync, readFileSync, writeFileSync } from "node:fs";
import * as nodeModule from "node:module";

if (typeof nodeModule.stripTypeScriptTypes !== "function") {
  console.error(`Node.js ${process.version} lacks stripTypeScriptTypes. For offline builds, use Node.js 22.x (22.13 or later) or Node.js 23.2+.`);
  console.error("With registry access, run npm ci and npm run build in sdk/typescript (Node.js 18+).");
  process.exit(1);
}
const source = readFileSync(new URL("./src/index.ts", import.meta.url), "utf8");
const js = nodeModule.stripTypeScriptTypes(source);
mkdirSync(new URL("./dist/", import.meta.url), { recursive: true });
writeFileSync(new URL("./dist/index.js", import.meta.url), js);
console.log("Built dist/index.js");
