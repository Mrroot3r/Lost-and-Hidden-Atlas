// The map flies a long way in (a tap in the list from far out, "locate me"), or two fingers zoom a long way in: the one picture of
// the pins goes with it, and its pins are never drawn more than a little larger than they are at rest.
// The owner, December 26, 2026: "I tapped the New York State Capitol while zoomed in somewhere else. And when it zoomed all the way
// down to the highest level, like it was filled the screen with icons, froze. I tried to zoom back out, and then it crashed."
// What had happened: while the map changes zoom the picture is made again every half step, with its pins as much larger as the map
// has grown since it last rested, so they grow evenly under the fingers. There was no end to that. A flight from the 20-mile view to
// street level is five steps: pins 32 times their size, and the scraps they are stamped from (one for each look of pin) 3,072
// pixels a side, 1.4 GB of them made in under a second. From the 50-mile view it was 256 times. A phone froze and the app was shut.
// Now the pins of a picture are drawn at most twice their resting size, however far the map has gone. How far is a choice in
// Settings, in the fold of pins and bubbles (pinGrow: not at all, by half, twice, three times), and no stored value can lift it past three.
//   node tools/flight_test.js http://localhost:8766/index.html      (serve the built site first, as for smoke.js)
// Run it after changing pinsPicture(), dotsPaint(), pinchFrame() or pinGrow().
const { chromium } = require('playwright');
(async()=>{
  const url=process.argv[2]||'http://localhost:8766/index.html';
  const fails=[]; const ok=(name,cond,extra)=>{ console.log((cond?'ok   ':'FAIL ')+name+(extra!==undefined?'  ['+String(extra).slice(0,300)+']':'')); if(!cond) fails.push(name); };
  const b=await chromium.launch({proxy:{server:process.env.HTTPS_PROXY||'http://x',bypass:'localhost,127.0.0.1'}});
  const errs=[];
  const c=await b.newContext({viewport:{width:384,height:777},deviceScaleFactor:3,hasTouch:true,isMobile:true}), p=await c.newPage(); p.on('pageerror',e=>errs.push(e.message));
  // every canvas the page makes is kept in a list, so the scraps the picture is stamped from can be measured: they are never put on the page
  await p.addInitScript(()=>{ const mk=document.createElement.bind(document); window.__cv=[]; document.createElement=function(t,o){ const e=mk(t,o); if(String(t).toLowerCase()==='canvas') window.__cv.push(e); return e; }; });
  await p.goto(url); await p.waitForFunction(()=>window.__atlasMap&&window.__atlasGo&&window.__atlasNM&&window.__atlasDots); await p.waitForTimeout(900);
  const view=async(la,lo,z)=>{ await p.evaluate(a=>window.__atlasMap.setView([a[0],a[1]],a[2],{animate:false}),[la,lo,z]); await p.waitForTimeout(1200); };
  // from now until stop(): at every frame, how much larger than at rest the picture's pins are drawn and how far the map has really grown
  const watch=()=>p.evaluate(()=>{ const W=window.__watch={from:window.__cv.length,grow:0,mag:0,off:0,stop:false};
    const tick=()=>{ const d=window.__atlasDots(), m=window.__atlasMap; if(d){ W.grow=Math.max(W.grow,d.grow===undefined?d.mag:d.grow); W.mag=Math.max(W.mag,d.mag);
        const cv=m.getContainer().querySelector('canvas.pindots'); if(cv){ const r=cv.getBoundingClientRect(), box=m.getContainer().getBoundingClientRect(), w=m.latLngToContainerPoint(d.nw); W.off=Math.max(W.off,Math.abs(r.left-box.left-w.x),Math.abs(r.top-box.top-w.y)); } }
      if(!W.stop) requestAnimationFrame(tick); }; requestAnimationFrame(tick); });
  const stop=()=>p.evaluate(()=>{ const W=window.__watch; W.stop=true; let side=0, bytes=0, n=0; for(let i=W.from;i<window.__cv.length;i++){ const e=window.__cv[i]; if(e.isConnected||e.className) continue; n++; side=Math.max(side,e.width,e.height); bytes+=e.width*e.height*4; }
    const d=window.__atlasDots(), m=window.__atlasMap, ce=m.getCenter(); return {grow:Math.round(W.grow*100)/100,mag:Math.round(W.mag*10)/10,off:Math.round(W.off),scraps:n,side:side,mb:Math.round(bytes/1048576),z:m.getZoom(),at:[+ce.lat.toFixed(3),+ce.lng.toFixed(3)],rest:{mag:d.mag,grow:d.grow,z0:d.z0,n:d.n},max:d.growMax}; });
  const CAP=[42.65255,-73.75732], DORSET=[43.2545,-73.0995];

  // ---- 1. as the owner did it: far out, find the Capitol in the list and tap it ----
  await view(42.9,-73.6,7);
  // Before a word is typed the places' write-ups are fetched (window.__atlasNM.all()): they come in behind a search since January 2027, and the
  // list and the map grow as they do, so a count read while they were still coming did not match what was drawn a moment later.
  await p.evaluate(()=>window.__atlasNM.all()); await p.fill('#q','New York State Capitol'); await p.waitForTimeout(700); await watch();
  const hit=await p.evaluate(()=>{ const bt=document.querySelector('button.item[data-id="new-york-state-capitol"]'); if(bt) bt.click(); return !!bt; }); await p.waitForTimeout(3200);
  let s=await stop();
  ok('(the tap in the list flew the map from the 50-mile view to the Capitol at street level)',hit&&s.z===15&&Math.abs(s.at[0]-CAP[0])<0.01&&Math.abs(s.at[1]-CAP[1])<0.01&&s.mag>50,JSON.stringify([hit,s.z,s.at,s.mag]));
  ok('on the way the pins are never drawn more than a little larger than at rest',s.max>=1.5&&s.max<=3&&s.grow<=s.max+0.01,'largest '+s.grow+' times, the limit '+s.max+'; the map grew '+s.mag+' times');
  ok('and no scrap the picture is stamped from is larger than a few pins across',s.scraps>0&&s.side<=400,s.side+' pixels a side, '+s.scraps+' scraps');
  ok('at rest the picture is made again, true to the map, with the pins at their own size',s.rest.mag===1&&s.rest.grow===1&&s.rest.z0===15,JSON.stringify(s.rest));
  // the place's page is shut and the search emptied (the box is out of sight while a page is open)
  await p.evaluate(()=>{ if(window.__atlasDotsTest) window.__atlasDotsTest.shut(); const q=document.querySelector('#q'); q.value=''; q.dispatchEvent(new Event('input',{bubbles:true})); }); await p.waitForTimeout(900);

  // ---- 2. every place showing: from the 20-mile view, 75 km away, the flight a tap in the list makes ----
  await view(DORSET[0],DORSET[1],10); const showing=await p.evaluate(()=>window.__atlasDots().n);
  ok('(the search is empty again: every place near is in the picture)',showing>100,showing); await watch();
  await p.evaluate(a=>{ const m=window.__atlasMap; m.flyTo(a,Math.max(m.getZoom(),15),{duration:0.8}); },CAP); await p.waitForTimeout(3200);
  s=await stop();
  ok('(the map flew five steps in, to the Capitol)',s.z===15&&Math.abs(s.at[0]-CAP[0])<0.01&&s.mag>20,JSON.stringify([s.z,s.at,s.mag]));
  ok('with every place showing, the scraps made on the way are a few megabytes, not a gigabyte',s.scraps>0&&s.mb<=60&&s.side<=400,s.mb+' MB in '+s.scraps+' scraps, the largest '+s.side+' pixels a side');
  ok('the picture is where the map is all the way',s.off<=3,s.off+' pixels off at most');
  ok('and it comes to rest true to the map',s.rest.mag===1&&s.rest.grow===1&&s.rest.z0===15&&s.rest.n>0,JSON.stringify(s.rest));

  // ---- 3. a short zoom in: the pins still grow with the map, as they did ----
  await view(CAP[0],CAP[1],13); await watch();
  await p.evaluate(()=>{ const m=window.__atlasMap, ce=m.getCenter(); m.flyTo([ce.lat+0.002,ce.lng+0.002],14,{duration:0.7}); }); await p.waitForTimeout(2600);
  s=await stop();
  ok('one step in: the pins grow with the map on the way, and are their own size again at rest',s.z===14&&s.grow>1.3&&s.grow<=s.max+0.01&&s.rest.mag===1&&s.rest.grow===1,JSON.stringify([s.z,s.grow,s.max,s.rest]));

  // ---- 4. two fingers, a long way in (the frames are the ones Leaflet's own pinch handler makes, as in dots_test.js) ----
  await view(CAP[0],CAP[1],9); await watch();
  const fit=await p.evaluate(async()=>{ const m=window.__atlasMap, c=m.getCenter(), z0=m.getZoom(), frame=()=>new Promise(r=>requestAnimationFrame(r)); m._stop(); m._moveStart(true,false);
    for(let d=0.25;d<=6.01;d+=0.25){ m._move(c,z0+d,{pinch:true,round:false}); await frame(); }
    const st=window.__atlasDots(), cv=m.getContainer().querySelector('canvas.pindots'), r=cv.getBoundingClientRect(), box=m.getContainer().getBoundingClientRect(), w=m.latLngToContainerPoint(st.nw);
    const o={z:m.getZoom(),dx:Math.round(Math.abs(r.left-box.left-w.x)),dy:Math.round(Math.abs(r.top-box.top-w.y)),covers:r.left<=box.left+1&&r.top<=box.top+1&&r.right>=box.right-1&&r.bottom>=box.bottom-1,grow:st.grow,mag:Math.round(st.mag)};
    m._animateZoom(c,Math.round(m.getZoom()),true,true); await new Promise(r=>setTimeout(r,900)); return o; });
  s=await stop();
  ok('pinched six steps in, the picture still covers the map where the map is',fit.z===15&&fit.dx<=2&&fit.dy<=2&&fit.covers===true&&fit.mag>30,JSON.stringify(fit));
  ok('its pins have stopped growing, and its scraps are small',s.grow<=s.max+0.01&&s.side<=400&&s.mb<=60,'largest '+s.grow+' times; '+s.mb+' MB, the largest scrap '+s.side+' pixels a side');
  ok('when the fingers lift it is made again at the pins\u2019 own size',s.rest.mag===1&&s.rest.grow===1,JSON.stringify(s.rest));

  // ---- 5. how far the pins may grow is a choice, and it cannot be set past what a phone can hold ----
  const pref=async(k,v)=>{ await p.evaluate(([k,v])=>window.__atlasNM.setPref(k,v),[k,v]); await p.waitForTimeout(500); };
  const step=async()=>{ await view(CAP[0],CAP[1],13); await watch(); await p.evaluate(()=>{ const m=window.__atlasMap, ce=m.getCenter(); m.flyTo([ce.lat+0.002,ce.lng+0.002],15,{duration:0.7}); }); await p.waitForTimeout(2600); return stop(); };
  await pref('pinGrow',1); s=await step();
  ok('set to "not at all", the pins stay their own size while the map flies two steps in',s.z===15&&s.mag>2.5&&s.grow===1&&s.max===1,JSON.stringify([s.z,s.mag,s.grow,s.max]));
  await pref('pinGrow',3); s=await step(); const three=[s.grow,s.max,s.side];
  await pref('pinGrow',64); s=await step();
  ok('set to three times they grow that far, and a stored value past three is read as the usual twice',three[0]>2.2&&three[0]<=3.01&&three[1]===3&&three[2]<=600&&s.max===2&&s.grow<=2.01,JSON.stringify([three,[s.grow,s.max,s.side]]));
  await pref('pinGrow',2);
  await p.evaluate(()=>window.__atlasDotsTest.shut()); await p.click('#lb-opt'); await p.click('#sheet-set'); await p.waitForTimeout(500);
  const row=await p.evaluate(()=>{ const f=document.querySelector('#set-dots-more'), e=document.querySelector('#set-pinGrow'); if(f) f.open=true; return e&&f&&f.contains(e)&&e.checkVisibility()?e.value+':'+[...e.options].map(o=>o.value+'='+o.textContent).join('/'):''; });
  ok('Settings: it is in the fold of pins and bubbles, and starts at twice',/^2:1=[^/]+\/1\.5=[^/]+\/2=[^/]+\/3=[^/]+$/.test(row),row);
  ok('no script errors',errs.length===0,errs.join(' | '));
  console.log(fails.length?fails.length+' FAILED':'flight test passed'); await b.close(); process.exit(fails.length?1:0);
})();
