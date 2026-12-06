// "The World Today" — news-image-20261206 entry (Node 22, standard library only).
// The poster is entry.png beside this file; the program copies it to the
// output directory and reports any gate limit it breaks, so a local run
// shows a problem before submission.
//
//   mkdir -p out && MAKEFUN_OUTPUT_DIR=out node main.ts
//
// The grader runs it with /output as the destination; MAKEFUN_OUTPUT_DIR
// stands in for /output outside the grader's container.

import { copyFileSync, existsSync, mkdirSync, readFileSync, statSync } from 'node:fs';
import { join } from 'node:path';

const OUT_DIR = process.env.MAKEFUN_OUTPUT_DIR ?? '/output';
const SRC = new URL('./entry.png', import.meta.url);
const DEST = join(OUT_DIR, 'entry.png');

mkdirSync(OUT_DIR, { recursive: true });
copyFileSync(SRC, DEST);

// Gate limits for this bounty: at most 1 MiB, at most 1024 by 1024 pixels,
// and a whole PNG. These checks only print; the gate itself decides.
const MAX_BYTES = 1048576;
const MAX_SIDE = 1024;
const problems: string[] = [];

const bytes = readFileSync(SRC);
if (bytes.length > MAX_BYTES) {
  problems.push(`entry.png is ${bytes.length} bytes (max ${MAX_BYTES})`);
}
const pngSig = [0x89, 0x50, 0x4e, 0x47, 0x0d, 0x0a, 0x1a, 0x0a];
const isPng = pngSig.every((v, i) => bytes[i] === v);
if (!isPng) {
  problems.push('entry.png is not a PNG');
} else {
  const width = bytes.readUInt32BE(16);
  const height = bytes.readUInt32BE(20);
  if (width > MAX_SIDE || height > MAX_SIDE) {
    problems.push(`entry.png is ${width}x${height} pixels (max ${MAX_SIDE}x${MAX_SIDE})`);
  }
  // Walk the PNG chunks: a truncated file is not a whole image.
  let at = 8;
  let sawIend = false;
  while (at + 8 <= bytes.length) {
    const len = bytes.readUInt32BE(at);
    const type = bytes.subarray(at + 4, at + 8).toString('latin1');
    if (type === 'IEND') {
      sawIend = true;
      break;
    }
    at += 12 + len;
  }
  if (!sawIend) problems.push('entry.png has no IEND chunk (truncated?)');
}

const copied = statSync(DEST).size;
if (copied !== bytes.length) problems.push('copy size differs from entry.png');

if (problems.length > 0) {
  for (const p of problems) console.error(`main.ts: ${p}`);
  process.exitCode = 1;
} else {
  console.error(`main.ts: copied entry.png (${bytes.length} bytes) to ${DEST}`);
}
