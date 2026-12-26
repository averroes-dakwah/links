// node tools/shots.mjs -> tools/shot-*.png (phone top, phone bottom, desktop)
import { pathToFileURL } from 'node:url';
const pw = await import(pathToFileURL(process.env.APPDATA + '/npm/node_modules/playwright/index.mjs').href);
const root = new URL('../', import.meta.url), out = (n) => new URL(`tools/${n}`, root).pathname.slice(1);
const b = await pw.chromium.launch();
const ph = await b.newPage({ viewport: { width: 390, height: 844 }, deviceScaleFactor: 2 });
ph.on('pageerror', (e) => console.log('ERR', e.message));
await ph.goto(new URL('index.html', root).href); await ph.waitForTimeout(1500);
await ph.screenshot({ path: out('shot-phone-top.png') });
await ph.evaluate(() => scrollTo(0, document.body.scrollHeight)); await ph.waitForTimeout(800);
await ph.screenshot({ path: out('shot-phone-bottom.png') });
console.log('phone width', await ph.evaluate(() => document.documentElement.scrollWidth));
const dk = await b.newPage({ viewport: { width: 1440, height: 900 } });
await dk.goto(new URL('index.html', root).href); await dk.waitForTimeout(1500);
await dk.mouse.move(720, 560); await dk.waitForTimeout(400);
await dk.screenshot({ path: out('shot-desktop.png') });
await b.close();
