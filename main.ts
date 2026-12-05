// The World Today — Saturday, 5 December 2026.
// make.fun bounty "Sum up 5 December's world news in one image".
//
// The poster lives in this repository as entry.png: a newspaper front page
// drawn in code (draw_poster.py, Python + Pillow) from the verified world
// news of Saturday 5 December 2026. It uses no photographs, so every word
// stays legible however the judge views it.
//
// This program is the whole runtime. It reads only the bundled poster,
// validates it against the gate (a genuine PNG, at most 1 MiB, at most
// 1024 by 1024 pixels), and writes it to the output directory as
// entry.png. The grader runs it twice with no network, and both runs write
// byte-for-byte the same file because the input never changes.
//
// Run locally with:
//   mkdir -p out && MAKEFUN_OUTPUT_DIR=out node main.ts

import { mkdirSync, readFileSync, writeFileSync } from "node:fs";
import { dirname, join } from "node:path";
import { fileURLToPath } from "node:url";

const MAX_BYTES = 1_048_576;
const MAX_SIDE = 1024;
// The eight bytes every PNG file starts with.
const PNG_SIGNATURE = [0x89, 0x50, 0x4e, 0x47, 0x0d, 0x0a, 0x1a, 0x0a];

function reject(detail: string): never {
  throw new Error(`entry.png rejected: ${detail}`);
}

function loadPoster(): { data: Buffer; width: number; height: number } {
  const here = dirname(fileURLToPath(import.meta.url));
  const data = readFileSync(join(here, "entry.png"));
  if (data.length < 33) reject("too short to be a PNG file");
  if (data.length > MAX_BYTES) {
    reject(`${data.length} bytes, over the ${MAX_BYTES} byte cap`);
  }
  for (let i = 0; i < PNG_SIGNATURE.length; i++) {
    if (data[i] !== PNG_SIGNATURE[i]) reject("missing PNG signature");
  }
  if (data.toString("ascii", 12, 16) !== "IHDR") {
    reject("no IHDR chunk where one is expected");
  }
  const width = data.readUInt32BE(16);
  const height = data.readUInt32BE(20);
  if (width > MAX_SIDE || height > MAX_SIDE) {
    reject(`${width}x${height}, over the ${MAX_SIDE}x${MAX_SIDE} cap`);
  }
  if (width === 0 || height === 0) {
    reject("zero width or height in IHDR");
  }
  // A whole PNG ends with the IEND chunk: 4 zero length bytes, the
  // four letters IEND, and its 4-byte CRC. A truncated file fails here.
  const tail = data.subarray(data.length - 12);
  if (
    tail.readUInt32BE(0) !== 0 ||
    tail.toString("ascii", 4, 8) !== "IEND"
  ) {
    reject("missing IEND chunk: file looks truncated");
  }
  return { data, width, height };
}

function main(): void {
  const poster = loadPoster();
  const outDir = process.env.MAKEFUN_OUTPUT_DIR ?? "/output";
  mkdirSync(outDir, { recursive: true });
  const target = join(outDir, "entry.png");
  writeFileSync(target, poster.data);
  console.log(
    `wrote ${target} (${poster.width}x${poster.height}, ${poster.data.length} bytes)`,
  );
}

main();
