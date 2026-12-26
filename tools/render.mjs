import { pathToFileURL } from 'node:url';
const pw = await import(pathToFileURL(process.env.APPDATA + '/npm/node_modules/playwright/index.mjs').href);
const root = new URL('../', import.meta.url);
const b = await pw.chromium.launch();
const p = await b.newPage({ viewport: { width: 1200, height: 630 } });
await p.goto(new URL('tools/og.html', root).href); await p.waitForTimeout(1500);
await p.screenshot({ path: new URL('og.png', root).pathname.slice(1) });
for (const [name, scheme] of [['light','light'],['dark','dark']]) {
  const m = await b.newPage({ viewport: { width: 390, height: 844 }, deviceScaleFactor: 2, colorScheme: scheme });
  await m.goto(new URL('index.html', root).href); await m.waitForTimeout(1500);
  await m.screenshot({ path: new URL(`tools/preview-${name}.png`, root).pathname.slice(1), fullPage: true });
}
await b.close(); console.log('ok');
