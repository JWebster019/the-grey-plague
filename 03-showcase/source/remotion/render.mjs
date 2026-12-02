// Renders out/showcase.mp4. Usage: node render.mjs [stillFrame ...]
// Uses the Chromium that is already installed if REMOTION_BROWSER is set.
import {bundle} from '@remotion/bundler';
import {renderMedia, renderStill, selectComposition} from '@remotion/renderer';
import path from 'node:path';

const browserExecutable = process.env.REMOTION_BROWSER || null;
const serveUrl = await bundle({entryPoint: path.resolve('src/index.ts')});
const composition = await selectComposition({serveUrl, id: 'Trailer', browserExecutable});
const stills = process.argv.slice(2).map(Number);
if (stills.length) {
  for (const frame of stills) {
    await renderStill({serveUrl, composition, frame, output: `out/still-${frame}.png`, browserExecutable});
    console.log('still', frame);
  }
} else {
  let last = -10;
  await renderMedia({
    serveUrl, composition, codec: 'h264', crf: 20, outputLocation: 'out/showcase.mp4', browserExecutable,
    audioBitrate: '192k', concurrency: Number(process.env.CONCURRENCY || 4),
    onProgress: ({progress}) => { const p = Math.floor(progress * 100); if (p >= last + 10) { last = p; console.log(`${p}%`); } },
  });
  console.log('done out/showcase.mp4');
}
