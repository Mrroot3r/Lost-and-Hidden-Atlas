// A phone turned on its side: the menu on the left, the map on the right, nothing that scrolls along the bottom edge
// (Android takes a swipe there as "go home" or "switch app").
//   node tools/land_test.js http://localhost:8766/index.html      (serve the built site first, as for smoke.js)
// Run it after changing the page layout in app.css (the grid, the layer bar, the Map options sheet), the Full button,
// or the head of a place page (.dhead, which stays put while the page scrolls).
// Screenshots go to /tmp/land_*.png.
const { chromium } = require('playwright');
(async()=>{
  const fails=[]; const ok=(name,cond,extra)=>{ console.log((cond?'ok   ':'FAIL ')+name+(extra!==undefined?'  ['+extra+']':'')); if(!cond) fails.push(name); };
  const b=await chromium.launch({proxy:{server:process.env.HTTPS_PROXY||'http://x',bypass:'localhost,127.0.0.1'}});
  const c=await b.newContext({viewport:{width:390,height:844},deviceScaleFactor:2,hasTouch:true,isMobile:true,userAgent:'Mozilla/5.0 (Linux; Android 14; Pixel 7) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0 Mobile Safari/537.36'});
  const p=await c.newPage(); const errs=[]; p.on('pageerror',e=>errs.push(e.message));
  await p.goto(process.argv[2]||'http://localhost:8766/index.html'); await p.waitForFunction(()=>window.__atlasMap); await p.waitForTimeout(600);
  // ---- a first visit on a slow connection: the page is some megabytes, and until it has all come the reader used to see an empty map and an
  // empty list with no word that anything was happening (found November 28, 2026). The page itself now says it is loading, in words that
  // are there before any script runs, and they go when the map is up.
  { const c2=await b.newContext({viewport:{width:390,height:844},javaScriptEnabled:false}); const q=await c2.newPage(); await q.goto(process.argv[2]||'http://localhost:8766/index.html'); await q.waitForTimeout(300);
    const w=await q.evaluate(()=>{ const n=document.querySelector('#loadnote'), l=document.querySelector('#list'), st=document.querySelector('#stage').getBoundingClientRect(); if(!n) return null; const r=n.getBoundingClientRect(); return {note:n.textContent.trim(),seen:r.width>0&&r.height>0&&r.left>=st.left&&r.right<=st.right&&r.top>=st.top&&r.bottom<=st.bottom,list:l.textContent.trim()}; });
    ok('before the page has finished coming, the map and the list each say they are loading',!!w&&/Loading/.test(w.note)&&w.seen&&/Loading/.test(w.list),JSON.stringify(w)); await c2.close();
    ok('once the map is up, those words are gone',await p.evaluate(()=>!document.querySelector('#loadnote')&&!/Loading the places/.test(document.querySelector('#list').textContent))); }
  const R=sel=>p.evaluate(sel=>{ const n=document.querySelector(sel); if(!n||n.offsetParent===null&&getComputedStyle(n).position!=='fixed') return null; const r=n.getBoundingClientRect(); return {l:r.left,t:r.top,r:r.right,b:r.bottom,w:r.width,h:r.height}; },sel);
  const mapSize=()=>p.evaluate(()=>{ const s=window.__atlasMap.getSize(); return [s.x,s.y]; });
  // ---- upright: as it was
  let side=await R('#side'), stage=await R('#stage');
  ok('upright: the map is above the menu',stage.b<=side.t+1&&stage.w>380,[stage.b,side.t].join(' '));
  // ---- upright: slimmer bars (the owner, November 28, 2026: "cut that bar by like 1/3", tabs "way smaller" with lines between them so
  // the wrong one is not hit; Full dropped where the bar can be dragged; Compare always in reach, then More, then Me at the far right)
  { const m=await p.evaluate(()=>{ const r=q=>{ const e=document.querySelector(q); return e?e.getBoundingClientRect():null; }, t=[...document.querySelectorAll('.tabs button')];
      return {bar:r('#lbar').height,tabs:r('.tabs').height,tabW:Math.min(...t.map(x=>x.getBoundingClientRect().width)),lines:t.slice(1).every(x=>parseFloat(getComputedStyle(x).borderLeftWidth)>=1),
        fix:[...document.querySelectorAll('#lfix .lb')].filter(x=>x.offsetParent!==null).map(x=>x.id),inScroll:!!document.querySelector('#lscroll #lb-cmp'),ic:r('#lb-streets svg').height,txt:parseFloat(getComputedStyle(document.querySelector('#lb-streets')).fontSize)}; });
    ok('upright: the layer bar is a third shorter than its old 54',m.bar<=39&&m.bar>=34,m.bar);
    ok('upright: its icons and words are smaller, and still readable',m.ic<=18&&m.ic>=15&&m.txt>=10&&m.txt<11,[m.ic,m.txt].join(' '));
    ok('upright: the tabs are much shorter than their old 45, with a line between each and room for a thumb across',m.tabs<=34&&m.tabs>=28&&m.lines&&m.tabW>=60,[m.tabs,m.lines,m.tabW].join(' '));
    const NP=n=>p.evaluate(n=>window.__atlasGo.nameParts(n),n);
    ok('a name in two parts: what is in brackets or after a comma goes underneath, smaller',JSON.stringify(await NP('Staten Island Light (Ambrose Channel Range Light)'))==='["Staten Island Light","Ambrose Channel Range Light"]'&&JSON.stringify(await NP('First Presbyterian Church, Cherry Valley'))==='["First Presbyterian Church","Cherry Valley"]'&&JSON.stringify(await NP('The Castle (John N. Roberts House, Castle Tea Room), 1307 Massachusetts Street'))==='["The Castle","John N. Roberts House, Castle Tea Room, 1307 Massachusetts Street"]',JSON.stringify(await NP('The Castle (John N. Roberts House, Castle Tea Room), 1307 Massachusetts Street')));
    ok('a name in one part, or with brackets in its middle, is left whole',JSON.stringify(await NP('Joliet Iron Works'))==='["Joliet Iron Works",""]'&&JSON.stringify(await NP('La Grange M-K-T (Katy) Depot'))==='["La Grange M-K-T (Katy) Depot",""]',JSON.stringify(await NP('La Grange M-K-T (Katy) Depot')));
    // A name that is a list ("A, B and C") or a railroad's name is not cut at its first comma: "Delaware" in big letters over "Lackawanna &
    // Western station" was wrong (found November 28, 2026). The cut moves to after the list, and a list with nothing after it stays whole.
    { const J=async n=>JSON.stringify(await NP(n));
      ok('a name that begins with a list is cut after the list, not inside it',await J('Delaware, Lackawanna & Western station, Binghamton')==='["Delaware, Lackawanna & Western station","Binghamton"]'&&await J('Chicago, Burlington & Quincy Railroad Freight Depot, Atchison, Kansas')==='["Chicago, Burlington & Quincy Railroad Freight Depot","Atchison, Kansas"]'&&await J('Old Champlain Canal locks 16, 17 and 18, Fort Ann')==='["Old Champlain Canal locks 16, 17 and 18","Fort Ann"]'&&await J('Cluett, Peabody bleachery, Peebles Island')==='["Cluett, Peabody bleachery","Peebles Island"]',await J('Delaware, Lackawanna & Western station, Binghamton')+' '+await J('Cluett, Peabody bleachery, Peebles Island'));
      ok('a name that is only a list stays whole',await J('Water, Wall and Pine Street lenticular truss bridges')==='["Water, Wall and Pine Street lenticular truss bridges",""]'&&await J('Mary, Queen of the World Cathedral')==='["Mary, Queen of the World Cathedral",""]'&&await J('U.S. Post Office, Courthouse, and Custom House')==='["U.S. Post Office, Courthouse, and Custom House",""]'&&await J('Odd Fellows\' Home for Orphans, Indigent and Aged')==='["Odd Fellows\' Home for Orphans, Indigent and Aged",""]',await J('Water, Wall and Pine Street lenticular truss bridges')+' '+await J('U.S. Post Office, Courthouse, and Custom House'));
      ok('a street corner, "now …" or "the …" after the comma is still the second part',await J('Gem Theater, 18th and Vine, Kansas City')==='["Gem Theater","18th and Vine, Kansas City"]'&&await J('U.S. Post Office and City Hall, Broadway and Church Street')==='["U.S. Post Office and City Hall","Broadway and Church Street"]'&&await J('Ladysmith Carnegie Library, now Carnegie Hall Bed and Breakfast')==='["Ladysmith Carnegie Library","now Carnegie Hall Bed and Breakfast"]'&&await J('Gilboa, under the Schoharie Reservoir')==='["Gilboa","under the Schoharie Reservoir"]'&&await J('Galena: Main Street and the old town')==='["Galena","Main Street and the old town"]',await J('Gem Theater, 18th and Vine, Kansas City')+' '+await J('U.S. Post Office and City Hall, Broadway and Church Street')); }
    ok('upright: Compare, More, Random and Me are always in reach, in that order, and there is no Full button',m.fix.join()==='lb-cmp,lb-opt,lb-rand,lb-loc'&&!m.inScroll,m.fix.join()); }
  // The compare divider pushed to the right edge: its right-hand label used to stick out past the screen, which made the page itself
  // wider than the phone. In the Android app the whole page could then be dragged about by the layer bar, with blank beside and below it.
  await p.evaluate(()=>{ document.getElementById('lb-cmp').click(); }); await p.waitForTimeout(500);
  { const g=await p.$('#swipe .grip'), r=await g.boundingBox(); await p.mouse.move(r.x+18,r.y+18); await p.mouse.down(); await p.mouse.move(388,r.y+18,{steps:5}); await p.mouse.up(); await p.waitForTimeout(300); }
  const wide=await p.evaluate(()=>{ window.scrollTo(200,200); const s=document.scrollingElement; return {w:s.scrollWidth,h:s.scrollHeight,iw:innerWidth,ih:innerHeight,x:scrollX,y:scrollY,grip:document.querySelector('#swipe .grip').getBoundingClientRect().left}; });
  ok('upright, compare divider at the right edge: the page is still exactly the size of the screen and cannot be scrolled',wide.grip>300&&wide.iw===390&&wide.ih===844&&wide.w<=390&&wide.h<=844&&wide.x===0&&wide.y===0,JSON.stringify(wide));
  await p.evaluate(()=>{ window.scrollTo(0,0); document.getElementById('lb-cmp').click(); }); await p.waitForTimeout(300);
  // ---- upright: the layer bar is the edge between map and list, and drags up and down (the owner, November 23, 2026: "I always want
  // to be able to see a little bit of the bottom": more map, with the first entry of the list still showing)
  const geom=()=>p.evaluate(()=>{ const r=q=>document.querySelector(q).getBoundingClientRect(), st=r('#stage'), sd=r('#side'), v=r('.view:not([hidden])'), ms=window.__atlasMap.getSize(); return {stage:Math.round(st.height),sideTop:Math.round(sd.top),view:Math.round(v.height),map:ms.y,ih:innerHeight}; });
  const dragBar=async(dx,dy)=>{ const bb=await (await p.$('#lb-opt')).boundingBox(); const x=bb.x+bb.width/2, y=bb.y+bb.height/2; dy=Math.max(3-y,Math.min(841-y,dy)); await p.mouse.move(x,y); await p.mouse.down(); await p.mouse.move(x+dx/2,y+dy/2,{steps:4}); await p.mouse.move(x+dx,y+dy,{steps:4}); await p.mouse.up(); await p.waitForTimeout(350); };
  const g0=await geom();
  await dragBar(0,150); const g1=await geom();
  ok('upright: dragging the layer bar down gives the map that much more room',Math.abs(g1.stage-g0.stage-150)<=3&&Math.abs(g1.sideTop-g0.sideTop-150)<=3,[g0.stage,g1.stage].join(' -> '));
  ok('upright: the map itself is redrawn at the new size',Math.abs(g1.map-g0.map-150)<=3,[g0.map,g1.map].join(' -> '));
  ok('upright: letting go on a button after a drag does not press it',await p.evaluate(()=>document.querySelector('#sheet').hidden));
  await dragBar(0,900); const g2=await geom();
  ok('upright: dragged to the bottom, the tabs and the first entry of the list still show',g2.view>=150&&g2.view<=200&&g2.stage>g1.stage,JSON.stringify(g2));
  await dragBar(0,-900); const g3=await geom();
  ok('upright: dragged to the top, the map keeps a usable strip',g3.stage>=220&&g3.stage<=240,JSON.stringify(g3));
  await dragBar(-120,6); const g4=await geom();
  ok('upright: a sideways drag (scrolling the bar) changes nothing',g4.stage===g3.stage,[g3.stage,g4.stage].join(' '));
  await dragBar(0,200); const g5=await geom(); await p.waitForTimeout(400);
  await p.reload(); await p.waitForFunction(()=>window.__atlasMap); await p.waitForTimeout(600); const g6=await geom();
  ok('upright: the map opens at the size it was left at',Math.abs(g6.stage-g5.stage)<=2,[g5.stage,g6.stage].join(' '));
  // the map itself has to know: it used to go on believing the size it was made at, so a place flown to sat off-centre (found November 28, 2026)
  ok('upright: reopened at that size, the map knows its own height',Math.abs(g6.map-(g6.stage-await p.evaluate(()=>document.querySelector('#lbar').getBoundingClientRect().height)))<=3,JSON.stringify(g6));
  await p.evaluate(()=>document.getElementById('lb-opt').click()); await p.waitForTimeout(400);
  ok('upright: a plain tap on the bar still works',await p.evaluate(()=>!!document.querySelector('#lb-opt')&&[...document.querySelectorAll('button')].some(b=>b.textContent.trim()==='Done'&&b.offsetParent!==null)));
  await p.evaluate(()=>{ const d=[...document.querySelectorAll('button')].find(b=>b.textContent.trim()==='Done'&&b.offsetParent!==null); d&&d.click(); }); await p.waitForTimeout(300);
  // ---- the tabs are a handle too (the owner, November 28, 2026: with the bar slimmer, "make the whole bar, including like trip and log
  // and stuff, you should be able to grab there as well")
  { const dragTab=async dy=>{ const bb=await (await p.$('#tab-trip')).boundingBox(); const x=bb.x+bb.width/2, y=bb.y+bb.height/2; await p.mouse.move(x,y); await p.mouse.down(); await p.mouse.move(x,y+dy/2,{steps:4}); await p.mouse.move(x,y+dy,{steps:4}); await p.mouse.up(); await p.waitForTimeout(450); };
    const h0=await geom(); await dragTab(120); const h1=await geom();
    ok('upright: dragging down by a tab gives the map that much more room',Math.abs(h1.stage-h0.stage-120)<=3&&Math.abs(h1.map-h0.map-120)<=3,JSON.stringify([h0,h1]));
    ok('upright: letting go on a tab after a drag does not open that tab',await p.evaluate(()=>document.querySelector('.tabs [aria-selected=true]').id==='tab-list'&&document.querySelector('#v-trip').hidden));
    await dragTab(-120); const h2=await geom(); ok('upright: and dragged back up by a tab, it is as it was',Math.abs(h2.stage-h0.stage)<=3,[h0.stage,h2.stage].join(' '));
    await p.waitForTimeout(450); await p.evaluate(()=>document.querySelector('#tab-trip').click()); await p.waitForTimeout(300);
    ok('upright: a plain tap on a tab still opens it',await p.evaluate(()=>!document.querySelector('#v-trip').hidden)); await p.evaluate(()=>document.querySelector('#tab-list').click()); await p.waitForTimeout(300); }
  // ---- a place open, and the bar dragged up to read its page: the place's pin must not slide out under the bar (found November 28, 2026:
  // on the shortest map it sat on the bottom edge, behind the scale)
  { const id=await p.evaluate(()=>{ const S=window.__atlasNM.sites(); return S.find(s=>s.id==='state-education-building-albany')?'state-education-building-albany':S[40].id; });
    await p.evaluate(id=>{ location.hash='#'+id; },id); await p.waitForTimeout(1600); await dragBar(0,900); await dragBar(0,-900); await p.waitForTimeout(900);
    const at=()=>p.evaluate(id=>{ const m=window.__atlasMap, s=window.__atlasNM.sites().find(x=>x.id===id), pt=m.latLngToContainerPoint([s.lat,s.lon]), z=m.getSize(); return {x:Math.round(pt.x),y:Math.round(pt.y),w:z.x,h:z.y}; },id);
    const pin=await at();
    ok('upright, a place open and the bar dragged to the top: its pin stays in view, clear of the edges',pin.y>=45&&pin.y<=pin.h-45&&pin.x>=30&&pin.x<=pin.w-30,JSON.stringify(pin));
    await p.evaluate(()=>window.__atlasMap.panBy([0,-60],{animate:false})); const moved=await at(); await dragBar(0,60); await p.waitForTimeout(700); const kept=await at();
    ok('upright: a pin still well inside the map after a drag is left where the reader put it',Math.abs(kept.y-moved.y)<=2&&Math.abs(kept.x-moved.x)<=2,JSON.stringify([moved,kept]));
    await p.evaluate(()=>document.querySelector('#mapback').click()); await p.waitForTimeout(300); await dragBar(0,-900); await dragBar(0,200); await p.waitForTimeout(300); }
  // ---- the page itself is never zoomed (the owner, November 25, 2026: while he tapped through places the whole screen "zoomed in a hair
  // and cut off the edges", and he could not undo it). Two guards: nothing outside the map may pinch or double-tap the page bigger,
  // and if the page is magnified all the same, the Atlas draws itself inside the part of the page that shows, so nothing is cut off.
  { const z=await p.evaluate(()=>({ta:getComputedStyle(document.documentElement).touchAction,meta:document.querySelector('meta[name=viewport]').content}));
    ok('zoom: the page takes no pinch or double-tap zoom, by its touch setting and by its viewport line',/pan-x/.test(z.ta)&&/pan-y/.test(z.ta)&&!/pinch/.test(z.ta)&&/maximum-scale=1(\D|$)/.test(z.meta)&&/user-scalable=no/.test(z.meta),JSON.stringify(z));
    const cdp=await c.newCDPSession(p); const fit=()=>p.evaluate(()=>{ const v=visualViewport, r=q=>document.querySelector(q).getBoundingClientRect(), a=r('#app'), t=[...document.querySelectorAll('[role=tab]')].filter(x=>x.offsetParent!==null).map(x=>x.getBoundingClientRect());
      return {scale:+v.scale.toFixed(2),vx:Math.round(v.offsetLeft),vw:Math.round(v.width),vh:Math.round(v.height),ax:Math.round(a.left),aw:Math.round(a.width),ah:Math.round(a.height),tabL:Math.round(Math.min(...t.map(x=>x.left))),tabR:Math.round(Math.max(...t.map(x=>x.right))),map:window.__atlasMap.getSize().x}; });
    await cdp.send('Emulation.setPageScaleFactor',{pageScaleFactor:1.25}); await p.waitForTimeout(700); let f=await fit();
    ok('zoom: with that viewport line the page cannot be magnified even when told to be',f.scale===1&&f.aw===390,JSON.stringify(f));
    await cdp.detach();
    // the second guard, for a browser that magnifies anyway: the same page served without the limit in its viewport line
    const c2=await b.newContext({viewport:{width:390,height:844},deviceScaleFactor:2,hasTouch:true,isMobile:true,serviceWorkers:'block'}); const p2=await c2.newPage(); await p2.route(/index\.html/,async r=>{ const res=await r.fetch(); r.fulfill({response:res,body:(await res.text()).replace(',maximum-scale=1,user-scalable=no','')}); });
    await p2.goto(process.argv[2]||'http://localhost:8766/index.html'); await p2.waitForFunction(()=>window.__atlasMap); await p2.waitForTimeout(800); const cdp2=await c2.newCDPSession(p2);
    const fit2=()=>p2.evaluate(()=>{ const v=visualViewport, r=q=>document.querySelector(q).getBoundingClientRect(), a=r('#app'), t=[...document.querySelectorAll('[role=tab]')].filter(x=>x.offsetParent!==null).map(x=>x.getBoundingClientRect());
      return {scale:+v.scale.toFixed(2),vx:Math.round(v.offsetLeft),vw:Math.round(v.width),vh:Math.round(v.height),ax:Math.round(a.left),aw:Math.round(a.width),ah:Math.round(a.height),tabL:Math.round(Math.min(...t.map(x=>x.left))),tabR:Math.round(Math.max(...t.map(x=>x.right))),map:window.__atlasMap.getSize().x}; });
    await cdp2.send('Emulation.setPageScaleFactor',{pageScaleFactor:1.25}); await p2.waitForTimeout(700); f=await fit2();
    ok('zoom: magnified all the same, the Atlas fits the part of the page that shows: no edge is cut off',f.scale===1.25&&Math.abs(f.aw-f.vw)<=1&&Math.abs(f.ax-f.vx)<=1&&Math.abs(f.ah-f.vh)<=1&&f.tabL>=f.vx-1&&f.tabR<=f.vx+f.vw+1,JSON.stringify(f));
    ok('zoom: and the map is redrawn at that width',Math.abs(f.map-f.vw)<=1,f.map+' of '+f.vw);
    await cdp2.send('Emulation.setPageScaleFactor',{pageScaleFactor:1}); await p2.waitForTimeout(700); f=await fit2();
    ok('zoom: back at normal size the Atlas fills the screen again',f.scale===1&&f.aw===390&&f.ax===0&&f.map===390,JSON.stringify(f)); await cdp2.detach(); await c2.close(); }
  // ---- turned on its side, at the two sizes phones come in (under and over the old 820-point switch)
  for(const [W,H,name] of [[780,360,'narrow phone'],[915,412,'wide phone']]){
    await p.setViewportSize({width:W,height:H}); await p.waitForTimeout(500);
    side=await R('#side'); stage=await R('#stage'); const view=await R('.view:not([hidden])'), bar=await R('#lbar'), ls=await R('#lscroll'), ms=await mapSize();
    ok(name+': the menu is on the left and the map on the right',side&&stage&&side.l<1&&side.r<=stage.l+1&&Math.abs(stage.r-W)<1,side&&stage?[side.r,stage.l].join(' '):'missing');
    ok(name+': both run the full height',side.h>=H-1&&stage.h>=H-1,[side.h,stage.h].join(' '));
    ok(name+': the map has more than half the width and nearly all the height',ms[0]>=W*0.5&&ms[1]>=H-70,ms.join('x'));
    ok(name+': the list is tall enough to scroll with a thumb',view&&view.h>=H-80,view&&view.h);
    ok(name+': the layer bar is at the top of the map, not along the bottom edge',bar&&bar.b<=H-120&&ls.b<=H-120&&bar.l>=stage.l-1,bar&&[bar.t,bar.b].join(' '));
    ok(name+': the Full button is there',(await R('#lb-big'))!==null);
    ok(name+': Compare, More, Random, Me and Full are fixed at the right of the bar',await p.evaluate(()=>[...document.querySelectorAll('#lfix .lb')].filter(x=>x.offsetParent!==null).map(x=>x.id).join())==='lb-cmp,lb-opt,lb-rand,lb-loc,lb-big');
    ok(name+': tabs fit in the column',await p.evaluate(()=>{ const t=document.querySelector('.tabs'); return t.scrollWidth<=t.clientWidth+1; }));
    // a finger drag on the map moves the map
    const c0=await p.evaluate(()=>{ const c=window.__atlasMap.getCenter(); return [c.lat,c.lng]; });
    const mx=stage.l+stage.w/2, my=H/2; await p.mouse.move(mx,my); await p.mouse.down(); await p.mouse.move(mx-80,my+40,{steps:6}); await p.mouse.up(); await p.waitForTimeout(400);
    const c1=await p.evaluate(()=>{ const c=window.__atlasMap.getCenter(); return [c.lat,c.lng]; });
    ok(name+': dragging the map moves it',Math.abs(c0[1]-c1[1])>1e-4);
    // the list scrolls
    const sc=await p.evaluate(()=>{ const v=document.querySelector('.view:not([hidden])'); v.scrollTop=200; return v.scrollTop; });
    ok(name+': the list scrolls',sc>100,sc);
    // Map options opens over the menu and leaves the map in sight
    await p.click('#lb-opt'); await p.waitForTimeout(350); const sh=await R('#sheet');
    ok(name+': Map options opens on the left, full height, with the map still showing',sh&&sh.l<1&&sh.r<=stage.l+2&&sh.h>=H-1,sh&&[sh.l,sh.r,sh.h].join(' '));
    ok(name+': its Done button can be reached',await p.evaluate(()=>{ const r=document.querySelector('#sheet-x').getBoundingClientRect(); return r.top>=0&&r.bottom<=innerHeight&&r.width>40; }));
    await p.screenshot({path:'/tmp/land_'+W+'_options.png'});
    await p.click('#sheet-x'); await p.waitForTimeout(250);
    // Full: the map takes everything; again brings the menu back
    await p.click('#lb-big'); await p.waitForTimeout(350); stage=await R('#stage');
    ok(name+': Full gives the map the whole screen',stage.l<1&&Math.abs(stage.w-W)<1&&(await R('#side'))===null,stage.w);
    ok(name+': the map knows its new size',Math.abs((await mapSize())[0]-W)<2,(await mapSize()).join('x'));
    await p.click('#lb-big'); await p.waitForTimeout(350);
    ok(name+': Full again brings the menu back',(await R('#side'))!==null&&(await R('#stage')).l>200);
    await p.screenshot({path:'/tmp/land_'+W+'.png'});
  }
  // ---- a place page and the field log bar, on the narrow one
  await p.setViewportSize({width:780,height:360}); await p.waitForTimeout(400);
  await p.evaluate(()=>{ const v=document.querySelector('#v-list'); v.scrollTop=v.scrollHeight; }); await p.waitForTimeout(200);
  await p.evaluate(()=>{ const li=[...document.querySelectorAll('#list li')].find(n=>!n.classList.contains('empty')); (li.querySelector('button,a,[role=button]')||li).click(); }); await p.waitForTimeout(600);
  await p.screenshot({path:'/tmp/land_780_place.png'});
  ok('a place page opens in the left column',await p.evaluate(()=>{ const v=document.querySelector('#v-detail'); const r=v.getBoundingClientRect(); return !v.hidden&&r.height>=innerHeight-80&&r.right<=document.querySelector('#stage').getBoundingClientRect().left+1; }));
  const hd=await p.evaluate(()=>{ const h=document.querySelector('#v-detail .dhead'), v=document.querySelector('#v-detail'), bs=[...h.querySelectorAll('.btn')].map(b=>b.getBoundingClientRect());
    return {h:h.getBoundingClientRect().height,view:v.getBoundingClientRect().height,rows:new Set(bs.map(r=>Math.round(r.top))).size,n:bs.length,right:Math.max(...bs.map(r=>r.right)),edge:v.getBoundingClientRect().right,inside:!!h.querySelector('.dphoto,.dmeta,.sub2')}; });
  ok('the place page\'s fixed head is the name with the "..." button and the heart beside it in one row and nothing else, under a quarter of the column',hd.n===2&&hd.rows===1&&hd.right<=hd.edge&&hd.h<=hd.view/4&&!hd.inside,JSON.stringify(hd));
  { const mb=await p.evaluate(()=>{ const b=document.querySelector('#mapback'), st=document.querySelector('#stage').getBoundingClientRect(), sc=document.querySelector('.leaflet-control-scale'); if(!b||b.hidden) return null; const r=b.getBoundingClientRect(), q=sc.getBoundingClientRect(); return {in:r.left>=st.left&&r.right<=st.right&&r.bottom<=st.bottom,above:r.bottom<=q.top+1,left:r.left-st.left,trip:!!document.querySelector('#v-detail .subrow #d-trip'),zoom:[...document.querySelectorAll('#v-detail button')].some(x=>/^Zoom in$/.test(x.textContent))}; });
    ok('Back floats on the map above the scale; Add to trip is on the line under the name; there is no Zoom in button',!!mb&&mb.in&&mb.above&&mb.left<30&&mb.trip&&!mb.zoom,JSON.stringify(mb)); }
  await p.evaluate(()=>{ document.querySelector('#v-detail').scrollTop=400; }); await p.waitForTimeout(150);
  const sc=await p.evaluate(()=>{ const v=document.querySelector('#v-detail'), h=v.querySelector('.dhead'); return Math.round(v.getBoundingClientRect().bottom-h.getBoundingClientRect().bottom); });
  ok('scrolled, three quarters of the column is left to read',sc>=hd.view*0.75,sc+' px under the head of '+Math.round(hd.view));
  await p.screenshot({path:'/tmp/land_780_place_scrolled.png'});
  { const long=await p.evaluate(()=>{ const S=window.__atlasNM.sites().slice().sort((x,y)=>y.name.length-x.name.length)[0]; location.hash='#'+S.id; return S.name; }); await p.waitForTimeout(700);
    const fn=await p.evaluate(()=>{ const v=document.querySelector('#v-detail'), h=v.querySelector('.dhead h2'), d=v.querySelector('.dhead .dsub'), f=v.querySelector('.dintro .fullname'); return {cut:h.scrollHeight>h.clientHeight+2||(!!d&&d.scrollHeight>d.clientHeight+2),full:f?f.textContent:null,head:Math.round(v.querySelector('.dhead').getBoundingClientRect().height)}; });
    ok('a name too long for two lines is cut in the head and given in full just under it',fn.cut&&fn.full===long&&fn.head<=110,JSON.stringify(fn).slice(0,160));
    await p.screenshot({path:'/tmp/land_780_longname.png'});
    await p.setViewportSize({width:390,height:844}); await p.waitForTimeout(500);
    ok('upright, the name is written out in full under the head only when the head had to cut it',await p.evaluate(long=>{ const v=document.querySelector('#v-detail'), h=v.querySelector('.dhead h2'), d=v.querySelector('.dhead .dsub'), f=v.querySelector('.dintro .fullname'), cut=h.scrollHeight>h.clientHeight+2||(!!d&&d.scrollHeight>d.clientHeight+2); return cut?(!!f&&f.textContent===long):!f; },long));
    await p.setViewportSize({width:780,height:360}); await p.waitForTimeout(500);
    ok('and turned back on its side, the full name returns',await p.evaluate(()=>!!document.querySelector('#v-detail .dintro .fullname'))); }
  // the bars that float on the map sit under the layer bar, not on it
  await p.evaluate(()=>{ for(const id of ['addbar','recbar']) document.getElementById(id).hidden=false; }); await p.waitForTimeout(200);
  const bb=await R('#lbar'), ab=await R('#addbar'), rb=await R('#recbar');
  ok('the add-a-place and field-log bars sit below the layer bar and clear of each other',ab.t>=bb.b&&rb.t>=ab.b-1&&rb.b<=360,[bb.b,ab.t,ab.b,rb.t].join(' '));
  await p.screenshot({path:'/tmp/land_780_bars.png'});
  await p.evaluate(()=>{ for(const id of ['addbar','recbar']) document.getElementById(id).hidden=true; });
  // ---- upright again, and upright with the keyboard up (a short, wide-ish window must not flip the layout)
  await p.setViewportSize({width:390,height:844}); await p.waitForTimeout(400); side=await R('#side'); stage=await R('#stage');
  ok('upright again: the map is back above the menu',stage.b<=side.t+1&&stage.w>380&&(await mapSize())[0]>380);
  await p.setViewportSize({width:412,height:380}); await p.waitForTimeout(400); side=await R('#side'); stage=await R('#stage');
  ok('upright with the keyboard up: still map above menu',stage.b<=side.t+1&&stage.w>400,[stage.w,stage.b,side.t].join(' '));
  ok('no script errors',errs.length===0,errs.slice(0,2).join(' | '));
  await b.close(); console.log(fails.length?fails.length+' FAILED':'landscape test passed'); process.exit(fails.length?1:0);
})();
