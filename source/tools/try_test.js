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
  const see = () => p.evaluate(() => { const d = document.querySelector('#try-sec'); if (!d) return null; const rows = [...d.querySelectorAll('.tryrow')], f = d.querySelector('#try-done');
    return { fold: f ? { open: f.open, title: f.querySelector('summary').textContent.trim(), ids: [...f.querySelectorAll('.tryrow')].map(r => r.dataset.id), how: f.querySelectorAll('.tryhow').length, last: !f.nextElementSibling || !f.nextElementSibling.classList.contains('tryrow') } : null,
      main: rows.filter(r => !r.closest('#try-done')).map(r => r.dataset.id), dbg: !!d.querySelector('#try-dbg'), text: d.textContent, open: d.open, title: d.querySelector('summary').textContent.trim(), ids: rows.map(r => r.dataset.id), marks: rows.map(r => r.dataset.mark || ''), how: rows.map(r => (r.querySelector('.tryhow') || {}).textContent || ''), since: rows.map(r => (r.querySelector('.trysince') || {}).textContent || '') }; });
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
  /* The owner, December 26, 2026: "once stuff is marked as working, it should archive, because this list is just so long now." A thing
     marked "Works" leaves the list for a fold at its foot, shut, one line each; what is not tried or does not work stays in sight. */
  ok('a thing marked "Works" leaves the list for a fold at the foot of the box, which is shut and says how many', !S.main.includes(first) && !!S.fold && S.fold.ids.join() === first && !S.fold.open && /Worked/.test(S.fold.title) && /\b1\b/.test(S.fold.title) && S.fold.last, JSON.stringify([S.main.slice(0, 2), S.fold]));
  ok('in the fold it is one line: its name, the mark and a way back, with no instructions', !!S.fold && S.fold.how === 0 && await p.evaluate(id => { const r = document.querySelector('#try-done .tryrow[data-id="' + id + '"]'); return !!r && !!r.querySelector('.try-undo') && /Works/.test(r.textContent); }, first), JSON.stringify(S.fold));
  ok('the box has "Save debug report" in it, with the word that the report holds where you walked', S.dbg && /where you walked/.test(S.text), S.text.slice(-260));
  await p.click('.tryrow[data-id="' + second + '"] .try-bad'); await p.waitForTimeout(300);
  ok('"Does not work" asks what happened', await p.locator('.tryrow[data-id="' + second + '"] .try-note').count() === 1);
  S = await see();
  ok('a thing that does not work stays in the list, and the title counts it apart', S.main.includes(second) && !S.fold.ids.includes(second) && /1 not working/.test(S.title), JSON.stringify([S.title, S.fold.ids]));
  await p.fill('.tryrow[data-id="' + second + '"] .try-note', 'The button did nothing'); await p.locator('.tryrow[data-id="' + second + '"] .try-note').blur(); await p.waitForTimeout(300);
  const kept = await p.evaluate(() => JSON.parse(localStorage.getItem('lost-hidden-atlas-v1') || '{}').tried || {});
  ok('both marks are kept on the device, the words with the second', (kept[first] || {}).r === 'ok' && (kept[second] || {}).r === 'bad' && (kept[second] || {}).x === 'The button did nothing', JSON.stringify(kept));
  const rep = await p.evaluate(async () => JSON.parse(await window.__atlasDbg.report()));
  ok('the debug report carries the marks, and the list of things not tried yet', !!rep.tried && (rep.tried.marks[first] || {}).r === 'ok' && (rep.tried.marks[second] || {}).x === 'The button did nothing' && Array.isArray(rep.tried.left) && !rep.tried.left.includes(first) && rep.tried.left.length === S.ids.length - 2, JSON.stringify(rep.tried));
  ok('the diary has a line for each mark', (await p.evaluate(() => window.__atlasDbg.log().filter(x => x[1] === 'try').length)) >= 2);
  await load(); await settings(); S = await see();
  ok('after the app is opened again the marks are still there', S.marks[S.ids.indexOf(first)] === 'ok' && S.marks[S.ids.indexOf(second)] === 'bad', JSON.stringify(S.marks));
  await p.click('#try-done > summary'); await p.waitForTimeout(250);
  await p.click('.tryrow[data-id="' + first + '"] .try-undo'); await p.waitForTimeout(300); S = await see();
  ok('a mark can be taken back', S.marks[S.ids.indexOf(first)] === '', JSON.stringify(S.marks));
  ok('and the thing is back in the list, with the fold gone when it is empty', S.main.includes(first) && !S.fold, JSON.stringify([S.main.slice(0, 2), S.fold]));
  const dl = p.waitForEvent('download', { timeout: 8000 }).catch(() => null);
  await p.click('#try-dbg'); const got = await dl;
  ok('"Save debug report" in the box saves the report', !!got && /^atlas-debug-\d{8}-\d{4}\.json$/.test(got.suggestedFilename()), got ? got.suggestedFilename() : 'no file');
  ok('no script errors', errs.length === 0, errs.join(' | ').slice(0, 300));
  await b.close(); console.log(fails.length ? fails.length + ' FAILED' : 'try test passed'); process.exit(fails.length ? 1 : 0);
})().catch(e => { console.error(e); process.exit(1); });
