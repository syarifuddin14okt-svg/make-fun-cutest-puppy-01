// Entry for u-aff-the-assassin-draw-the-cutest-puppy-7b1e50d8: copies the
// committed puppy image (drawn by draw.py with PIL) to the output directory.
// No network, deterministic.
import { copyFileSync, existsSync, mkdirSync, statSync } from "node:fs";
import { dirname, join } from "node:path";
import { fileURLToPath } from "node:url";

const here = dirname(fileURLToPath(import.meta.url));
const outDir = process.env.MAKEFUN_OUTPUT_DIR ?? "/output";
const src = join(here, "entry.png");
// Fail loudly rather than emitting a missing/empty image if the committed
// render is absent (e.g. a partial checkout).
if (!existsSync(src) || statSync(src).size === 0) {
  throw new Error(`entry.png missing or empty at ${src}; run: python3 draw.py`);
}
mkdirSync(outDir, { recursive: true });
copyFileSync(src, join(outDir, "entry.png"));
console.log("wrote entry.png");
