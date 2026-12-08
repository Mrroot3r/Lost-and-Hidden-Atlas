/* Checks that the Android app says when a newer app is out (the owner, December 8, 2026: "I open the app and think I'm
   updated, and then I forget and I go out"). Shortly after it starts, and when it is brought back after a while, the app
   asks GitHub for the newest release and compares its number with its own. A newer one puts a box at the top with both
   numbers, an Update link straight to the download, and Later. Nothing shows when the app is the newest, when it is a
   test build that is ahead, when GitHub does not answer, or on the website.
   Test builds (the owner, December 8, 2026: "as long as it's clear I'm updating to a beta ... I updated again and that
   didn't have the changes from the beta version. And then I mistested it"): a pull request's build calls itself
   0.1.<number>-test<pull request>. With "Offer test builds too" on, a test build of a pull request labelled beta is
   offered, in those words. An app that is a test build shows a TEST tag, is never offered a normal app that lacks the
   test's changes while the test is open, and is told when the test has a newer build, was merged or was dropped.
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
  const json = (r, o, status) => r.fulfill({ status: status || 200, contentType: 'application/json', headers: { 'access-control-allow-origin': '*' }, body: JSON.stringify(o) });
  /* GitHub as a small world: w.rel = release numbers, w.test = [[number, pull request]], w.marked = {pull request: title} (open and labelled beta),
     w.pulls = {number: {state, merged, merged_at, merge_commit_sha, title}}, w.has = {release number: true} (that release holds the merged test) */
  const TAPK = n => 'https://github.com/Mrroot3r/Lost-and-Hidden-Atlas/releases/download/app-test-' + n + '/lost-hidden-atlas.apk';
  const world = (w, r, u, k) => {
    const rels = (w.rel || []).map(n => Object.assign(release(n), { target_commitish: 'sha' + n, published_at: '2026-12-08T0' + (n % 10) + ':00:00Z' }))
      .concat((w.test || []).map(([n, pr]) => ({ tag_name: 'app-test-' + n, name: 'TEST build 0.1.' + n + ' (pull request #' + pr + ', not merged)', prerelease: true, target_commitish: 'tsha' + n, published_at: '2026-12-08T00:00:00Z', assets: [{ name: 'lost-hidden-atlas.apk', browser_download_url: TAPK(n) }] })))
      .sort((a, b) => +b.tag_name.replace(/\D/g, '') - +a.tag_name.replace(/\D/g, ''));
    if (k === 'latest') { const top = rels.find(x => !x.prerelease); return top ? json(r, top) : json(r, { message: 'Not Found' }, 404); }
    if (k === 'list') return json(r, rels);
    if (k === 'marked') return json(r, Object.keys(w.marked || {}).map(n => ({ number: +n, title: w.marked[n], state: 'open', pull_request: {}, labels: [{ name: 'beta' }] })).concat([{ number: 9, title: 'An issue, not a pull request', state: 'open', labels: [{ name: 'beta' }] }]));
    if (k === 'pull') { const n = /\/pulls\/(\d+)/.exec(u)[1], q = (w.pulls || {})[n]; return q ? json(r, Object.assign({ number: +n }, q)) : json(r, { message: 'Not Found' }, 404); }
    if (k === 'compare') { const m = /\/compare\/([^.]+)\.\.\.sha(\d+)/.exec(u); return json(r, { status: m && (w.has || {})[m[2]] ? 'ahead' : 'diverged' }); }
    return json(r, { message: 'Not Found' }, 404); };
  const phone = async (version, answer, beta) => {
    const ctx = await browser.newContext({ ...devices['Pixel 7'] }), gh = { hits: 0, answer, asked: {} };
    await ctx.addInitScript(([base, v, beta]) => {
      try { localStorage.setItem('atlas-base', base); if (beta && !localStorage.getItem('lost-hidden-atlas-v1')) localStorage.setItem('lost-hidden-atlas-v1', JSON.stringify({ set: { beta: true } })); } catch (e) {}
      window.Capacitor = { isNativePlatform: () => true, nativePromise: (plugin, m) => new Promise((res, rej) => {
        if (plugin !== 'FieldLog') { rej(new Error('no such plugin')); return; }
        if (m === 'status') res({ recording: false, running: false, logId: '', started: 0, count: 0, fine: true, background: false, gps: true, battery: false, version: v, android: 36, phone: 'Stand-in', fixes: 0, kept: 0, error: '' });
        else if (m === 'points') res({ points: [] }); else if (m === 'marks') res({ marks: [] }); else if (m === 'fixes') res({ text: '' });
        else if (m === 'media' || m === 'recent') res({ access: 'all', items: [] }); else res({}); }) };
    }, [APP, version, !!beta]);
    await ctx.route(/api\.github\.com\//, r => { gh.hits++; const u = r.request().url(), k = /\/releases\/latest/.test(u) ? 'latest' : /\/releases\?/.test(u) ? 'list' : /\/issues\?/.test(u) ? 'marked' : /\/pulls\/\d+/.test(u) ? 'pull' : /\/compare\//.test(u) ? 'compare' : 'other'; gh.asked[k] = (gh.asked[k] || 0) + 1;
      return typeof gh.answer === 'function' ? gh.answer(r) : world(gh.answer, r, u, k); });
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

  /* ---- test builds ---- */
  const box = p => p.evaluate(() => { const b = document.querySelector('#appnew'); if (!b || b.hidden) return null; const a = b.querySelector('#appnew-go'); return { text: b.querySelector('.appnew-t').textContent, href: a.href, go: a.textContent }; });
  const tag = p => p.evaluate(() => { const t = document.querySelector('#apptest'); return t && !t.hidden && t.getBoundingClientRect().height > 0 ? t.textContent : ''; });
  const setline = async p => { await p.click('#lb-opt'); await p.waitForTimeout(300); await p.click('#sheet-set'); await p.waitForTimeout(700);   // the line and the switch are in the folded section "Where the app gets its places"
    return p.evaluate(() => { const n = document.querySelector('#appnew-set'), d = n && n.closest('details'); if (d) { d.open = true; n.scrollIntoView({ block: 'center' }); } return n ? n.textContent : ''; }); };
  const settle = async (p, gh, n) => { await asked(p, gh, n || 1); await p.waitForTimeout(900); };

  /* 6. the switch is off: a test build is never offered, and GitHub is asked one thing only */
  { const { ctx, p, gh } = await phone('0.1.311', { rel: [311], test: [[312, 1820]], marked: { 1820: 'GPS: try the blended position' } });
    await settle(p, gh);
    ok('with the switch off a test build is not offered', !(await box(p)) && !(await tag(p)));
    ok('with the switch off GitHub is asked for the latest release and nothing else', gh.asked.latest >= 1 && !gh.asked.list && !gh.asked.marked && !gh.asked.pull, JSON.stringify(gh.asked));
    /* the switch is in Settings, off, and turning it on asks again and offers the test */
    await setline(p);
    const sw = await p.evaluate(() => { const i = document.querySelector('#set-beta'); return i ? { on: i.checked, words: i.closest('label').textContent } : null; });
    ok('Settings has the switch "Offer test builds too", off to begin with', !!sw && sw.on === false && /test builds/i.test(sw.words), sw && sw.words);
    await p.click('#set-beta'); await p.waitForTimeout(1500);
    const b = await box(p);
    ok('switching it on offers the marked test build at once', !!b && /TEST/.test(b.text), b && b.text);
    await ctx.close(); }

  /* 7. the switch is on: a marked test build is offered as a test, with what it tries */
  { const { ctx, p, gh } = await phone('0.1.311', { rel: [311], test: [[312, 1820], [310, 1816]], marked: { 1820: 'GPS: try the blended position' } }, true);
    await settle(p, gh, 2); const b = await box(p);
    ok('a marked test build is offered, called a TEST build, with both numbers', !!b && /TEST build/.test(b.text) && /0\.1\.312-test1820/.test(b.text) && /0\.1\.311/.test(b.text), b && b.text);
    ok('it says what the test tries', !!b && /GPS: try the blended position/.test(b.text), b && b.text);
    ok('its button says it installs the test and goes to the test build\'s download', !!b && /test/i.test(b.go) && b.href === TAPK(312), b && [b.go, b.href].join(' '));
    await p.screenshot({ path: '/tmp/appupdate_testbox.png' });
    await ctx.close(); }
  /* a test build nobody marked, and a release that overtook a marked test */
  { const { ctx, p, gh } = await phone('0.1.311', { rel: [311], test: [[312, 1821]], marked: { 1820: 'GPS' } }, true);
    await settle(p, gh, 2);
    ok('a test build of a pull request not marked beta is not offered', !(await box(p)), JSON.stringify(gh.asked));
    await ctx.close(); }
  { const { ctx, p, gh } = await phone('0.1.311', { rel: [311, 313], test: [[312, 1820]], marked: { 1820: 'GPS' } }, true);
    await settle(p, gh, 1); const b = await box(p);
    ok('a normal release newer than the marked test is offered instead, as a normal update', !!b && /0\.1\.313\./.test(b.text) && !/TEST/.test(b.text) && b.href === APK(313), b && b.text);
    await ctx.close(); }

  /* 8. on a test build whose pull request is still open: the tag, and no offer of a normal app that lacks the test */
  { const { ctx, p, gh } = await phone('0.1.312-test1820', { rel: [311, 313], test: [[312, 1820]], pulls: { 1820: { state: 'open', merged: false, title: 'GPS: try the blended position' } } });
    await settle(p, gh, 2);
    const t = await tag(p);
    ok('a test build wears a TEST tag with its number', /TEST/.test(t) && /312/.test(t), t);
    ok('on an open test, a newer normal app that lacks the test is NOT offered', !(await box(p)), JSON.stringify(gh.asked));
    await p.screenshot({ path: '/tmp/appupdate_testtag.png' });
    const line = await setline(p);
    ok('Settings says this is a test build, of which pull request, and that the normal app lacks its changes', /TEST build/.test(line) && /1820/.test(line) && /GPS: try the blended position/.test(line) && /0\.1\.313/.test(line) && /does not have/.test(line), line);
    await p.screenshot({ path: '/tmp/appupdate_testset.png' });
    await ctx.close(); }
  /* a newer build of the same test */
  { const { ctx, p, gh } = await phone('0.1.312-test1820', { rel: [311, 313], test: [[312, 1820], [314, 1820], [315, 1830]], pulls: { 1820: { state: 'open', merged: false, title: 'GPS' } } });
    await settle(p, gh, 2); const b = await box(p);
    const over = await p.evaluate(() => { const t = document.querySelector('#apptest').getBoundingClientRect(), b = document.querySelector('#appnew').getBoundingClientRect(); return t.bottom > b.top && t.top < b.bottom && t.right > b.left && t.left < b.right; });
    ok('the box does not cover the TEST tag', over === false);
    await p.screenshot({ path: '/tmp/appupdate_testnewer.png' });
    ok('a newer build of the same test is offered, said to be the same test', !!b && /newer build of the test you are on/i.test(b.text) && /0\.1\.314-test1820/.test(b.text) && b.href === TAPK(314), b && b.text);
    await ctx.close(); }

  /* 9. the test was merged: the normal app that holds it is offered, and only that one */
  { const { ctx, p, gh } = await phone('0.1.312-test1820', { rel: [311, 313, 315], has: { 315: true }, test: [[312, 1820]], pulls: { 1820: { state: 'closed', merged: true, merged_at: '2026-12-08T04:30:00Z', merge_commit_sha: 'abc123', title: 'GPS' } } });
    await settle(p, gh, 3); const b = await box(p);
    ok('a merged test is told the normal app now has its changes, and is given the release that holds them', !!b && /now part of the normal app/i.test(b.text) && /0\.1\.315/.test(b.text) && b.href === APK(315), b && b.text);
    await ctx.close(); }
  { const { ctx, p, gh } = await phone('0.1.312-test1820', { rel: [311, 313], has: {}, test: [[312, 1820]], pulls: { 1820: { state: 'closed', merged: true, merged_at: '2026-12-08T04:30:00Z', merge_commit_sha: 'abc123', title: 'GPS' } } });
    await settle(p, gh, 3);
    ok('a merged test is offered nothing while no release holds its changes yet', !(await box(p)) && gh.asked.compare >= 1, JSON.stringify(gh.asked));
    await ctx.close(); }

  /* 10. the test was dropped: the normal app is offered, and it says the test was dropped */
  { const { ctx, p, gh } = await phone('0.1.312-test1820', { rel: [311, 313], test: [[312, 1820]], pulls: { 1820: { state: 'closed', merged: false, title: 'GPS' } } });
    await settle(p, gh, 2); const b = await box(p);
    ok('a dropped test is told so and given the normal app', !!b && /dropped/i.test(b.text) && /0\.1\.313/.test(b.text) && b.href === APK(313), b && b.text);
    await ctx.close(); }

  /* 11. a test build with no connection still wears its tag and is offered nothing */
  { const { ctx, p, gh } = await phone('0.1.312-test1820', r => r.abort());
    await settle(p, gh, 1);
    ok('offline, a test build still wears its tag and is offered nothing', /TEST/.test(await tag(p)) && !(await box(p)));
    await ctx.close(); }

  ok('no script errors', errs.length === 0, errs.join(' | ').slice(0, 300));
  await browser.close(); console.log(fails.length ? fails.length + ' FAILED' : 'app update test passed'); process.exit(fails.length ? 1 : 0);
})();
