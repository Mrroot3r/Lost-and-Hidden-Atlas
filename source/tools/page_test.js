// The place page, trimmed and put in a new order (the owner, November 28, 2026: "there is so much clutter in there ... it needs to get
// reordered"; "we need to really focus on keeping the verticality in check, especially on the phone"). What a visitor wants comes first:
// the name, one line under it with the drive time, the photo, the story (cut short, with "more"), the badges with access among them, the
// hours where a place keeps them, and Directions beside the pin button. The rest is one block of small buttons under that (pageTabs): a tap
// opens that one thing below the buttons and shuts the one that was open (the owner, the same evening: "could it be like a list of buttons
// that open a thing below them? Like tabs, instead of all showing at the same time ... ideally, it would be like one screen total"). They
// are: + I was here, Getting there, My notes, Building says, Legos, Maps & links, Whose land?, Offline, Sources, Problem?. Rare actions (Move the pin, Copy coordinates, Change
// start place, Edit and Delete for a place of your own) are under a "..." button beside the heart. The old map's strength slider is not on
// the page: it floats just above the layer bar while the old map is on, with an on/off switch, and goes away after six seconds unused.
//   node tools/page_test.js http://localhost:8766/index.html      (serve the built site first, as for smoke.js)
// Run it after changing renderDetail(), the block of buttons (pageTabs(), U.ui.tab), the "..." menu (pageMenu), the story's "more"
// (storyBox), the Close by list, or the floating old-map control (histFloat).
const { chromium } = require('playwright');
(async()=>{
  const url=process.argv[2]||'http://localhost:8766/index.html';
  const fails=[]; const ok=(name,cond,extra)=>{ console.log((cond?'ok   ':'FAIL ')+name+(extra!==undefined?'  ['+extra+']':'')); if(!cond) fails.push(name); };
  const b=await chromium.launch({proxy:{server:process.env.HTTPS_PROXY||'http://x',bypass:'localhost,127.0.0.1'}});
  const errs=[];
  const open=async(view,store,nofont)=>{ const c=await b.newContext(Object.assign({viewport:view},view.width<800?{hasTouch:true,isMobile:true}:{})); const p=await c.newPage(); p.on('pageerror',e=>errs.push(e.message));
    if(nofont) await c.route(/fonts\.(googleapis|gstatic)\.com/,r=>r.abort());   // a phone with no signal: the app's own font never arrives and the phone's font is drawn
    await c.addInitScript(st=>{ try{ if(location.protocol!=='about:'&&!localStorage.getItem('lost-hidden-atlas-v1')) localStorage.setItem('lost-hidden-atlas-v1',JSON.stringify(st)); }catch(e){} },store);
    await p.goto(url); await p.waitForFunction(()=>window.__atlasMap); await p.waitForTimeout(700); return {c,p}; };
  const go=async(p,id)=>{ await p.evaluate(id=>{ location.hash='#'+id; },id); await p.waitForFunction(id=>{ const h=document.querySelector('#v-detail h2'); return h&&!document.querySelector('#v-detail').hidden&&location.hash==='#'+id; },id,{timeout:6000}).catch(()=>{}); await p.waitForTimeout(500); };
  const HOME={v:1,home:{id:'alb',by:1},ui:{base:'streets',view:[42.6526,-73.7562,14],hist:false}};
  const EDU='state-education-building-albany', LONG='bryce-hospital-tuscaloosa-al', AREA='sheridan-hollow', SHORT='adirondac';
  const {c,p}=await open({width:390,height:844},HOME);

  // ---- the order, on a phone
  await go(p,EDU);
  const tops=sel=>p.evaluate(sel=>sel.map(q=>{ const n=document.querySelector('#v-detail '+q); if(!n) return null; const v=document.querySelector('#v-detail'); return Math.round(n.getBoundingClientRect().top-v.getBoundingClientRect().top+v.scrollTop); }),sel);
  const ORDER=['.dhead','.sub2','#d-story','.dmeta','#d-hours','#d-go','#d-tabs','#d-panels','#d-near'];
  const PANELS=['#d-there','#d-notes','#stone','#lego','#d-links','#d-land','#d-off','#d-src','#prob'];
  { const t=await tops(ORDER), miss=ORDER.filter((q,i)=>t[i]===null), sorted=t.every((x,i)=>i===0||x===null||t[i-1]===null||x>=t[i-1]);
    ok('every part of the page is there',miss.length===0,miss.join(' ')||'all '+ORDER.length);
    ok('in the new order: name, line, story, badges, hours, directions, the block of buttons, then close by',miss.length===0&&sorted,ORDER.map((q,i)=>q+' '+t[i]).join(', ')); }
  ok('the story starts on the first screen, right under the line below the name',await p.evaluate(()=>{ const s=document.querySelector('#d-story'), v=document.querySelector('#v-detail'); if(!s) return false; const prev=s.previousElementSibling; return s.getBoundingClientRect().top<innerHeight&&!!prev&&!/sec/.test(prev.className)&&!s.querySelector('h3'); }));
  { const g=await p.evaluate(()=>{ const r=document.querySelector('#d-go'); if(!r) return null; const a=[...r.querySelectorAll('a')].map(x=>({t:x.textContent,r:x.getBoundingClientRect()})), w=r.getBoundingClientRect().width; return {n:a.length,t:a.map(x=>x.t).join(' | '),same:a.length===2&&Math.abs(a[0].r.top-a[1].r.top)<2,wide:a.every(x=>x.r.width>=w*0.4),h:Math.round(Math.max(...a.map(x=>x.r.height)))}; });
    ok('Directions and Open pin are side by side, half the row each',!!g&&g.n===2&&g.same&&g.wide&&/^Directions/.test(g.t)&&/Pin: hours|Parking/.test(g.t)&&g.h<=44,JSON.stringify(g)); }
  ok('the drive time is on the line under the name, from the start place',await p.evaluate(()=>{ const n=document.querySelector('#v-detail .sub2 #d-time'); return !!n&&/from Albany/.test(n.textContent)&&/\d/.test(n.textContent); }),await p.evaluate(()=>(document.querySelector('#v-detail .sub2')||{}).textContent));
  { const gone=await p.evaluate(()=>{ const v=document.querySelector('#v-detail'), txt=v.textContent, btn=t=>[...v.querySelectorAll('button')].some(x=>x.textContent.trim()===t);
      return {change:!!v.querySelector('#dt-change'),times:v.querySelectorAll('.times .time').length,hist:!!v.querySelector('#d-hist'),histop:!!v.querySelector('#d-hist-op'),leaf:btn('Leaf-off aerial'),lidar:btn('LiDAR'),swipe:[...v.querySelectorAll('button')].some(x=>/^Swipe aerial/.test(x.textContent)),log:btn('Start a field log here'),
        pick:/Pick one to follow it/.test(txt),been:/Been there\? Say what you found/.test(txt),dl:/Downloads the leaf-off aerial/.test(txt),scout:/Scout it from your desk/i.test(txt),take:/Take it offline/i.test(txt),what:[...v.querySelectorAll('h3')].some(h=>h.textContent==='What was here'),gt:[...v.querySelectorAll('h3')].some(h=>h.textContent==='Getting there')}; });
    ok('gone from the page: the start-place button, the layer buttons, the old-map tick box and slider, "Start a field log here", three paragraphs and four headings',Object.values(gone).every(x=>!x),JSON.stringify(gone)); }
  { const h=await p.evaluate(()=>{ const ph=document.querySelector('#v-detail .dphoto'); return document.querySelector('#v-detail').scrollHeight-(ph&&!ph.hidden?Math.round(ph.getBoundingClientRect().height)+10:0); });
    ok('with nothing opened the whole page, without its photo, is about one screen on a phone (it was close to four)',h<=900,h+' px'); }
  { const t=await p.evaluate(P=>{ const r=document.querySelector('#d-tabs'), bs=[...r.querySelectorAll('button')]; return {labels:bs.map(b=>b.textContent.trim()).join(' | '),h:Math.round(r.getBoundingClientRect().height),rows:new Set(bs.map(b=>Math.round(b.getBoundingClientRect().top))).size,small:Math.min(...bs.map(b=>Math.round(b.getBoundingClientRect().height))),sel:bs.filter(b=>b.getAttribute('aria-expanded')==='true').length,
      shown:P.filter(q=>{ const n=document.querySelector('#v-detail '+q); return n&&n.offsetParent!==null; }).join(),there:P.filter(q=>document.querySelector('#v-detail '+q)).length,sum:[...document.querySelectorAll('#d-panels summary')].filter(x=>x.offsetParent!==null).length}; },PANELS);
    ok('under Directions the rest is one block of buttons: ten of them',t.labels==='+ I was here | Getting there | My notes | Building says | Legos | Maps & links | Whose land? | Offline | Sources (2) | Problem?',t.labels);
    ok('three rows at most on a phone, each button tall enough for a thumb',t.rows<=3&&t.h<=130&&t.small>=32,JSON.stringify([t.rows,t.h,t.small]));
    // ... and on narrower phones too, three ways. (1) As it is here. (2) With the app's font kept from loading: the font comes from the web, so a phone
    // with no signal draws its own, wider one. That was the whole of the failure on GitHub's machine, which measured before the font arrived, and it
    // took four guesses about that machine's fonts to see it (December 6, 2026). (3) With the phone's own font and every letter a quarter of a pixel wider (about 4% more text; this machine's
    // own font is already some 4% wider than the app's, and wider than Android's), so the check keeps room in hand. (2) and (3) never use the web font, so they come out the same on every machine; GitHub's cannot reach it at all.
    for(const w of [390,384,375,360]) for(const how of ['','nofont','wide']){ const X=await open({width:w,height:800},HOME,how!==''); await go(X.p,EDU);
      if(how==='wide') await X.p.addStyleTag({content:'#d-tabs .ptab{letter-spacing:.25px}'});
      await X.p.evaluate(()=>Promise.race([document.fonts.ready,new Promise(r=>setTimeout(r,3000))])); await X.p.waitForTimeout(150);
      const r=await X.p.evaluate(()=>{ const bs=[...document.querySelectorAll('#d-tabs button')], R=document.querySelector('#d-tabs').getBoundingClientRect(), tops=[...new Set(bs.map(b=>Math.round(b.getBoundingClientRect().top)))];
        return {rows:tops.length,spare:Math.round(Math.min(...tops.map(t=>R.right-Math.max(...bs.filter(b=>Math.round(b.getBoundingClientRect().top)===t).map(b=>b.getBoundingClientRect().right))))),room:Math.round(R.width),
          widths:bs.map(b=>Math.round(b.getBoundingClientRect().width*10)/10).join(' '),webfont:[...document.fonts].some(f=>f.status==='loaded'&&/Plex Sans$/.test(f.family.replace(/["']/g,'')))}; });
      ok('three rows at most on a phone '+w+' wide'+(how==='nofont'?', with the phone\'s own font (no signal)':how==='wide'?', with the phone\'s own font running 4% wider':''),r.rows<=3&&(how===''||!r.webfont),JSON.stringify(r)); await X.c.close(); }
    ok('nothing is open at first, and every panel is in the page waiting',t.sel===0&&t.shown===''&&t.there===PANELS.length&&t.sum===0,JSON.stringify(t)); }

  // ---- badges: access is one of them; the pin's accuracy only when it is approximate
  { const a=await p.evaluate(()=>{ const m=document.querySelector('#v-detail .dmeta'), acc=m.querySelector('.tag.acc'); return {acc:acc?acc.textContent:null,prec:!!m.querySelector('[class*=" p-"]'),btn:acc?acc.tagName:''}; });
    ok('access is a badge beside the kind and the status',/Open to visitors/.test(a.acc||''),JSON.stringify(a));
    ok('a pin on the spot has no accuracy badge',!a.prec);
    await p.click('#v-detail .dmeta .tag.acc'); await p.waitForTimeout(500);
    ok('tapping the access badge opens Getting there and brings it into view',await p.evaluate(()=>{ const d=document.querySelector('#d-there'); const r=d.getBoundingClientRect(), v=document.querySelector('#v-detail').getBoundingClientRect(); return d.offsetParent!==null&&document.querySelector('#t-there').getAttribute('aria-expanded')==='true'&&r.top>=v.top-2&&r.top<v.bottom-40&&/Short walk/.test(d.textContent)&&/89 Washington Avenue/.test(d.textContent)&&!!d.querySelector('.mono'); }));
    await p.click('#t-there'); await p.waitForTimeout(200);
    ok('a tap on the open button shuts it again',await p.evaluate(()=>document.querySelector('#d-there').offsetParent===null&&document.querySelector('#t-there').getAttribute('aria-expanded')==='false'));
    await go(p,AREA);
    ok('an approximate pin says so with a badge',await p.evaluate(()=>{ const t=document.querySelector('#v-detail .dmeta .p-area'); return !!t&&/approximate/i.test(t.textContent); })); }

  // ---- the story: cut short when long, whole when short
  await go(p,LONG);
  { const s=await p.evaluate(()=>{ const d=document.querySelector('#d-story'), body=d&&d.querySelector('.stbody'), m=d&&d.querySelector('#d-story-more'); return d?{h:Math.round(body.clientHeight),full:body.scrollHeight,more:m?m.textContent:null,vis:!!m&&!m.hidden&&m.offsetParent!==null,exp:m?m.getAttribute('aria-expanded'):null}:null; });
    ok('a long story is cut to a few lines with a "more" button',!!s&&s.h<=180&&s.full>s.h+40&&s.vis&&s.exp==='false',JSON.stringify(s));
    await p.click('#d-story-more'); await p.waitForTimeout(250);
    const e=await p.evaluate(()=>{ const body=document.querySelector('#d-story .stbody'), m=document.querySelector('#d-story-more'); return {h:body.clientHeight,full:body.scrollHeight,exp:m.getAttribute('aria-expanded'),look:/Look for: /.test(body.textContent)}; });
    ok('"more" shows the whole of it, with what to look for',e.h>=e.full-2&&e.exp==='true'&&e.look,JSON.stringify(e)); }
  await go(p,SHORT);
  ok('a short story is shown whole, with no button',await p.evaluate(()=>{ const body=document.querySelector('#d-story .stbody'), m=document.querySelector('#d-story-more'); return !!body&&body.scrollHeight<=body.clientHeight+2&&(!m||m.hidden); }));

  // ---- the block of buttons: one thing open at a time; the one you opened is open on the next place and after a reload
  await go(p,EDU);
  const openNow=()=>p.evaluate(P=>P.filter(q=>{ const n=document.querySelector('#v-detail '+q); return n&&n.offsetParent!==null; }).join()+' / '+[...document.querySelectorAll('#d-tabs button')].filter(b=>b.getAttribute('aria-expanded')==='true').map(b=>b.id).join(),PANELS);
  ok('no stray words on the page',await p.evaluate(()=>!/null|undefined/.test(document.querySelector('#d-tabs').textContent)&&!/\bnull\b|\bundefined\b/.test(document.querySelector('#v-detail').textContent)));
  await p.click('#t-links'); await p.waitForTimeout(250);
  ok('Maps & links opens under the buttons: the outside maps, the pin note and the old map\'s picture',(await openNow())==='#d-links / t-links'&&await p.evaluate(()=>{ const d=document.querySelector('#d-links'), row=document.querySelector('#d-tabs').getBoundingClientRect(); return d.getBoundingClientRect().top>=row.bottom-1&&d.querySelectorAll('.scout a').length>=4&&!!d.querySelector('.pn')&&/within about/.test(d.textContent); }),await openNow());
  await p.click('#t-land'); await p.waitForTimeout(250);
  ok('opening another shuts the first: Whose land? with its owner lookup',(await openNow())==='#d-land / t-land'&&await p.evaluate(()=>[...document.querySelectorAll('#d-land button')].some(x=>x.textContent==='Look up the owner at the pin')),await openNow());
  await p.click('#t-links'); await p.waitForTimeout(200);
  await go(p,LONG); ok('the one you opened is open on the next place',(await openNow())==='#d-links / t-links',await openNow());
  await p.reload(); await p.waitForFunction(()=>window.__atlasMap); await p.waitForTimeout(700); await go(p,EDU);
  ok('and after the page is loaded again',(await openNow())==='#d-links / t-links',await openNow());
  await p.click('#t-links'); await p.waitForTimeout(200); await go(p,LONG);
  ok('shut it and the next place has nothing open',(await openNow())===' / ',await openNow());
  await go(p,EDU); await p.click('#t-notes'); await p.waitForTimeout(200);
  ok('My notes has the progress box and the note, and no field-log button',(await openNow())==='#d-notes / t-notes'&&await p.evaluate(()=>{ const d=document.querySelector('#d-notes'); return !!d.querySelector('#my-status')&&!!d.querySelector('#my-notes')&&![...d.querySelectorAll('button')].some(x=>/field log/i.test(x.textContent)); }));
  await p.fill('#my-notes','Ask at the desk about the rotunda.'); await p.waitForTimeout(500);
  await p.click('#t-notes'); await p.waitForTimeout(200); await go(p,LONG); await go(p,EDU);
  ok('a place you wrote a note about opens with its notes showing, and the button is marked',(await openNow())==='#d-notes / t-notes'&&await p.evaluate(()=>document.querySelector('#my-notes').value.indexOf('rotunda')>0&&document.querySelector('#t-notes').classList.contains('has')),await openNow());
  await p.click('#t-notes'); await p.waitForTimeout(150); await p.click('#d-fav'); await p.waitForTimeout(400);
  ok('shut on this place it stays shut when the page is drawn again (the heart was tapped)',(await openNow())===' / ',await openNow());
  await p.click('#d-fav'); await p.waitForTimeout(300);
  await p.click('#t-lego'); await p.waitForTimeout(200);
  ok('Legos opens the form itself, with no second row to tap',(await openNow())==='#lego / t-lego'&&await p.evaluate(()=>{ const d=document.querySelector('#lego'); return d.querySelectorAll('input[name=lego-k]').length===3&&[...d.querySelectorAll('input[name=lego-k]')].every(i=>i.offsetParent!==null)&&d.querySelector('summary').offsetParent===null; }),await openNow());
  await p.click('#t-off'); await p.waitForTimeout(200);
  ok('Offline holds the save button and no paragraph',(await openNow())==='#d-off / t-off'&&await p.evaluate(()=>{ const d=document.querySelector('#d-off'), b=d.querySelector('button'); return !!b&&/^Save for offline/.test(b.textContent)&&!d.querySelector('h3')&&d.getBoundingClientRect().height<=70; }),await openNow());
  await p.click('#t-src'); await p.waitForTimeout(200);
  ok('Sources holds the links the write-up came from',(await openNow())==='#d-src / t-src'&&await p.evaluate(()=>document.querySelectorAll('#d-src a').length===2));
  await p.click('#t-src'); await p.waitForTimeout(150);
  await p.click('#visit-add'); await p.waitForTimeout(300);
  ok('"+ I was here" is one of the buttons and opens the report form straight away',await p.evaluate(()=>{ const f=document.querySelector('#visit-form'), row=document.querySelector('#d-tabs'); return !!f&&f.offsetParent!==null&&f.getBoundingClientRect().top>=row.getBoundingClientRect().bottom-1; }));
  await p.click('.visit-v[data-v="found"]'); await p.fill('#visit-x','Made-up report for the test.'); await p.click('#visit-save'); await p.waitForTimeout(1300);
  ok('a saved report stays in view, and the button now counts the reports',await p.evaluate(()=>{ const it=document.querySelector('#visits .visit-item'), b=document.querySelector('#t-visits'); return !!it&&it.offsetParent!==null&&!!b&&/^Visits \(1\)$/.test(b.textContent.trim())&&b.getAttribute('aria-expanded')==='true'&&!!document.querySelector('#visits #visit-add'); }),await p.evaluate(()=>document.querySelector('#d-tabs').textContent.slice(0,40)));
  await p.evaluate(()=>{ window.confirm=()=>true; document.querySelector('#visits .visit-del').click(); }); await p.waitForTimeout(300);

  // ---- close by: three, and the rest behind a button
  { const n=await p.evaluate(()=>{ const d=document.querySelector('#d-near'); const li=[...d.querySelectorAll('li')], m=d.querySelector('#d-near-more'); return {all:li.length,seen:li.filter(x=>x.offsetParent!==null).length,more:m?m.textContent:null}; });
    ok('Close by shows three places and a button for the rest',n.all>3&&n.seen===3&&/more/.test(n.more||''),JSON.stringify(n));
    ok('each has its mark in front, as on the map (the icon of its kind since December 25, 2026: tools/listmark_test.js)',await p.evaluate(()=>[...document.querySelectorAll('#d-near li')].filter(x=>x.offsetParent!==null).every(li=>{ const d=li.querySelector('.gdot svg, .dot'); if(!d) return false; const r=d.getBoundingClientRect(); return r.width>=9&&r.height>=9; })));
    await p.click('#d-near-more'); await p.waitForTimeout(200);
    const a=await p.evaluate(()=>{ const d=document.querySelector('#d-near'); const li=[...d.querySelectorAll('li')], m=d.querySelector('#d-near-more'); return {all:li.length,seen:li.filter(x=>x.offsetParent!==null).length,more:!!m&&m.offsetParent!==null}; });
    ok('the button shows them all and goes away',a.seen===a.all&&!a.more,JSON.stringify(a)); }

  // ---- the "..." menu beside the heart
  { const h=await p.evaluate(()=>{ const hd=document.querySelector('#v-detail .dhead'), m=hd.querySelector('#d-more'), f=hd.querySelector('#d-fav'); if(!m) return null; const a=m.getBoundingClientRect(), z=f.getBoundingClientRect(); return {row:Math.abs(a.top-z.top)<3,left:a.right<=z.left+1,w:Math.round(a.width),hh:Math.round(a.height),lab:m.getAttribute('aria-label'),exp:m.getAttribute('aria-expanded'),menu:!!document.querySelector('#d-menu:not([hidden])')}; });
    ok('a "more" button sits beside the heart, with its menu shut',!!h&&h.row&&h.left&&h.w>=36&&h.hh>=30&&/More/.test(h.lab||'')&&h.exp==='false'&&!h.menu,JSON.stringify(h));
    await p.click('#d-more'); await p.waitForTimeout(200);
    const items=await p.evaluate(()=>{ const m=document.querySelector('#d-menu'); return m&&!m.hidden?[...m.querySelectorAll('button')].map(x=>x.textContent.trim()):null; });
    ok('it holds Move the pin, Copy coordinates and Change start place',!!items&&items.join(' | ')==='Move the pin | Copy coordinates | Change start place',(items||[]).join(' | '));
    ok('the menu is inside the page and every row is big enough for a thumb',await p.evaluate(()=>{ const m=document.querySelector('#d-menu').getBoundingClientRect(); return m.left>=0&&m.right<=innerWidth&&[...document.querySelectorAll('#d-menu button')].every(x=>x.getBoundingClientRect().height>=40); }));
    const drag0=await p.evaluate(()=>document.querySelectorAll('.leaflet-marker-draggable').length);
    await p.evaluate(()=>{ [...document.querySelectorAll('#d-menu button')].find(x=>x.textContent.trim()==='Move the pin').click(); }); await p.waitForTimeout(300);
    ok('Move the pin lets the pin be dragged, says so, and shuts the menu',await p.evaluate(n=>{ const menu=document.querySelector('#d-menu'); return document.querySelectorAll('.leaflet-marker-draggable').length===n+1&&(!menu||menu.hidden)&&/Drag the pin/.test(document.querySelector('#banner').textContent); },drag0));
    await p.click('#d-more'); await p.waitForTimeout(150); await p.click('#v-detail .sub2',{position:{x:4,y:4}}); await p.waitForTimeout(200);
    ok('a tap anywhere else shuts the menu',await p.evaluate(()=>{ const m=document.querySelector('#d-menu'); return !m||m.hidden; }));
    await p.click('#d-more'); await p.waitForTimeout(150); await p.evaluate(()=>{ [...document.querySelectorAll('#d-menu button')].find(x=>x.textContent.trim()==='Change start place').click(); }); await p.waitForTimeout(450);
    ok('Change start place opens Settings at the start place',await p.evaluate(()=>{ const n=document.querySelector('#set-home'); return !!n&&n.offsetParent!==null; }));
    await p.evaluate(()=>{ const x=document.querySelector('#sheet-x'); if(x) x.click(); }); await p.waitForTimeout(300); }

  // ---- the old map's strength floats above the layer bar, and goes away by itself
  { await go(p,EDU);
    ok('no floating old-map control while the old map is off',await p.evaluate(()=>{ const f=document.querySelector('#histf'); return !f||f.hidden; }));
    await p.evaluate(()=>{ document.querySelector('#lb-hist').click(); });
    await p.waitForFunction(()=>!!document.querySelector('.leaflet-hist-pane img'),null,{timeout:8000}).catch(()=>{}); await p.waitForTimeout(300);
    const f=await p.evaluate(()=>{ const f=document.querySelector('#histf'); if(!f||f.hidden) return null; const r=f.getBoundingClientRect(), bar=document.querySelector('#lbar').getBoundingClientRect(), st=document.querySelector('#stage').getBoundingClientRect(), back=document.querySelector('#mapback').getBoundingClientRect();
      return {gap:Math.round(bar.top-r.bottom),in:r.left>=st.left&&r.right<=st.right,clear:r.left>=back.right||r.top>=back.bottom||r.bottom<=back.top,label:f.querySelector('.hl').textContent,op:!!f.querySelector('#histf-op'),on:f.querySelector('#histf-on').getAttribute('aria-pressed'),h:Math.round(r.height)}; });
    ok('with the old map on, a small control floats just above the layer bar: the year, a slider and a switch',!!f&&f.gap>=0&&f.gap<=40&&f.in&&f.clear&&/1927/.test(f.label)&&f.op&&f.on==='true'&&f.h<=48,JSON.stringify(f));
    await p.evaluate(()=>{ const s=document.querySelector('#histf-op'); s.value='0.3'; s.dispatchEvent(new Event('input',{bubbles:true})); }); await p.waitForTimeout(450);
    ok('the slider sets how strongly the old map shows',await p.evaluate(()=>{ const i=document.querySelector('.leaflet-hist-pane img'); return !!i&&Math.abs(+i.style.opacity-0.3)<0.01&&JSON.parse(localStorage.getItem('lost-hidden-atlas-v1')).ui.histOp===0.3; }));
    await p.click('#histf-on'); await p.waitForTimeout(300);
    ok('the switch takes the old map off and stays where it is',await p.evaluate(()=>{ const f=document.querySelector('#histf'); return !document.querySelector('.leaflet-hist-pane img')&&!f.hidden&&f.querySelector('#histf-on').getAttribute('aria-pressed')==='false'&&document.querySelector('#lb-hist').getAttribute('aria-pressed')==='false'; }));
    await p.click('#histf-on'); await p.waitForFunction(()=>!!document.querySelector('.leaflet-hist-pane img'),null,{timeout:8000}).catch(()=>{});
    ok('and puts it back',await p.evaluate(()=>!!document.querySelector('.leaflet-hist-pane img')&&document.querySelector('#lb-hist').getAttribute('aria-pressed')==='true'));
    await p.waitForTimeout(4000); await p.evaluate(()=>{ const s=document.querySelector('#histf-op'); s.value='0.5'; s.dispatchEvent(new Event('input',{bubbles:true})); });
    await p.waitForTimeout(4000);
    ok('using it keeps it up: four seconds after a touch it is still there',await p.evaluate(()=>!document.querySelector('#histf').hidden));
    await p.waitForTimeout(3000);
    ok('six seconds after the last touch it is gone; the old map stays on',await p.evaluate(()=>document.querySelector('#histf').hidden&&!!document.querySelector('.leaflet-hist-pane img')));
    await p.evaluate(()=>{ document.querySelector('#lb-hist').click(); }); await p.waitForTimeout(300); }

  // ---- when it was built (the owner, November 29, 2026): one line from the recorded dates, and "Seems impossible" for a fast build through a winter
  { const B=await open({width:390,height:844},HOME), q=B.p; await go(q,'grace-methodist-church-speculator');
    const b=await q.evaluate(()=>{ const n=document.querySelector('#v-detail #d-built'); if(!n) return null; const st=document.querySelector('#d-story'), m=document.querySelector('#v-detail .dmeta'), r=n.getBoundingClientRect(); return {t:n.querySelector('.bt').textContent,imp:(n.querySelector('#d-imp')||{}).textContent||'',why:!!document.querySelector('#d-built-why:not([hidden])'),after:!st||r.top>=st.getBoundingClientRect().bottom-1,before:r.bottom<=m.getBoundingClientRect().top+1,h:Math.round(r.height)}; });
    ok('a place with recorded dates says how long it took to build, between the story and the badges',!!b&&b.t==='Built in 11 months: cornerstone November 15, 1908, dedicated October 1909'&&b.after&&b.before,JSON.stringify(b));
    ok('a year or less through cold months carries the mark "Seems impossible", with its reasons folded away',!!b&&b.imp==='Seems impossible'&&!b.why&&b.h<=80,JSON.stringify(b));
    await q.click('#d-imp'); await q.waitForTimeout(200);
    const w=await q.evaluate(()=>{ const n=document.querySelector('#d-built-why'); return n&&!n.hidden?n.textContent:''; });
    ok('a tap gives the rule behind it: a year or less, the cold months by name, the weather station, and that the temperatures are today\'s',/a year or less/.test(w)&&/November, December, January, February and March/.test(w)&&/under 40/.test(w)&&/Glens Falls/.test(w)&&/today/.test(w)&&/not a record of that winter/.test(w),w.slice(0,330));
    ok('and says the mark is a judgement and how the dates are known, in the source\'s words',/judgement/.test(w)&&/historical society/.test(w),w.slice(-260));
    ok('nothing on the page explains the mark away',!/heated|enclosure|winter measures/i.test(w));
    await go(q,'union-springs-carnegie-library-al');
    ok('a fast build where it is warm has the line and no mark',await q.evaluate(()=>{ const n=document.querySelector('#v-detail #d-built'); return !!n&&/^Built in 11 months/.test(n.querySelector('.bt').textContent)&&!n.querySelector('#d-imp'); }));
    await go(q,'st-peters-by-the-sea-sitka');
    ok('where a second source adds something, the note shows with the reasons',await q.evaluate(()=>{ document.querySelector('#d-built .bhow').click(); return /first service was held on November 26, 1899/.test(document.querySelector('#d-built-why').textContent); }));
    // "work began" (the owner, November 30, 2026: "better to have the information on there and have it just say that it's not the same quality")
    await go(q,'beaumont-hotel-ouray');
    const bg=await q.evaluate(()=>{ const n=document.querySelector('#v-detail #d-built'); if(!n) return null; n.querySelector('.bhow').click(); return {t:n.querySelector('.bt').textContent,why:document.querySelector('#d-built-why').textContent}; });
    ok('a build timed from the day work began says so on the line, and the reasons call that a looser date than a cornerstone',!!bg&&/^Built in 5 months: work begun July 5, 1886/.test(bg.t)&&/looser/.test(bg.why)&&/work began/.test(bg.why),JSON.stringify(bg));
    // Which place has no dates is asked of the data, not written here: the State Education Building stood in for one until the dates job
    // found its completion date (December 15, 2026), and the full run on main failed twice on a check that had nothing wrong with the app.
    const NOBD=await q.evaluate(()=>{ const s=window.__atlasNM.sites().find(x=>!x.bd&&!x.mine&&x.cat&&x.cat!=='lead'&&x.cat!=='lidar'&&x.name); return s?s.id:''; });
    ok('some place on the map has no dates recorded, to test with',!!NOBD,NOBD);
    await go(q,NOBD);
    ok('a place with no dates recorded has no such line',await q.evaluate(()=>!document.querySelector('#v-detail #d-built')),NOBD);
    await B.c.close(); }

  // ---- a first visit: no start place, so no drive time, and the menu offers to set one
  { const A=await open({width:390,height:844},{v:1,ui:{base:'streets',view:[42.6526,-73.7562,14],hist:false}}); await go(A.p,EDU);
    ok('with no start place there is no drive time on the page',await A.p.evaluate(()=>!document.querySelector('#v-detail #d-time')&&!/from /.test(document.querySelector('#v-detail .sub2').textContent)));
    await A.p.click('#d-more'); await A.p.waitForTimeout(200);
    ok('and the menu offers to set one',await A.p.evaluate(()=>[...document.querySelectorAll('#d-menu button')].some(x=>x.textContent.trim()==='Set a start place for drive times')));
    await A.c.close(); }

  // ---- a place of your own: Edit and Delete are in the menu
  { const M=await open({width:390,height:844},Object.assign({},HOME,{custom:[{id:'my-test-1',mine:true,name:'A made-up shed',name2:'',town:'',years:'',reg:'',cat:'landmark',st:'standing',lat:42.6551,lon:-73.7601,prec:'exact',acc:'view',eff:'walk',conf:'lead',tags:[],story:'',links:[]}]})), p=M.p;
    await go(p,'my-test-1'); await p.click('#d-more'); await p.waitForTimeout(200);
    const items=await p.evaluate(()=>[...document.querySelectorAll('#d-menu button')].map(x=>x.textContent.trim()));
    ok('a place of your own adds Edit and Delete to the menu',items.includes('Edit')&&items.includes('Delete')&&items.includes('Move the pin'),items.join(' | '));
    ok('and still has "Send to the public Atlas" at the top of its page',await p.evaluate(()=>{ const b=document.querySelector('#v-detail #lead-send'); return !!b&&b.getBoundingClientRect().top<innerHeight; }));
    await p.evaluate(()=>{ [...document.querySelectorAll('#d-menu button')].find(x=>x.textContent.trim()==='Delete').click(); }); await p.waitForTimeout(200);
    ok('Delete asks once more before it deletes, with the menu still open',await p.evaluate(()=>{ const m=document.querySelector('#d-menu'); return !m.hidden&&[...m.querySelectorAll('button')].some(x=>/Really delete/.test(x.textContent)); }));
    await M.c.close(); }
  await c.close();

  // ---- a wide screen: the same order and the same block of buttons
  { const W=await open({width:1280,height:800},HOME); await go(W.p,EDU);
    const t=await W.p.evaluate(sel=>sel.map(q=>{ const n=document.querySelector('#v-detail '+q); return n?Math.round(n.getBoundingClientRect().top+document.querySelector('#v-detail').scrollTop):null; }),ORDER);
    ok('a wide screen has the same order',t.every((x,i)=>x!==null&&(i===0||x>=t[i-1])),t.join(','));
    ok('and the same buttons, with nothing open at first',await W.p.evaluate(()=>document.querySelectorAll('#d-tabs button').length===10&&![...document.querySelectorAll('#d-tabs button')].some(b=>b.getAttribute('aria-expanded')==='true')));
    await W.p.evaluate(()=>{ document.querySelector('#lb-hist').click(); }); await W.p.waitForFunction(()=>!!document.querySelector('.leaflet-hist-pane img'),null,{timeout:8000}).catch(()=>{}); await W.p.waitForTimeout(300);
    ok('the floating old-map control shows there too, inside the map',await W.p.evaluate(()=>{ const f=document.querySelector('#histf'); if(!f||f.hidden) return false; const r=f.getBoundingClientRect(), st=document.querySelector('#stage').getBoundingClientRect(), bar=document.querySelector('#lbar').getBoundingClientRect(); return r.left>=st.left&&r.right<=st.right&&r.top>=st.top&&r.bottom<=st.bottom&&(r.top>=bar.bottom||r.bottom<=bar.top||r.right<=bar.left||r.left>=bar.right); }));
    ok('and covers neither the zoom buttons nor the scale',await W.p.evaluate(()=>{ const r=document.querySelector('#histf').getBoundingClientRect(); return ['.leaflet-control-zoom','.leaflet-control-scale','#mapback'].every(q=>{ const n=document.querySelector(q); if(!n||n.offsetParent===null) return true; const z=n.getBoundingClientRect(); return r.top>=z.bottom||r.bottom<=z.top||r.right<=z.left||r.left>=z.right; }); }));
    await W.c.close(); }

  ok('no script errors',errs.length===0,errs.join(' | '));
  await b.close();
  if(fails.length){ console.log('\n'+fails.length+' FAILED'); process.exit(1); } console.log('\npage test passed');
})();
