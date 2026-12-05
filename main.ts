// "The Saturday Briefing — 5 December 2026": a one-image news broadsheet for
// make.fun news-image-20261205. The image is drawn by draw.py in this repo;
// this program copies it to /output/entry.png (MAKEFUN_OUTPUT_DIR outside
// the grader). Node 22, standard library only; deterministic: same bytes out
// on every run.
import { copyFileSync, existsSync, mkdirSync, statSync } from 'node:fs';
import { join } from 'node:path';

const outDir = process.env.MAKEFUN_OUTPUT_DIR ?? '/output';
const src = new URL('./entry.png', import.meta.url);
if (!existsSync(src)) {
  console.error('main.ts: entry.png is missing from the repository');
  process.exit(1);
}
mkdirSync(outDir, { recursive: true });
copyFileSync(src, join(outDir, 'entry.png'));
const bytes = statSync(join(outDir, 'entry.png')).size;
if (bytes > 1048576) {
  console.error(`main.ts: entry.png is ${bytes} bytes, over the 1 MiB cap`);
  process.exit(1);
}
console.log(`main.ts: copied entry.png (${bytes} bytes) to ${outDir}`);
