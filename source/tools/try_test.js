// "Things to try" (the owner, December 5, 2026): after a new build, a short list in Settings of what changed and what to tap, each with
// a "Works" / "Does not work" mark that goes into the debug report, so a test on the phone leaves a record the maintainer can read.
// Run it after changing TRY, tryBox() or debugReport():  node tools/try_test.js http://localhost:8766/index.html
const { chromium } = require('playwright');
const url = process.argv[2] || 'http://localhost:8766/index.html';
const fails = []; const ok = (what, cond, got) => { console.log((cond ? 'ok   ' : 'FAIL ') + what + (cond || got === undefined ? '' : '  [' + got + ']')); if (!cond) fails.push(what); };
(async () => {
  const b = await chromium.launch(), c = await b.newContext({ viewport: { width: 390, height: 844 }, hasTouch: true, isMobile: true }), p = await c.newPage();
  const errs = []; p.on('pageerror', e => errs.push(String(e.message)));
  const load = async () => { await p.goto(url); await p.waitForFunction(() => window.__atlasNM && window.__atlasMap && window.__atlasNM.sites().length > 100, null, { timeout: 60000 }); await p.waitForTimeout(700); };
  const settings = async () => { await p.click('#lb-opt'); await p.waitForTimeout(300); await p.click('#sheet-set'); await p.waitForTimeout(400); };
  const see = () => p.evaluate(() => { const d = document.querySelector('#try-sec'); if (!d) return null; const rows = [...d.querySelectorAll('.tryrow')];
    return { open: d.open, title: d.querySelector('summary').textContent.trim(), ids: rows.map(r => r.dataset.id), marks: rows.map(r => r.dataset.mark || ''), how: rows.map(r => (r.querySelector('.tryhow') || {}).textContent || ''), since: rows.map(r => (r.querySelector('.trysince') || {}).textContent || '') }; });
  await load(); await settings();
  let S = await see();
  ok('Settings has "Things to try", with at least three things in it', !!S && S.ids.length >= 3, JSON.stringify(S));
  ok('each says what to tap and which build brought it', !!S && S.how.every(h => h.length > 15) && S.since.every(x => /\d/.test(x)), JSON.stringify(S && [S.how[0], S.since[0]]));
  ok('the title counts the ones not tried yet, and the section is open while there are any', !!S && new RegExp('\\b' + S.ids.length + '\\b').test(S.title) && S.open, S && S.title);
  ok('on the web page, things only the Android app has are left out', !!S && !S.ids.includes('photo-place'), S && S.ids.join(','));
  const first = S.ids[0], second = S.ids[1];
  await p.click('.tryrow[data-id="' + first + '"] .try-ok'); await p.waitForTimeout(300);
  S = await see();
  ok('"Works" marks it, and the count goes down by one', S.marks[S.ids.indexOf(first)] === 'ok' && new RegExp('\\b' + (S.ids.length - 1) + '\\b').test(S.title), JSON.stringify([S.marks, S.title]));
  await p.click('.tryrow[data-id="' + second + '"] .try-bad'); await p.waitForTimeout(300);
  ok('"Does not work" asks what happened', await p.locator('.tryrow[data-id="' + second + '"] .try-note').count() === 1);
  await p.fill('.tryrow[data-id="' + second + '"] .try-note', 'The button did nothing'); await p.locator('.tryrow[data-id="' + second + '"] .try-note').blur(); await p.waitForTimeout(300);
  const kept = await p.evaluate(() => JSON.parse(localStorage.getItem('lost-hidden-atlas-v1') || '{}').tried || {});
  ok('both marks are kept on the device, the words with the second', (kept[first] || {}).r === 'ok' && (kept[second] || {}).r === 'bad' && (kept[second] || {}).x === 'The button did nothing', JSON.stringify(kept));
  const rep = await p.evaluate(async () => JSON.parse(await window.__atlasDbg.report()));
  ok('the debug report carries the marks, and the list of things not tried yet', !!rep.tried && (rep.tried.marks[first] || {}).r === 'ok' && (rep.tried.marks[second] || {}).x === 'The button did nothing' && Array.isArray(rep.tried.left) && !rep.tried.left.includes(first) && rep.tried.left.length === S.ids.length - 2, JSON.stringify(rep.tried));
  ok('the diary has a line for each mark', (await p.evaluate(() => window.__atlasDbg.log().filter(x => x[1] === 'try').length)) >= 2);
  await load(); await settings(); S = await see();
  ok('after the app is opened again the marks are still there', S.marks[S.ids.indexOf(first)] === 'ok' && S.marks[S.ids.indexOf(second)] === 'bad', JSON.stringify(S.marks));
  await p.click('.tryrow[data-id="' + first + '"] .try-undo'); await p.waitForTimeout(300); S = await see();
  ok('a mark can be taken back', S.marks[S.ids.indexOf(first)] === '', JSON.stringify(S.marks));
  ok('no script errors', errs.length === 0, errs.join(' | ').slice(0, 300));
  await b.close(); console.log(fails.length ? fails.length + ' FAILED' : 'try test passed'); process.exit(fails.length ? 1 : 0);
})().catch(e => { console.error(e); process.exit(1); });
