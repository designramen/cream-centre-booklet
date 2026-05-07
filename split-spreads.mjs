#!/usr/bin/env node
/* Split E:/Creamcentre/booklet/final/*.png into 8 page textures.
   Mapping:
     cover.png     → page-01.jpg   (front cover)
     spread-1.png  → page-02.jpg | page-03.jpg   (lab cert | 68 Years + Italy/Mumbai)
     spread-2.png  → page-04.jpg | page-05.jpg   (Pani Puri/Paneer | Nachos)
     spread-3.png  → page-06.jpg | page-07.jpg   (Memory | Celebrities)
     closing.png   → page-08.jpg   (back cover)
*/

import sharp from 'sharp';
import { join, resolve } from 'node:path';
import { mkdir } from 'node:fs/promises';

const FINAL = resolve('E:/Creamcentre/booklet/final');
const OUT   = resolve('E:/Creamcentre/booklet-3d/public/textures');

await mkdir(OUT, { recursive: true });

const JPG = { quality: 92, mozjpeg: true };

async function single(src, outName) {
  const out = join(OUT, outName);
  await sharp(join(FINAL, src)).jpeg(JPG).toFile(out);
  console.log('  ✓', outName);
}

async function splitSpread(src, leftName, rightName) {
  const buf = await sharp(join(FINAL, src)).toBuffer();
  const { width, height } = await sharp(buf).metadata();
  const half = Math.floor(width / 2);

  await sharp(buf)
    .extract({ left: 0, top: 0, width: half, height })
    .jpeg(JPG)
    .toFile(join(OUT, leftName));
  console.log('  ✓', leftName);

  await sharp(buf)
    .extract({ left: half, top: 0, width: width - half, height })
    .jpeg(JPG)
    .toFile(join(OUT, rightName));
  console.log('  ✓', rightName);
}

console.log('Generating 3D booklet textures from', FINAL);

await single('cover.png', 'page-01.jpg');
await splitSpread('spread-1.png', 'page-02.jpg', 'page-03.jpg');
await splitSpread('spread-2.png', 'page-04.jpg', 'page-05.jpg');
await splitSpread('spread-3.png', 'page-06.jpg', 'page-07.jpg');
await single('closing.png', 'page-08.jpg');

console.log('\nDone. Output:', OUT);
