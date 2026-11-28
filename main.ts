import { copyFile, mkdir } from 'node:fs/promises';
import { resolve } from 'node:path';

const BOT = process.env.MAKEFUN_BOT_DIR || '/bot';
const OUT = process.env.MAKEFUN_OUTPUT_DIR || '/output';

async function execute() {
  try {
    await mkdir(OUT, { recursive: true });
    const src = resolve(BOT, 'POST.json');
    const dest = resolve(OUT, 'POST.json');
    await copyFile(src, dest);
    process.exit(0);
  } catch (err) {
    console.error('Failed to copy POST.json:', (err as Error).message);
    process.exit(1);
  }
}

execute();
