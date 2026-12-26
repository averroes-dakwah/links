import { pathToFileURL } from 'node:url';
const pw = await import(pathToFileURL(process.env.APPDATA + '/npm/node_modules/playwright/index.mjs').href);
const root = new URL('../', import.meta.url);
const b = await pw.chromium.launch(); const p = await b.newPage({ viewport: { width: 1200, height: 630 } });
await p.goto(new URL('tools/og.html', root).href); await p.waitForTimeout(1500);
await p.screenshot({ path: new URL('og.jpg', root).pathname.slice(1), type: 'jpeg', quality: 84 }); await b.close(); console.log('og ok');
