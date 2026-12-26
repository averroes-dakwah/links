// node tools/bg/render.mjs  -> bg/{p,l}-{paper,back,front,top}.* and tools/bg/flat-*.jpg
import { pathToFileURL } from 'node:url';
import fs from 'node:fs';
const pw = await import(pathToFileURL(process.env.APPDATA + '/npm/node_modules/playwright/index.mjs').href);
const here = new URL('./', import.meta.url), site = new URL('../../', import.meta.url);
fs.mkdirSync(new URL('bg/', site), { recursive: true });
const b = await pw.chromium.launch();
const sizes = (process.argv[2] || 'p,l,og').split(',');
const S = { p: [900, 1950], l: [1920, 1080], og: [1200, 630] };
for (const k of sizes) {
  const [w, h] = S[k];
  const pg = await b.newPage({ viewport: { width: 800, height: 600 } });
  const t0 = Date.now();
  await pg.goto(new URL(`cordoba.html?w=${w}&h=${h}`, here).href);
  await pg.waitForFunction('window.READY', null, { timeout: 120000 });
  const L = await pg.evaluate('window.LAYERS()');
  const save = (url, file) => fs.writeFileSync(file, Buffer.from(url.split(',')[1], 'base64'));
  if (k !== 'og') for (const n of ['base', 'front', 'top']) save(L[n], new URL(`bg/${k}-${n}.${n === 'base' ? 'jpg' : 'webp'}`, site));
  if (k !== 'og') save(L.pt, new URL(`pt-${k}.png`, here));
  save(L.flat, new URL(`flat-${k}.jpg`, here));
  console.log(k, w, h, (Date.now() - t0) + 'ms');
  await pg.close();
}
await b.close();
