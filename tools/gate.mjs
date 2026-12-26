// Delivery Gate click-through: keyboard focus order, share button, link targets, console errors, overflow
import { pathToFileURL } from 'node:url';
const pw = await import(pathToFileURL(process.env.APPDATA + '/npm/node_modules/playwright/index.mjs').href);
const root = new URL('../', import.meta.url);
const b = await pw.chromium.launch();
const ctx = await b.newContext({ viewport: { width: 390, height: 844 }, deviceScaleFactor: 2, permissions: ['clipboard-read', 'clipboard-write'] });
const p = await ctx.newPage(); const errs = [];
p.on('pageerror', (e) => errs.push(e.message)); p.on('console', (m) => m.type() === 'error' && errs.push(m.text()));
await p.goto(new URL('index.html', root).href); await p.waitForTimeout(1500);
const order = [];
for (let i = 0; i < 12; i++) { await p.keyboard.press('Tab'); order.push(await p.evaluate(() => { const a = document.activeElement; return (a.innerText || a.getAttribute('aria-label') || a.tagName).split('\n')[0].trim() + ' -> ' + (a.href || a.type); })); }
console.log('TAB ORDER\n ' + order.join('\n '));
await p.keyboard.press('Shift+Tab'); await p.keyboard.press('Tab');
const outline = await p.evaluate(() => getComputedStyle(document.activeElement).outlineStyle + ' ' + getComputedStyle(document.activeElement).outlineColor);
console.log('focus outline on last item:', outline);
await p.evaluate(() => { delete navigator.share; });
await p.click('#share'); await p.waitForTimeout(300);
console.log('share label after click:', await p.textContent('#share'), '| clipboard:', await p.evaluate(() => navigator.clipboard.readText()));
console.log('scrollWidth', await p.evaluate(() => document.documentElement.scrollWidth), 'errors', JSON.stringify(errs));
await p.keyboard.press('Shift+Tab'); await p.screenshot({ path: new URL('tools/shot-focus.png', root).pathname.slice(1) });
await b.close();
