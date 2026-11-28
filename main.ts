// main.ts — news-image-20261128 r1 entry point.
// Copies the pre-rendered entry.png beside this file to the output
// directory and verifies it is a whole PNG inside the gate limits.
// The image is rendered at build time (python3 render.py) and committed;
// this program only copies bytes, so both grader runs write the same
// bytes. It never deletes anything and never touches the network.
import { copyFileSync, mkdirSync, readFileSync, statSync } from "node:fs";
import { createHash } from "node:crypto";
import { join } from "node:path";

const outDir = process.env.MAKEFUN_OUTPUT_DIR ?? "/output";
const src = new URL("./entry.png", import.meta.url);
const dst = join(outDir, "entry.png");

mkdirSync(outDir, { recursive: true });
copyFileSync(src, dst);

const buf = readFileSync(dst);
const pngMagic = Buffer.from([0x89, 0x50, 0x4e, 0x47, 0x0d, 0x0a, 0x1a, 0x0a]);
if (!buf.subarray(0, 8).equals(pngMagic)) {
  console.error("entry.png is not a PNG (bad magic bytes)");
  process.exit(1);
}
const width = buf.readUInt32BE(16);
const height = buf.readUInt32BE(20);
const bytes = statSync(dst).size;
if (width !== 1024 || height !== 1024) {
  console.error(`entry.png is ${width}x${height}, expected 1024x1024`);
  process.exit(1);
}
if (bytes > 1048576) {
  console.error(`entry.png is ${bytes} bytes, over the 1 MiB cap`);
  process.exit(1);
}
const sha = createHash("sha256").update(buf).digest("hex");
console.log(`OK entry.png ${bytes} bytes 1024x1024 sha256 ${sha}`);
