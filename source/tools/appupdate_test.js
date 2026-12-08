/* Checks that the Android app says when a newer app is out (the owner, December 8, 2026: "I open the app and think I'm
   updated, and then I forget and I go out"). Shortly after it starts, and when it is brought back after a while, the app
   asks GitHub for the newest release and compares its number with its own. A newer one puts a box at the top with both
   numbers, an Update link straight to the download, and Later. Nothing shows when the app is the newest, when it is a
   test build that is ahead, when GitHub does not answer, or on the website.
     cd android-app && node scripts/make-www.js && python3 -m http.server -d www 8772 &
     node source/tools/appupdate_test.js http://localhost:8772/ [http://localhost:8766/index.html]
   GitHub is never asked for real: its address is answered here. Exits 1 on any failure. */
const { chromium, devices } = require('playwright');
const APP = process.argv[2] || 'http://localhost:8772/', WEB = process.argv[3] || 'http://localhost:8766/index.html';
const APK = n => 'https://github.com/Mrroot3r/Lost-and-Hidden-Atlas/releases/download/app-' + n + '/lost-hidden-atlas.apk';
const release = n => ({ tag_name: 'app-' + n, name: 'Atlas app 0.1.' + n, prerelease: false, assets: [{ name: 'lost-hidden-atlas.apk', browser_download_url: APK(n) }] });
(async () => {
  const proxy = process.env.HTTPS_PROXY ? { proxy: { server: process.env.HTTPS_PROXY, bypass: 'localhost,127.0.0.1' } } : {};
  const browser = await chromium.launch(proxy); const errs = [], fails = [];
  const ok = (name, cond, detail) => { console.log((cond ? 'ok   ' : 'FAIL ') + name + (detail !== undefined ? '  [' + detail + ']' : '')); if (!cond) fails.push(name); };
  /* a phone that says which app it is; gh.answer is what GitHub says next (a function of the route), gh.hits how often it was asked */
  const phone = async (version, answer) => {
    const ctx = await browser.newContext({ ...devices['Pixel 7'] }), gh = { hits: 0, answer };
    await ctx.addInitScript(([base, v]) => {
      try { localStorage.setItem('atlas-base', base); } catch (e) {}
      window.Capacitor = { isNativePlatform: () => true, nativePromise: (plugin, m) => new Promise((res, rej) => {
        if (plugin !== 'FieldLog') { rej(new Error('no such plugin')); return; }
        if (m === 'status') res({ recording: false, running: false, logId: '', started: 0, count: 0, fine: true, background: false, gps: true, battery: false, version: v, android: 36, phone: 'Stand-in', fixes: 0, kept: 0, error: '' });
        else if (m === 'points') res({ points: [] }); else if (m === 'marks') res({ marks: [] }); else if (m === 'fixes') res({ text: '' });
        else if (m === 'media' || m === 'recent') res({ access: 'all', items: [] }); else res({}); }) };
    }, [APP, version]);
    await ctx.route(/api\.github\.com\//, r => { gh.hits++; return gh.answer(r); });
    const p = await ctx.newPage(); p.on('pageerror', e => errs.push(version + ': ' + e.message));
    await p.goto(APP); return { ctx, p, gh };
  };
  const says = n => r => r.fulfill({ status: 200, contentType: 'application/json', headers: { 'access-control-allow-origin': '*' }, body: JSON.stringify(release(n)) });
  const shown = p => p.evaluate(() => { const b = document.querySelector('#appnew'); return !!b && !b.hidden && b.getBoundingClientRect().height > 0; });
  const asked = async (p, gh, n) => { for (let i = 0; i < 40 && gh.hits < n; i++) await p.waitForTimeout(250); await p.waitForTimeout(600); return gh.hits >= n; };

  /* 1. an older app: the box, both numbers, the download, Later */
  { const { ctx, p, gh } = await phone('0.1.300', says(309));
    await p.waitForFunction(() => { const b = document.querySelector('#appnew'); return b && !b.hidden; }, null, { timeout: 12000 }).catch(() => {});
    ok('an older app is told a newer one is out, by itself, soon after it starts', await shown(p));
    const box = await p.evaluate(() => { const b = document.querySelector('#appnew'); if (!b) return {}; const r = b.getBoundingClientRect(), a = b.querySelector('#appnew-go'), l = b.querySelector('#appnew-later');
      return { text: b.textContent, href: a && a.href, target: a && a.target, go: a && a.textContent, later: l && l.textContent, left: r.left, right: r.right, top: r.top, w: innerWidth, tall: a ? a.getBoundingClientRect().height : 0, role: b.getAttribute('role') }; });
    ok('it says the newest number and this app\'s own', /0\.1\.309/.test(box.text || '') && /0\.1\.300/.test(box.text || ''), box.text);
    ok('Update goes straight to the download of that release, outside the app', box.href === APK(309) && box.target === '_blank' && /update/i.test(box.go || ''), box.href);
    ok('the box fits a phone and its button is big enough to tap', box.left >= 0 && box.right <= box.w && box.top >= 0 && box.tall >= 36, JSON.stringify([box.left, box.right, box.w, box.tall]));
    ok('a screen reader hears it', box.role === 'status' || box.role === 'alert', box.role);
    await p.screenshot({ path: '/tmp/appupdate_box.png' });
    /* Settings says the same, for after Later */
    await p.click('#appnew-later'); await p.waitForTimeout(300);
    ok('Later puts it away', !(await shown(p)));
    await p.click('#lb-opt'); await p.waitForTimeout(300); await p.click('#sheet-set'); await p.waitForTimeout(700);
    const set = await p.evaluate(() => { const n = document.querySelector('#appnew-set'); return n ? { text: n.textContent, href: (n.querySelector('a') || {}).href } : null; });
    ok('Settings says a newer app is out and links to it', !!set && /0\.1\.309/.test(set.text) && set.href === APK(309), set && set.text);
    /* asked again about the same release: still put away. A newer release again: shown again. */
    const n0 = gh.hits; await p.evaluate(() => window.__atlasAppNew().look());
    ok('asking again asks GitHub again', gh.hits === n0 + 1, gh.hits - n0);
    ok('after Later the same release is not offered again straight away', !(await shown(p)));
    gh.answer = says(311); await p.evaluate(() => window.__atlasAppNew().look()); await p.waitForTimeout(300);
    ok('a still newer release is offered even after Later', await shown(p) && /0\.1\.311/.test(await p.textContent('#appnew')));
    /* coming back to the app: not asked again within minutes; asked again after a while */
    const n1 = gh.hits; await p.evaluate(() => document.dispatchEvent(new Event('visibilitychange'))); await p.waitForTimeout(700);
    ok('coming straight back does not ask GitHub again', gh.hits === n1, gh.hits - n1);
    await p.evaluate(() => { window.__atlasAppNew().at = Date.now() - 3 * 3600e3; document.dispatchEvent(new Event('visibilitychange')); }); await p.waitForTimeout(900);
    ok('coming back after a while asks again', gh.hits === n1 + 1, gh.hits - n1);
    /* Later survives the page loading again (new places are loaded by a reload), in the same run of the app */
    await p.click('#appnew-later'); const n2 = gh.hits; await p.reload(); await asked(p, gh, n2 + 1);
    ok('Later holds when the page loads again', gh.hits > n2 && !(await shown(p)), gh.hits - n2);
    await ctx.close(); }

  /* 2. the newest app, and a test build that is ahead: asked, nothing shown */
  for (const [v, why] of [['0.1.309', 'the newest app'], ['0.1.310', 'a test build ahead of the newest release']]) {
    const { ctx, p, gh } = await phone(v, says(309));
    ok(why + ' asks GitHub', await asked(p, gh, 1), gh.hits);
    ok(why + ' is shown nothing', !(await shown(p)));
    await ctx.close(); }

  /* 3. GitHub refuses, answers nonsense, or cannot be reached: nothing shown, nothing broken */
  for (const [why, answer] of [['GitHub refusing (too many questions)', r => r.fulfill({ status: 403, contentType: 'application/json', headers: { 'access-control-allow-origin': '*' }, body: '{"message":"API rate limit exceeded"}' })],
    ['an answer that is not a release', r => r.fulfill({ status: 200, contentType: 'text/html', headers: { 'access-control-allow-origin': '*' }, body: '<html>hello</html>' })],
    ['a test release named as the newest', r => r.fulfill({ status: 200, contentType: 'application/json', headers: { 'access-control-allow-origin': '*' }, body: JSON.stringify({ tag_name: 'app-test-400', name: 'TEST build 0.1.400', assets: [] }) })],
    ['no connection to GitHub', r => r.abort()]]) {
    const { ctx, p, gh } = await phone('0.1.300', answer);
    await asked(p, gh, 1);
    ok(why + ': nothing shown', gh.hits >= 1 && !(await shown(p)), gh.hits);
    await ctx.close(); }

  /* 4. an app that cannot say its number does not ask at all */
  { const { ctx, p, gh } = await phone('test', says(309)); await p.waitForTimeout(7000);
    ok('an app with no release number asks nothing and shows nothing', gh.hits === 0 && !(await shown(p)), gh.hits);
    await ctx.close(); }

  /* 5. the website never asks GitHub about app releases */
  { const ctx = await browser.newContext({ ...devices['Pixel 7'] }); let hits = 0; await ctx.route(/api\.github\.com\//, r => { hits++; return r.abort(); });
    const p = await ctx.newPage(); p.on('pageerror', e => errs.push('web: ' + e.message)); await p.goto(WEB); await p.waitForTimeout(7000);
    ok('the website asks GitHub nothing and has no box', hits === 0 && !(await shown(p)), hits);
    await ctx.close(); }

  ok('no script errors', errs.length === 0, errs.join(' | ').slice(0, 300));
  await browser.close(); console.log(fails.length ? fails.length + ' FAILED' : 'app update test passed'); process.exit(fails.length ? 1 : 0);
})();
