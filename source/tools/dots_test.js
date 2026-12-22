// Pins as one picture (the owner, December 21, 2026: "there are a lot of dots now"; "if we could get the performance to a place where at the
// 50 mile zoom that it actually ran properly, that would be amazing"). With the switch "Pins as one picture" on, the place pins are not
// elements on the page, one each, but are all drawn on one canvas that moves and stretches with the map; a tap is matched to the pin under
// it. The chosen place and the favourites keep pins of their own. The numbered discs and the heat stand in only from the 100-mile view out.
//   node tools/dots_test.js http://localhost:8766/index.html      (serve the built site first, as for smoke.js)
// Run it after changing syncMarkers(), dotsPaint(), dotAt(), pinDraw(), clusterPlan() or how a tap on the map is handled.
const { chromium } = require('playwright');
(async()=>{
  const url=process.argv[2]||'http://localhost:8766/index.html';
  const fails=[]; const ok=(name,cond,extra)=>{ console.log((cond?'ok   ':'FAIL ')+name+(extra!==undefined?'  ['+String(extra).slice(0,300)+']':'')); if(!cond) fails.push(name); };
  const b=await chromium.launch({proxy:{server:process.env.HTTPS_PROXY||'http://x',bypass:'localhost,127.0.0.1'}});
  const ALB=[42.65,-73.75];
  const open=async(opts,init)=>{ const c=await b.newContext(opts); const p=await c.newPage(); p._errs=[]; p.on('pageerror',e=>p._errs.push(e.message));
    if(init) await c.addInitScript(init[0],init[1]);
    await p.goto(url); await p.waitForFunction(()=>window.__atlasMap&&window.__atlasNM); await p.waitForTimeout(700); return p; };
  const view=async(p,z,ll)=>{ await p.evaluate(([a,o,z])=>window.__atlasMap.setView([a,o],z,{animate:false}),[(ll||ALB)[0],(ll||ALB)[1],z]); await p.waitForTimeout(450); };
  const pref=async(p,k,v)=>{ await p.evaluate(([k,v])=>window.__atlasNM.setPref(k,v),[k,v]); await p.waitForTimeout(350); };
  // what is on the page: the pin elements, the discs, the picture, and what the picture says it drew
  const state=p=>p.evaluate(()=>{ const m=window.__atlasMap, r=m.getContainer().getBoundingClientRect(), d=window.__atlasDots?window.__atlasDots():null;
    const inView=e=>{ const q=e.getBoundingClientRect(), x=q.left+q.width/2, y=q.top+q.height/2; return x>=r.left&&x<=r.right&&y>=r.top&&y<=r.bottom; };
    const pins=[...document.querySelectorAll('.leaflet-marker-pane .pinwrap')].filter(e=>e.querySelector('.pin'));
    return {pins:pins.length, pinsIn:pins.filter(inView).length, discs:document.querySelectorAll('.leaflet-marker-pane .clus').length, cv:document.querySelectorAll('canvas.pindots').length,
      discsP:d&&d.discs?d.discs.length:null, tiny:d?d.tiny:null, n:d?d.n:null, nIn:d?d.pts.filter(q=>q[1]>=0&&q[1]<=r.width&&q[2]>=0&&q[2]<=r.height).length:null, covers:d?d.covers:null, z:m.getZoom(), sel:decodeURIComponent(location.hash.replace(/^#/,''))}; });
  // wait until the pins have stopped being added (the old way adds them a lot a frame)
  const settle=async p=>{ let last=-1; for(let i=0;i<40;i++){ const s=await state(p); const n=s.pins+(s.n||0); if(n===last) return s; last=n; await p.waitForTimeout(250); } return state(p); };
  const PH={viewport:{width:390,height:844},hasTouch:true,isMobile:true};

  // ---- the switch is off unless turned on, and off the map is as it was
  let p=await open(PH); await view(p,7); let s=await settle(p);
  ok('unless switched on, there is no picture of pins and the 50-mile view shows the numbered discs',s.cv===0&&s.n===null&&s.discs>0,JSON.stringify(s));
  await pref(p,'cluster',false); await view(p,9); const old9=await settle(p);
  ok('(the old way, discs off, at the 10-mile view: every place in view is an element of its own)',old9.pinsIn>100&&old9.cv===0,JSON.stringify(old9));

  // ---- on: one picture, the same places
  await pref(p,'dots',true); let on9=await settle(p);
  ok('switched on, the pins are one picture and no longer hundreds of elements',on9.cv===1&&on9.pins<=3&&on9.n>100,JSON.stringify(on9));
  ok('the picture holds the same places in view as the old way showed',on9.nIn+on9.pinsIn===old9.pinsIn,old9.pinsIn+' before, '+on9.nIn+' drawn + '+on9.pinsIn+' of their own');
  ok('the picture reaches past every edge of the view, so a drag shows pins',on9.covers===true);
  // a pin's own pixels: a place far from its neighbours is painted where it stands (closer in, where the pins stand apart)
  await view(p,11); await settle(p);
  const lone=await p.evaluate(()=>{ const d=window.__atlasDots(), m=window.__atlasMap, r=m.getContainer().getBoundingClientRect(), P=d.pts.filter(q=>q[1]>30&&q[1]<r.width-30&&q[2]>30&&q[2]<r.height-30);
    const far=P.filter(a=>P.every(b=>a===b||Math.hypot(a[1]-b[1],a[2]-b[2])>30)&&d.pts.every(b=>a===b||Math.hypot(a[1]-b[1],a[2]-b[2])>30)); const q=far[0]; if(!q) return null;
    const S=window.__atlasNM.sites().find(x=>x.id===q[0]); return {id:q[0],x:q[1],y:q[2],name:S.name,alpha:d.alphaAt(q[1],q[2]),off:d.alphaAt(q[1]+15,q[2]+15),left:r.left,top:r.top}; });
  ok('a pin is painted where its place stands, and the ground beside it is clear',!!lone&&lone.alpha>200&&lone.off===0,JSON.stringify(lone));

  // ---- a tap on a painted pin opens its place; the chosen place gets a pin of its own
  if(lone){ await p.touchscreen.tap(lone.left+lone.x,lone.top+lone.y); await p.waitForTimeout(700); s=await state(p);
    ok('a tap on a painted pin opens that place',s.sel===lone.id,s.sel+' for '+lone.id);
    const chosen=await p.evaluate(id=>({own:document.querySelectorAll('.leaflet-marker-pane .pin.sel').length,drawn:window.__atlasDots().pts.some(q=>q[0]===id)}),lone.id);
    ok('the chosen place has a pin of its own, with its ring, and is not painted a second time',chosen.own===1&&!chosen.drawn,JSON.stringify(chosen));
    await p.evaluate(()=>window.__atlasDotsTest.shut()); await p.waitForTimeout(400);
    // a tap on open ground opens nothing
    const empty=await p.evaluate(()=>{ const d=window.__atlasDots(), r=window.__atlasMap.getContainer().getBoundingClientRect(); for(let y=30;y<r.height-30;y+=12) for(let x=30;x<r.width-30;x+=12) if(d.pts.every(q=>Math.hypot(q[1]-x,q[2]-y)>40)) return {x:r.left+x,y:r.top+y}; return null; });
    ok('(there is open ground in the view to tap)',!!empty);
    if(empty){ const before=(await state(p)).sel; await p.touchscreen.tap(empty.x,empty.y); await p.waitForTimeout(500); ok('a tap on open ground opens nothing',(await state(p)).sel===before,JSON.stringify(empty)); } }

  // ---- the map moves: the picture is made again for the new ground
  const nw0=await p.evaluate(()=>window.__atlasDots().nw.join());
  await p.evaluate(()=>window.__atlasMap.panBy([330,200],{animate:false})); await p.waitForTimeout(500); s=await settle(p);
  const nw1=await p.evaluate(()=>window.__atlasDots().nw.join());
  ok('after a drag the picture is made again round the new view',nw1!==nw0&&s.covers===true&&s.cv===1,nw0+' -> '+nw1);

  // ---- a drag longer than the picture's margin: it is made again under the finger, before the map comes to rest
  await p.waitForTimeout(350);
  const far=await p.evaluate(()=>{ const m=window.__atlasMap, a=window.__atlasDots().nw.join(); m._rawPanBy(L.point(700,0)); const off=window.__atlasDots().covers; m.fire('move'); const d=window.__atlasDots(), o={off:off,moved:d.nw.join()!==a,covers:d.covers,n:d.n}; m.fire('moveend'); o.rest=window.__atlasDots().n; return o; });
  ok('dragged a long way without letting go, the picture is made again as the view runs off its edge, with the pins it has at rest',far.off===false&&far.moved&&far.covers===true&&far.n===far.rest,JSON.stringify(far));
  // ---- the 50-mile view: every pin, no discs, though "stand in for the pins" is on; from the 100-mile view the discs are back
  await pref(p,'cluster',true); await view(p,7); s=await settle(p);
  ok('at the 50-mile view every place is a painted pin and there are no discs',s.discs===0&&s.cv===1&&s.n>1500&&s.pins<=3,JSON.stringify(s));
  await view(p,6); s=await settle(p);
  ok('at the 100-mile view the discs stand in again, painted on the picture too: nothing on the map is an element',s.discs===0&&s.discsP>50&&s.pins<=3,JSON.stringify(s));
  const disc=await p.evaluate(()=>{ const d=window.__atlasDots(), r=window.__atlasMap.getContainer().getBoundingClientRect(), q=d.discs.filter(q=>q.x>50&&q.x<r.width-50&&q.y>50&&q.y<r.height-50).sort((a,b)=>b.n-a.n)[0];
    return q?{x:r.left+q.x,y:r.top+q.y,n:q.n,alpha:d.alphaAt(q.x,q.y),sum:d.discs.reduce((a,q)=>a+q.n,0)+d.n}:null; });
  ok('a painted disc is where its places are, and says how many',!!disc&&disc.alpha>200&&disc.n>=4,JSON.stringify(disc));
  if(disc){ await p.touchscreen.tap(disc.x,disc.y); await p.waitForTimeout(900); s=await state(p); ok('a tap on a painted disc goes closer and opens no place',s.z>6&&s.sel==='',JSON.stringify({z:s.z,sel:s.sel})); }
  await view(p,6); await settle(p);
  await pref(p,'cluster',false); s=await settle(p);
  ok('and with the discs switched off every pin is painted there too',s.discs===0&&s.discsP===0&&s.n>2500,JSON.stringify(s));

  // ---- where the bubbles start is a setting, not a number in the app (the owner, December 22, 2026: "Why don't we just make it a freaking setting?")
  await pref(p,'cluster',true); await pref(p,'dotsFrom',0); await view(p,5); s=await settle(p);
  ok('"Never": with the stand-ins switched on, every pin is painted even at the 200-mile view and there is no bubble',s.discsP===0&&s.discs===0&&s.n>3000,JSON.stringify(s));
  await pref(p,'dotsFrom',8); await view(p,8); s=await settle(p); const at8=s.discsP; await view(p,9); s=await settle(p);
  ok('"20 miles": bubbles at the 20-mile view, none at the 10-mile view',at8>10&&s.discsP===0&&s.n>100,at8+' bubbles at zoom 8, '+s.discsP+' at zoom 9');
  await pref(p,'dotsFrom',6); await view(p,6); await pref(p,'clusPx',40); s=await settle(p); const tight=s.discsP; await pref(p,'clusPx',80); s=await settle(p); const loose=s.discsP; await pref(p,'clusPx',58);
  ok('how far bubbles reach is a setting: reaching a short way makes more of them than reaching a long way',tight>loose*1.2&&loose>5,tight+' against '+loose);
  await pref(p,'cluster',false); await view(p,7); s=await settle(p); const small=s.tiny; await pref(p,'dotsTiny',100); s=await settle(p);
  ok('how small the pins get far out is a setting',small===0.7&&s.tiny===1,small+' then '+s.tiny); await pref(p,'dotsTiny',70); await pref(p,'cluster',true);
  // the three choices sit under the switch in Settings, and only while it is on
  await p.click('#lb-opt'); await p.click('#sheet-set'); await p.waitForTimeout(300);
  const rows=()=>p.evaluate(()=>['dotsFrom','clusPx','dotsTiny'].map(k=>{ const e=document.querySelector('#set-'+k); return e&&e.offsetParent?e.value+':'+[...e.options].map(o=>o.textContent).join('/').slice(0,400):''; }));
  let rw=await rows();
  ok('Settings: with the switch on, where bubbles start, how far they reach and how small pins get can be chosen',rw.every(x=>x)&&/^6:/.test(rw[0])&&/Never/.test(rw[0])&&/100 mi/.test(rw[0])&&/50 mi/.test(rw[0]),JSON.stringify(rw));
  await p.selectOption('#set-dotsFrom','0'); await p.waitForTimeout(400); await p.click('#sheet-x'); await view(p,6); s=await settle(p);
  ok('Settings: choosing "Never" there takes the bubbles off the 100-mile view',s.discsP===0&&s.n>2500,JSON.stringify(s));
  await p.click('#lb-opt'); await p.click('#sheet-set'); await p.waitForTimeout(300); await p.evaluate(()=>document.querySelector('#set-dots').click()); await p.waitForTimeout(500); rw=await rows();
  ok('Settings: with the switch off the three choices are not shown',rw.every(x=>!x),JSON.stringify(rw));
  await p.evaluate(()=>document.querySelector('#set-dots').click()); await p.waitForTimeout(500); rw=await rows(); ok('Settings: and they come back with it',rw.every(x=>x),JSON.stringify(rw));
  await p.click('#sheet-x'); await pref(p,'dotsFrom',6);
  // ---- a filter: only what passes is painted
  await pref(p,'cluster',true); await view(p,8);
  const filt=await p.evaluate(async()=>{ document.querySelector('#fg-cat .chip[data-k="worship"]').click(); await new Promise(r=>setTimeout(r,500)); const d=window.__atlasDots(), S=new Map(window.__atlasNM.sites().map(x=>[x.id,x.cat]));
    const o={n:d.n,other:d.pts.filter(q=>S.get(q[0])!=='worship').length}; document.querySelector('#fg-cat .chip[data-k="worship"]').click(); await new Promise(r=>setTimeout(r,400)); o.after=window.__atlasDots().n; return o; });
  ok('with one kind chosen only that kind is painted, and the rest come back when it is let go',filt.n>10&&filt.other===0&&filt.after>filt.n,JSON.stringify(filt));

  // ---- two fingers: the one picture stretches with the map, is made again sharp when stretched far, and has a pin for every place in
  //      view however far the pinch goes out (the frames are the ones Leaflet's own pinch handler makes, as in overlay_test.js)
  await view(p,9); await settle(p);
  const pin=await p.evaluate(async()=>{ const m=window.__atlasMap, box=m.getContainer().getBoundingClientRect(), c=m.getCenter(), z0=m.getZoom(), frame=()=>new Promise(r=>requestAnimationFrame(r));
    const S=window.__atlasNM.sites(), cvs=()=>[...m.getContainer().querySelectorAll('canvas.pindots')], stand=()=>m.getContainer().querySelectorAll('canvas.pinstand').length;
    const fits=()=>{ const st=window.__atlasDots(), cv=cvs()[0]; if(!st||!cv) return null; const r=cv.getBoundingClientRect(), w=m.latLngToContainerPoint(st.nw), k=m.getZoomScale(m.getZoom(),st.z0);
      return {dx:Math.round(Math.abs(r.left-box.left-w.x)*10)/10,dy:Math.round(Math.abs(r.top-box.top-w.y)*10)/10,dw:Math.round(Math.abs(r.width-st.w*k)*10)/10,stretch:Math.round(k*100)/100,mag:Math.round(st.mag*100)/100,
        covers:r.left<=box.left+1&&r.top<=box.top+1&&r.right>=box.right-1&&r.bottom>=box.bottom-1}; };
    // of the places in view that pass (no filter is on here), how many have paint under them on the stretched picture
    const inked=()=>{ const st=window.__atlasDots(), cv=cvs()[0], g=cv.getContext('2d'), k=cv.width/st.w, o=m.latLngToContainerPoint(st.nw), s=m.getZoomScale(m.getZoom(),st.z0), B=m.getBounds().pad(-0.04); let n=0, hit=0;
      S.forEach(x=>{ if(!B.contains([x.lat,x.lon])) return; n++; const q=m.latLngToContainerPoint([x.lat,x.lon]); if(g.getImageData(Math.round((q.x-o.x)/s*k),Math.round((q.y-o.y)/s*k),1,1).data[3]>150) hit++; }); return {n,hit}; };
    const before={cv:cvs().length,ink:inked()};
    m._stop(); m._moveStart(true,false); m._move(c,z0+0.3,{pinch:true,round:false}); await frame(); const inn={cv:cvs().length,stand:stand(),fit:fits(),ink:inked()};
    for(const d of [0.6,0.9,1.2,1.5]){ m._move(c,z0+d,{pinch:true,round:false}); await frame(); } const deep={cv:cvs().length,fit:fits(),ink:inked()};
    for(const d of [1.0,0.5,0,-0.5,-1.0,-1.6]){ m._move(c,z0+d,{pinch:true,round:false}); await frame(); } const out={cv:cvs().length,fit:fits(),ink:inked()};
    m._move(c,z0+0.2,{pinch:true,round:false}); await frame(); m._animateZoom(c,Math.round(m.getZoom()),true,true); await new Promise(r=>setTimeout(r,800));
    return {before,inn,deep,out,end:{cv:cvs().length,fit:fits(),ink:inked(),z:m.getZoom()}}; });
  const near=f=>!!f&&f.dx<=1.5&&f.dy<=1.5&&f.dw<=1.5, most=(i,share)=>!!i&&i.n>50&&i.hit>=i.n*share;
  ok('(before the pinch every place in view has paint under it)',pin.before.cv===1&&most(pin.before.ink,0.98),JSON.stringify(pin.before));
  ok('pinch: the one picture stretches with the map, and no second picture is made to stand in',pin.inn.cv===1&&pin.inn.stand===0&&near(pin.inn.fit)&&pin.inn.fit.stretch>1.1&&most(pin.inn.ink,0.98),JSON.stringify(pin.inn));
  ok('pinch: stretched far it is made again, sharp, with the pins as large as they had grown',pin.deep.cv===1&&near(pin.deep.fit)&&pin.deep.fit.stretch<=1.45&&pin.deep.fit.mag>1.5&&most(pin.deep.ink,0.98),JSON.stringify(pin.deep));
  ok('pinch: pinched out a long way it still covers the map and has a pin for each place in view',pin.out.cv===1&&near(pin.out.fit)&&pin.out.fit.covers===true&&most(pin.out.ink,0.97),JSON.stringify(pin.out));
  ok('pinch: when the fingers lift it is made again at the size it began',pin.end.cv===1&&pin.end.fit.mag===1&&pin.end.fit.stretch===1&&most(pin.end.ink,0.98),JSON.stringify(pin.end));
  // ---- the map flies to a place (a tap in the list, "locate me"): the picture goes with it all the way, not only at the end
  await view(p,9); await settle(p);
  const fly=await p.evaluate(async()=>{ const m=window.__atlasMap, box=m.getContainer().getBoundingClientRect(), c=m.getCenter();
    const fit=()=>{ const st=window.__atlasDots(), cv=m.getContainer().querySelector('canvas.pindots'), r=cv.getBoundingClientRect(), w=m.latLngToContainerPoint(st.nw), k=m.getZoomScale(m.getZoom(),st.z0); return {dx:Math.round(Math.abs(r.left-box.left-w.x)),dy:Math.round(Math.abs(r.top-box.top-w.y)),dw:Math.round(Math.abs(r.width-st.w*k)),z:Math.round(m.getZoom()*100)/100}; };
    m.flyTo([c.lat+0.05,c.lng+0.08],10.4,{duration:1.2}); const mid=[]; for(let i=0;i<5;i++){ await new Promise(r=>setTimeout(r,180)); mid.push(fit()); } await new Promise(r=>setTimeout(r,900)); const d=window.__atlasDots(); return {mid,end:Object.assign(fit(),{mag:d.mag,covers:d.covers})}; });
  ok('in flight the picture is where the map is at every look, and at the end it is made again',fly.mid.every(f=>f.dx<=2&&f.dy<=2&&f.dw<=2)&&fly.mid.some(f=>f.z>9.05&&f.z<10.35)&&fly.end.mag===1&&fly.end.covers===true,JSON.stringify(fly));
  // ---- a double tap on a pin goes to street level, as it did
  await view(p,9); await settle(p);
  const two=await p.evaluate(()=>{ const d=window.__atlasDots(), r=window.__atlasMap.getContainer().getBoundingClientRect(); const q=d.pts.find(q=>q[1]>40&&q[1]<r.width-40&&q[2]>40&&q[2]<r.height-40); return q?{x:r.left+q[1],y:r.top+q[2]}:null; });
  ok('(there is a painted pin in the view to double-tap)',!!two);
  if(two){ await p.mouse.dblclick(two.x,two.y); await p.waitForTimeout(900); ok('a double tap on a painted pin goes to street level',(await state(p)).z>=17,(await state(p)).z); }
  ok('no error on the page',p._errs.length===0,p._errs.join(' | ')); await p.context().close();

  // ---- a favourite keeps a pin of its own (its white edge, and it stands alone among the discs)
  p=await open(PH); await view(p,9); const favId=await p.evaluate(()=>{ const m=window.__atlasMap, b=m.getBounds().pad(-0.3); const s=window.__atlasNM.sites().find(x=>b.contains([x.lat,x.lon])&&!x.mine); return s&&s.id; });
  await p.context().close();
  p=await open(PH,[([id])=>{ if(location.protocol==='about:') return; const U=JSON.parse(localStorage.getItem('lost-hidden-atlas-v1')||'{}'); U.fav=[id]; U.set=Object.assign(U.set||{},{dots:true}); localStorage.setItem('lost-hidden-atlas-v1',JSON.stringify(U)); },[favId]]);
  await view(p,9); s=await settle(p);
  const fav=await p.evaluate(id=>({own:document.querySelectorAll('.leaflet-marker-pane .pin.fav').length,drawn:window.__atlasDots().pts.some(q=>q[0]===id)}),favId);
  ok('the switch is remembered, and a favourite keeps a pin of its own',s.cv===1&&fav.own===1&&!fav.drawn,JSON.stringify(fav));
  ok('no error on the page (favourite)',p._errs.length===0,p._errs.join(' | ')); await p.context().close();

  // ---- a mouse: the name comes up over a painted pin and the pointer says it can be clicked
  p=await open({viewport:{width:1200,height:800}}); await pref(p,'dots',true); await pref(p,'cluster',false); await view(p,10); await settle(p);
  const hov=await p.evaluate(()=>{ const d=window.__atlasDots(), r=window.__atlasMap.getContainer().getBoundingClientRect(); const P=d.pts.filter(q=>q[1]>80&&q[1]<r.width-80&&q[2]>80&&q[2]<r.height-80), q=P.find(a=>d.pts.every(b=>a===b||Math.hypot(a[1]-b[1],a[2]-b[2])>30));
    return q?{x:r.left+q[1],y:r.top+q[2],name:window.__atlasNM.sites().find(x=>x.id===q[0]).name}:null; });
  if(hov){ await p.mouse.move(hov.x-40,hov.y-40); await p.mouse.move(hov.x,hov.y,{steps:4}); await p.waitForTimeout(350);
    const h=await p.evaluate(()=>({tip:[...document.querySelectorAll('.leaflet-tooltip')].map(e=>e.textContent).join('|'),cur:getComputedStyle(window.__atlasMap.getContainer()).cursor}));
    ok('under a mouse a painted pin shows its name and a hand',h.tip.includes(hov.name)&&h.cur==='pointer',JSON.stringify(h)+' for '+hov.name);
    await p.mouse.move(5,300); await p.mouse.move(8,300); await p.waitForTimeout(300);
    const h2=await p.evaluate(()=>({tip:document.querySelectorAll('.leaflet-tooltip').length,cur:getComputedStyle(window.__atlasMap.getContainer()).cursor}));
    ok('and both go when the mouse moves off it',h2.tip===0&&h2.cur!=='pointer',JSON.stringify(h2)); }
  else ok('(no pin stood far enough from its neighbours to hover over)',false);
  ok('no error on the page (mouse)',p._errs.length===0,p._errs.join(' | '));
  await p.context().close();
  // ---- a large screen: the picture stays a size a browser will hold (half a view of margin on a 2560 by 1440 screen with sharp pixels was 59 million pixels)
  p=await open({viewport:{width:2560,height:1440},deviceScaleFactor:2}); await pref(p,'dots',true); await pref(p,'cluster',false); await view(p,9); await settle(p);
  const big=await p.evaluate(()=>{ const cv=document.querySelector('canvas.pindots'), d=window.__atlasDots(); return {px:cv.width*cv.height,covers:d.covers,n:d.n}; });
  ok('on a large screen the picture is no more than 12 million pixels and still covers the view',big.px<=12.1e6&&big.covers===true&&big.n>100,JSON.stringify(big));
  ok('no error on the page (large screen)',p._errs.length===0,p._errs.join(' | '));
  await b.close();
  console.log(fails.length?fails.length+' FAILED':'dots test passed'); process.exit(fails.length?1:0);
})();
