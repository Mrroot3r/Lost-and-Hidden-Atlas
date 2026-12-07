// Pictures make pins (the owner, November 28, 2026): the pictures found in a finished field log are grouped by where they were taken, and
// each group gets a pin of the reader's own with the pictures on its page. A pin asks only for a name and what is left, reminds the reader
// to move it onto the building (it stands where the camera stood), and neighbours can be split apart and joined again.
//   node tools/pins_test.js http://localhost:8766/index.html      (serve the built site first, as for smoke.js)
// Run it after changing photoPins(), photoPinBox(), how a pin is split or joined, the "Next place" button, or the "Pins to move" filter.
// Every walk here is made up.
const { chromium } = require('playwright');
(async()=>{
  const url=process.argv[2]||'http://localhost:8766/index.html';
  const fails=[]; const ok=(name,cond,extra)=>{ console.log((cond?'ok   ':'FAIL ')+name+(extra!==undefined?'  ['+extra+']':'')); if(!cond) fails.push(name); };
  const b=await chromium.launch({proxy:{server:process.env.HTTPS_PROXY||'http://x',bypass:'localhost,127.0.0.1'}});
  const c=await b.newContext({viewport:{width:390,height:844},hasTouch:true,isMobile:true});
  const p=await c.newPage(); const errs=[]; p.on('pageerror',e=>errs.push(e.message));
  const T0=1700000000, LAT=40, LON=-75, ll=(x,y)=>[+(LAT+y/111320).toFixed(6),+(LON+x/(111320*Math.cos(LAT*Math.PI/180))).toFixed(6)];
  // a walk east along a street, 5 m every 4 s, with twenty minutes standing still at x=400 (one point a minute, a few metres of drift)
  const pts=[]; let t=T0; for(let x=0;x<400;x+=5){ pts.push([...ll(x,0),t]); t+=4; } const tStay=t; for(let k=0;k<20;k++){ t+=60; pts.push([...ll(400+(k%3)*4,(k%2)*5),t]); } t+=60; for(let x=400;x<=600;x+=5){ pts.push([...ll(x,0),t]); t+=4; }
  const tAfter=tStay+21*60;      // the first second of walking on after the long stop
  const at=x=>T0+Math.round(x/5)*4, ph=(n,tt,x,y)=>({k:'i',id:n,n:n+'.jpg',t:tt,la:ll(x,y)[0],lo:ll(x,y)[1],th:'data:image/gif;base64,R0lGODlhAQABAAAAACH5BAEKAAEALAAAAAABAAEAAAICTAEAOw=='});
  const media=[ph('a1',at(100),100,0),ph('a2',at(110),110,0),ph('b1',at(200),200,0),ph('n1',at(300),300,0),ph('s1',tStay+200,404,5),ph('s2',tStay+800,408,0),{k:'v',id:'v1',n:'v1.mp4',t:at(50),d:10,la:ll(50,0)[0],lo:ll(50,0)[1]}];
  media[3].nt=at(300);      // this one belongs to a note the walker wrote: it stays with the note
  const log=(id,extra)=>Object.assign({id:id,name:'Made-up walk '+id,site:null,t0:T0,t1:pts[pts.length-1][2],pts:pts,notes:[{t:at(300),x:'A note',la:ll(300,0)[0],lo:ll(300,0)[1]}],media:JSON.parse(JSON.stringify(media))},extra||{});
  await c.addInitScript(([logs])=>{ if(location.protocol==='about:'||sessionStorage.getItem('injP')) return; sessionStorage.setItem('injP','1'); const U=JSON.parse(localStorage.getItem('lost-hidden-atlas-v1')||'{}'); U.logs=logs; localStorage.setItem('lost-hidden-atlas-v1',JSON.stringify(U)); },[[log('logA'),log('logB',{cuts:[at(105)]}),log('logC'),log('logD',{media:[ph('d1',tStay+200,404,5),ph('d2',tAfter+20,412,0)]}),log('logE',{media:[ph('e1',at(100),100,0),ph('e2',at(116),116,0)]}),log('logF',{media:[ph('f1',at(100),100,0)]})]]);
  await p.goto(url); await p.waitForFunction(()=>window.__atlasMap&&window.__atlasTrack); await p.waitForTimeout(600);
  const mine=()=>p.evaluate(()=>window.__atlasNM.custom().filter(x=>x.from&&x.from.ph).map(x=>({id:x.id,log:x.from.log,name:x.name,st:x.st,cat:x.cat,prec:x.prec,mv:x.mv,auto:x.auto,lat:x.lat,lon:x.lon,n:(JSON.parse(localStorage.getItem('lost-hidden-atlas-v1')||'{}').logs||[]).length})));
  const photosOf=(logId)=>p.evaluate(logId=>{ const l=window.__atlasTrack.log(logId), o={}; (l.media||[]).forEach(m=>{ if(m.pp) (o[m.pp]=o[m.pp]||[]).push(m.id); }); return o; },logId);
  const made=await p.evaluate(()=>window.__atlasTrack.pins('logA')); await p.waitForTimeout(400);
  let P=await mine(), G=await photosOf('logA'); const groups=Object.values(G).map(x=>x.join('+')).sort().join(' ');
  ok('the pictures of one walk make three pins: two taken ten metres apart share one, one 100 m on has its own, and the two taken during a stay share one',made===3&&P.length===3&&groups==='a1+a2 b1 s1+s2',made+' made: '+groups);
  ok('the picture that belongs to a note, and the video, make no pin',!/n1|v1/.test(groups));
  ok('each pin is a place of the reader\'s own, standing until said otherwise, marked approximate and to be moved',P.every(x=>/^Photo spot/.test(x.name)&&x.st==='standing'&&x.prec==='area'&&x.mv===1&&x.auto===1),JSON.stringify(P[0]));
  const m=(a,b)=>Math.hypot((a[0]-b[0])*111320,(a[1]-b[1])*111320*Math.cos(LAT*Math.PI/180));
  { const sid=Object.keys(G).find(k=>G[k].join('+')==='s1+s2'), sp=P.find(x=>x.id===sid), aid=Object.keys(G).find(k=>G[k].join('+')==='a1+a2'), ap=P.find(x=>x.id===aid);
    ok('a pin stands where the first picture was taken; the stay\'s pin stands at the stay\'s dot',m([ap.lat,ap.lon],ll(100,0))<=3&&m([sp.lat,sp.lon],ll(404,2))<=12,[Math.round(m([ap.lat,ap.lon],ll(100,0))),Math.round(m([sp.lat,sp.lon],ll(404,2)))].join(' m, ')+' m'); }
  ok('looking again makes no second set',await p.evaluate(()=>window.__atlasTrack.pins('logA'))===0&&(await mine()).length===3);
  // ---- "Next place": a mark between two pictures taken side by side gives each its own pin
  await p.evaluate(()=>window.__atlasTrack.pins('logB')); const GB=Object.values(await photosOf('logB')).map(x=>x.join('+')).sort().join(' ');
  ok('a "Next place" mark between two pictures ten metres apart puts them on two pins',GB==='a1 a2 b1 s1+s2',GB);
  // ---- one picture while standing, the next a few steps on once moving again: the same place (the owner, November 29, 2026: two pictures
  //      of one house, a loop walked between them, "and they did not join")
  await p.evaluate(()=>window.__atlasTrack.pins('logD')); const GD=Object.values(await photosOf('logD')).map(x=>x.join('+')).sort().join(' ');
  ok('a picture taken standing still and the next one taken 9 m away after moving on share one pin',GD==='d1+d2',GD);
  // ---- 25 metres again (the owner, December 5, 2026: "I think we should go back to 25 meters before joining, because it's easy to move them now").
  //      It was 12 from December 1 to 5; on his Troy walk three pairs 18 to 23 m apart had shared a pin under 25 and he had left them together.
  await p.evaluate(()=>window.__atlasTrack.pins('logE')); const GE=Object.values(await photosOf('logE')).map(x=>x.join('+')).sort().join(' ');
  ok('two pictures 16 m apart along the street share a pin: pictures group within 25 m',GE==='e1+e2',GE);
  ok('and the diary gives the limit it used',(await p.evaluate(()=>window.__atlasDbg.log().filter(x=>x[1]==='pins').map(x=>x[2]))).some(x=>/e2\.jpg joins/.test(x)&&/16 m/.test(x)&&/within 25 m/.test(x)));
  // ---- a picture that sits on a pin has no dot of its own (the pin is the thing to tap); one with no pin keeps its dot,
  //      and the viewer offers to make it a pin (the owner's walk, December 1, 2026: the dot opened the viewer and the pin's card was hard to find)
  { const dots=()=>p.evaluate(()=>document.querySelectorAll('.phpin').length), view=()=>p.evaluate(()=>{ const v=document.querySelector('#mview'); return v?{pin:!!v.querySelector('#mv-pin'),mk:!!v.querySelector('#mv-mkpin')}:null; });
    await p.evaluate(()=>window.__atlasTrack.show('logA')); await p.waitForTimeout(500);
    ok('on the walk, pictures that sit on a pin have no dot of their own',(await dots())===0,String(await dots()));
    await p.evaluate(()=>window.__atlasTrack.show('logF')); await p.waitForTimeout(500);
    ok('a picture with no pin keeps its dot',(await dots())===1,String(await dots()));
    await p.evaluate(()=>window.__atlasTrack.media('logA','a1')); await p.waitForTimeout(600); let V=await view();
    ok('the viewer of a picture on a pin has a button to its pin, and none to make one',!!V&&V.pin&&!V.mk,JSON.stringify(V));
    await p.click('#mview #mv-pin'); await p.waitForTimeout(800);
    ok('"Its pin" opens the pin\'s page and puts the viewer away',(await p.evaluate(()=>!!document.querySelector('#phpin')&&!document.querySelector('#mview')))&&(await p.evaluate(()=>location.hash.slice(1)))===Object.keys(G).find(k=>G[k].join('+')==='a1+a2'),await p.evaluate(()=>location.hash));
    await p.evaluate(()=>window.__atlasTrack.media('logF','f1')); await p.waitForTimeout(600); V=await view();
    ok('the viewer of a picture with no pin offers to make one',!!V&&V.mk&&!V.pin,JSON.stringify(V));
    await p.click('#mview #mv-mkpin'); await p.waitForTimeout(900); const GF=await photosOf('logF'), PF=(await mine()).filter(x=>x.log==='logF');
    ok('"Make a pin here" gives the picture a pin where it was taken and opens its page',PF.length===1&&(GF[PF[0].id]||[]).join()==='f1'&&m([PF[0].lat,PF[0].lon],ll(100,0))<=3&&(await p.evaluate(()=>!!document.querySelector('#phpin'))),JSON.stringify([PF,GF]));
    await p.evaluate(()=>window.__atlasTrack.show('logF')); await p.waitForTimeout(500);
    ok('and its dot is gone, now that the pin stands there',(await dots())===0,String(await dots())); }
  // ---- the pin's page
  const aid=Object.keys(G).find(k=>G[k].join('+')==='a1+a2');
  await p.evaluate(id=>{ location.hash='#'+id; },aid); await p.waitForTimeout(900);
  const box=()=>p.evaluate(()=>{ const b=document.querySelector('#phpin'); if(!b) return null; return {thumbs:b.querySelectorAll('.phs .ph').length,split:b.querySelectorAll('.phsplit').length,move:!!b.querySelector('#ph-move'),here:!!b.querySelector('#ph-here'),name:!!b.querySelector('#ph-name'),st:[...b.querySelectorAll('#ph-quick [data-st]')].map(x=>x.textContent).join('|'),more:!!b.querySelector('#ph-more'),oneRow:(()=>{ const r=[...b.querySelectorAll('#ph-quick [data-st]')].map(x=>Math.round(x.getBoundingClientRect().top)); return r.length>0&&r.every(t=>Math.abs(t-r[0])<=2); })(),moreBelow:(()=>{ const q=b.querySelector('#ph-quick'), m=b.querySelector('#ph-more'); return !!q&&!!m&&!q.contains(m)&&m.getBoundingClientRect().top>=q.getBoundingClientRect().bottom-1; })(),fits:[...b.querySelectorAll('#ph-quick [data-st]')].every(x=>{ const r=x.getBoundingClientRect(); return r.left>=0&&r.right<=innerWidth; }),join:!!b.querySelector('#ph-join'),text:b.innerText.replace(/\n+/g,' ')}; });
  let B=await box(); await p.screenshot({path:'/tmp/pins_page.png'});
  ok('its page shows its two pictures, asks only for a name and Standing, Ruin, Trace or Odd find, and offers more',!!B&&B.thumbs===2&&B.name&&B.st==='Standing|Ruin|Trace|Odd find'&&B.more,JSON.stringify(B));
  ok('the four choices sit in one row on a phone, with More details on its own line under them',!!B&&B.oneRow&&B.fits&&B.moreBelow,JSON.stringify([B&&B.oneRow,B&&B.fits,B&&B.moreBelow]));
  ok('it reminds the reader that the pin is where the camera stood, with a button to move it',!!B&&B.move&&B.here&&/where you stood/.test(B.text));
  await p.fill('#ph-name','Brick mill by the creek'); await p.click('#ph-quick [data-st="ruins"]'); await p.waitForTimeout(500);
  P=await mine(); ok('a name and one tap on Ruin are saved, and the short questions go away',(P.find(x=>x.id===aid)||{}).name==='Brick mill by the creek'&&P.find(x=>x.id===aid).st==='ruins'&&!P.find(x=>x.id===aid).auto&&!(await box()).name,JSON.stringify(P.find(x=>x.id===aid)));
  // ---- split and join
  await p.click('#phpin .phsplit'); await p.waitForTimeout(600); P=await mine(); let GA=await photosOf('logA');
  ok('"Split here" between the two pictures gives the second its own pin, where it was taken',P.filter(x=>x.log==='logA').length===4&&GA[aid].join()==='a1'&&Object.values(GA).some(x=>x.join()==='a2')&&(()=>{ const id=Object.keys(GA).find(k=>GA[k].join()==='a2'), q=P.find(x=>x.id===id); return m([q.lat,q.lon],ll(110,0))<=3; })(),JSON.stringify(Object.values(GA)));
  const hand=()=>p.evaluate(()=>window.__atlasDbg.log().filter(x=>x[1]==='hand').map(x=>x[2]));
  ok('the diary says a split was made by hand: which picture, and how far it was from the pin\'s first one',(await hand()).some(x=>/^split/.test(x)&&/a2\.jpg/.test(x)&&/10 m/.test(x)),(await hand()).join(' | '));
  const a2=Object.keys(GA).find(k=>GA[k].join()==='a2'); await p.evaluate(id=>{ location.hash='#'+id; },a2); await p.waitForTimeout(800);
  ok('the new pin offers to join the pin before it',(await box()).join);
  await p.click('#ph-join'); await p.waitForTimeout(700); P=await mine(); GA=await photosOf('logA');
  ok('and a join made by hand: which pictures went to which pin, and how far apart the two were',(await hand()).some(x=>/^joined/.test(x)&&/a2\.jpg/.test(x)&&/10 m/.test(x)),(await hand()).join(' | '));
  ok('"Join with the pin before" puts the pictures back on one pin and takes the spare pin away',P.filter(x=>x.log==='logA').length===3&&GA[aid].join('+')==='a1+a2'&&!P.some(x=>x.id===a2),JSON.stringify(Object.values(GA)));
  // ---- Odd find: a statue outside a building is a curiosity, not a ruin (the owner, November 29, 2026)
  { const GB2=await photosOf('logB'), bid=Object.keys(GB2).find(k=>GB2[k].join()==='b1');
    await p.evaluate(id=>{ location.hash='#'+id; },bid); await p.waitForTimeout(800);
    await p.fill('#ph-name','Stone lion by the steps'); await p.click('#ph-quick [data-st="curio"]'); await p.waitForTimeout(500);
    const od=(await mine()).find(x=>x.id===bid)||{};
    ok('Odd find on a picture pin files it under curiosities, standing, with its name, and the short questions go away',od.cat==='curio'&&od.st==='standing'&&od.name==='Stone lion by the steps'&&!od.auto&&!(await box()).name,JSON.stringify(od)); }
  // ---- the reminder and the filter
  const count=()=>p.evaluate(()=>parseInt(document.querySelector('#count').textContent,10));
  // ---- a switch in Map options hides the photo spots nobody has named yet
  { await p.evaluate(()=>{ const x=document.querySelector('#mapback'); if(x&&!x.hidden) x.click(); }); await p.waitForTimeout(400);
    const c0=await count(), un=(await mine()).filter(x=>x.auto).length, nm=(await mine()).filter(x=>!x.auto).length;
    await p.click('#lb-opt'); await p.waitForTimeout(300);
    ok('Map options has "Hide unnamed photo spots" once there are photo spots',await p.evaluate(()=>!!document.querySelector('#sheet-b #spots-off')&&!document.querySelector('#sheet-b #spots-off').checked));
    await p.evaluate(()=>document.querySelector('#sheet-b #spots-off').click()); await p.waitForTimeout(500); const c1=await count();
    ok('switched on, the unnamed photo spots leave the map and the list; the named ones stay',un>=5&&nm>=2&&c0-c1===un,JSON.stringify([c0,c1,un,nm]));
    await p.evaluate(()=>window.__atlasTrack.show('logE')); await p.waitForTimeout(500);
    ok('a picture whose pin is hidden gets its dot back, so it can still be found on the walk',(await p.evaluate(()=>document.querySelectorAll('.phpin').length))===2);
    await p.evaluate(()=>document.querySelector('#sheet-b #spots-off').click()); await p.waitForTimeout(500);
    ok('switched off, they are back',(await count())===c0,String(await count()));
    await p.evaluate(()=>{ const x=document.querySelector('#sheet-x')||document.querySelector('#sheet .x'); if(x) x.click(); else window.__atlasMap.fire('click'); }); await p.waitForTimeout(300); }
  await p.evaluate(()=>{ const x=document.querySelector('#mapback'); if(x&&!x.hidden) x.click(); }); await p.waitForTimeout(300); await p.click('#filt-btn'); await p.waitForTimeout(300);
  await p.evaluate(()=>{ const c=[...document.querySelectorAll('#fbody .chip, #fbody button')].find(x=>x.textContent.trim()==='Pins to move'); c&&c.click(); }); await p.waitForTimeout(500);
  const n0=await count(); ok('"Pins to move" in Filters lists the pins still standing where the camera stood',n0===(await mine()).length&&n0>=7,n0+' of '+(await mine()).length);
  await p.evaluate(id=>{ location.hash='#'+id; },aid); await p.waitForTimeout(700); await p.click('#ph-here'); await p.waitForTimeout(500);
  await p.evaluate(()=>{ const x=document.querySelector('#mapback'); if(x&&!x.hidden) x.click(); }); await p.waitForTimeout(400);
  ok('"It is right here" ends the reminder: the pin is exact and leaves that list',(await count())===n0-1&&(await mine()).find(x=>x.id===aid).prec==='exact',String(await count()));
  // ---- "Been here" is an offer, never automatic (the owner, December 1, 2026): pictures taken by a place that is on the Atlas
  { const PID='joliet-iron-works', st=()=>p.evaluate(id=>(JSON.parse(localStorage.getItem('lost-hidden-atlas-v1')).status||{})[id]||'',PID);
    const J=await p.evaluate(id=>{ const s=window.__atlasNM.sites().find(x=>x.id===id), l=window.__atlasTrack.log('logE'); l.media[0].la=s.lat+0.00018; l.media[0].lo=s.lon; l.media[1].la=s.lat+0.0090; l.media[1].lo=s.lon; return window.__atlasTrack.been('logE'); },PID);
    ok('a picture taken 20 m from a place on the Atlas is noticed; one a kilometre off is not',J.length===1&&J[0].id===PID&&J[0].n===1,JSON.stringify(J));
    ok('nothing is marked by itself',(await st())==='');
    await p.evaluate(id=>{ location.hash='#'+id; },PID); await p.waitForTimeout(900);
    const off=await p.evaluate(()=>{ const o=document.querySelector('#v-detail #been-offer'); return o?{t:o.textContent,btn:!!o.querySelector('#been-yes')}:null; });
    ok('the place\'s page offers it: how many pictures, which walk, and one button',!!off&&off.btn&&/1 picture/.test(off.t)&&/Made-up walk logE/.test(off.t),JSON.stringify(off));
    await p.click('#tab-log'); await p.waitForTimeout(500);
    await p.evaluate(()=>window.__atlasTrack.open('logE')); await p.waitForTimeout(300);      // the Log tab shows one walk open at a time
    ok('the walk\'s card in the Log tab offers it too',await p.evaluate(id=>!!document.querySelector('#v-log .beenrow[data-id="'+id+'"] .been-yes'),PID));
    await p.evaluate(id=>window.atlasOpen(id),PID); await p.waitForTimeout(900); await p.click('#been-yes'); await p.waitForTimeout(500);
    ok('one tap marks it Visited, and the offer goes away',(await st())==='visited'&&!(await p.evaluate(()=>document.querySelector('#v-detail #been-offer'))),await st());
    ok('a place already visited is not offered again on the walk',(await p.evaluate(()=>window.__atlasTrack.been('logE'))).length===0);
    // a walk that only passed the place counts too, on the place's page (the owner, December 5, 2026: "A walk that passes close should count"):
    // his walk went 25 m from a pin, the nearest picture was 150 m off, and the offer named a walk three weeks old
    { const P2='old-albany-academy', o2=await p.evaluate(async id=>{ const s=window.__atlasNM.sites().find(x=>x.id===id), l=window.__atlasTrack.log('logE'), m=1/111320;
        l.media.forEach(x=>{ x.la=s.lat+0.02; x.lo=s.lon; }); l.pts=[]; for(let i=-40;i<=40;i++) l.pts.push([+(s.lat+30*m).toFixed(6),+(s.lon+i*5*m).toFixed(6),l.t0+i+40]);
        window.atlasOpen(id); await new Promise(r=>setTimeout(r,900)); const o=document.querySelector('#v-detail #been-offer'); return o?o.textContent:null; },P2);
      ok('a walk that passed 30 m from a place, with no picture near, is offered on its page: the walk, its day, how close',!!o2&&/passed about/.test(o2)&&/Made-up walk logE/.test(o2)&&/(January|February|March|April|May|June|July|August|September|October|November|December) \d/.test(o2)&&/\b(100 ft|30 m)\b/.test(o2),String(o2));
      ok('but the walk\'s own card lists only places with a picture, so a walk through a town stays short',(await p.evaluate(()=>window.__atlasTrack.been('logE'))).length===0); }
    // with the walk on the map, the places it passed that are not marked Visited are ringed, so nobody has to open each to find out
    // (the owner, December 5, 2026: "highlight the pins that you've been near ... I had to actually tap on it to check")
    { const P2='old-albany-academy', see=()=>p.evaluate(async()=>{ window.__atlasTrack.show('logE',true); await new Promise(r=>setTimeout(r,700)); return {passed:window.__atlasTrack.passed('logE'),rings:document.querySelectorAll('path.beenring').length}; });
      const r0=await see();
      ok('a place a filter hides gets no ring: rings go only round pins that are on the map ("Pins to move" is on here)',r0.passed.length===0&&r0.rings===0,JSON.stringify(r0));
      await p.evaluate(()=>{ const x=document.querySelector('#mapback'); if(x&&!x.hidden) x.click(); }); await p.waitForTimeout(300); await p.click('#filt-btn'); await p.waitForTimeout(300);
      await p.evaluate(()=>{ const c=[...document.querySelectorAll('#fbody .chip, #fbody button')].find(x=>x.textContent.trim()==='Pins to move'); c&&c.click(); }); await p.waitForTimeout(500);
      await p.evaluate(()=>{ const x=document.querySelector('#mapback'); if(x&&!x.hidden) x.click(); }); await p.waitForTimeout(300);
      const r1=await see();
      ok('a walk shown on the map rings the places it passed that are not marked Visited',r1.passed.includes(P2)&&r1.rings>=1&&r1.rings===r1.passed.length,JSON.stringify(r1));
      ok('the walk\'s card says how many, in one line',await p.evaluate(n=>{ document.querySelector('#tab-log').click(); window.__atlasTrack.open('logE'); const x=[...document.querySelectorAll('#v-log .beenpass')].map(e=>e.textContent).join(' | '); return new RegExp('\\b'+n+' places? passed').test(x)&&/ringed/.test(x); },r1.passed.length));
      await p.evaluate(async id=>{ window.atlasOpen(id); await new Promise(r=>setTimeout(r,800)); document.querySelector('#v-detail #been-yes').click(); await new Promise(r=>setTimeout(r,700)); },P2);
      const r2=await p.evaluate(()=>({passed:window.__atlasTrack.passed('logE'),rings:document.querySelectorAll('path.beenring').length}));
      ok('marking one Visited takes its ring away at once',!r2.passed.includes(P2)&&r2.rings===r1.rings-1,JSON.stringify(r2));
      ok('and the diary says how many were ringed',(await p.evaluate(()=>window.__atlasDbg.log().filter(x=>x[1]==='been').map(x=>x[2]))).some(x=>/Made-up walk logE/.test(x)&&/ringed/.test(x)));
      await p.evaluate(()=>window.__atlasTrack.hide&&window.__atlasTrack.hide()); }
    await p.evaluate(()=>{ const x=document.querySelector('#mapback'); if(x&&!x.hidden) x.click(); }); await p.waitForTimeout(300); }
  // ---- switched off in Settings, a walk's pictures make no pins
  await p.evaluate(()=>window.__atlasSet('photoPins',false)); const off=await p.evaluate(()=>window.__atlasTrack.pins('logC'));
  ok('with "Pictures taken on a walk make pins" off, none are made',off===0&&!(await mine()).some(x=>x.log==='logC'),String(off));
  // ---- beside a place the Atlas got from a reader's tip (the owner's walk, December 6, 2026: "It wouldn't make a pin"). He was near
  //      such a place. A reader's own pin steps aside for one within 80 m, so that the pin a tip came from does not sit on top of
  //      the public place it became; but that hid every pin he made there that evening, new ones included. The viewer could not find a
  //      photo's hidden pin, offered "Make a pin here" again, and each tap made one more pin nobody could see: five went with the walk.
  //      A pin made after the tip cannot be the pin the tip came from: it is shown. The made-up walks here stand beside a real tip place.
  { const tip=await p.evaluate(()=>{ const T=window.__atlasNM.sites().filter(x=>x.tip&&!x.mine).sort((a,b)=>a.tip<b.tip?-1:1)[0]; return {id:T.id,lat:T.lat,lon:T.lon,tip:T.tip}; });
    const c2=await b.newContext({viewport:{width:390,height:844},hasTouch:true,isMobile:true}), q=await c2.newPage(); q.on('pageerror',e=>errs.push(e.message));
    const at2=(x,y)=>[+(tip.lat+y/111320).toFixed(6),+(tip.lon+x/(111320*Math.cos(tip.lat*Math.PI/180))).toFixed(6)], gif='data:image/gif;base64,R0lGODlhAQABAAAAACH5BAEKAAEALAAAAAABAAEAAAICTAEAOw==';
    const T1=Math.round(Date.now()/1000)-3600, tpts=[]; for(let i=0;i<30;i++) tpts.push([...at2(20+i*2,30),T1+i*4]);
    const pic=(n,tt,x,y,pp)=>Object.assign({k:'i',id:n,n:n+'.jpg',t:tt,la:at2(x,y)[0],lo:at2(x,y)[1],th:gif},pp?{pp:pp}:{});
    const oldId='my-'+(Date.parse(tip.tip)-5*86400000).toString(36);      // a pin made five days before the tip: the one the tip came from
    const logs=[{id:'logT',name:'Made-up walk by a tip place',site:null,t0:T1,t1:T1+120,pts:tpts,notes:[],media:[pic('t1',T1+20,30,30),pic('t2',T1+60,44,30)]},
                {id:'logO',name:'Made-up walk, weeks ago',site:null,t0:T1-9000,t1:T1-8880,pts:tpts.map(z=>[z[0],z[1],z[2]-9000]),notes:[],media:[pic('o1',T1-8980,10,15,oldId)]}];
    const old={id:oldId,mine:true,auto:0,mv:0,name:'The spot I sent in',name2:'',town:'',years:'',reg:'',cat:'landmark',st:'standing',prec:'exact',acc:'view',eff:'walk',conf:'lead',lat:at2(10,15)[0],lon:at2(10,15)[1],tags:[],story:'',look:'',hook:'',accn:'',links:[],now:false,from:{log:'logO',ph:1}};
    await c2.addInitScript(([logs,old])=>{ if(location.protocol==='about:'||sessionStorage.getItem('injT')) return; sessionStorage.setItem('injT','1'); const U=JSON.parse(localStorage.getItem('lost-hidden-atlas-v1')||'{}'); U.logs=logs; U.custom=[old]; localStorage.setItem('lost-hidden-atlas-v1',JSON.stringify(U)); },[logs,old]);
    await q.goto(url); await q.waitForFunction(()=>window.__atlasMap&&window.__atlasTrack&&window.__atlasNM.sites().length>100); await q.waitForTimeout(500);
    const state=()=>q.evaluate(()=>{ const C=window.__atlasNM.custom(), S=window.__atlasNM.sites(); return {made:C.filter(x=>x.from&&x.from.log==='logT').map(x=>x.id), shown:C.filter(x=>S.some(y=>y.id===x.id)).map(x=>x.id), all:C.length}; });
    const view2=()=>q.evaluate(()=>{ const v=document.querySelector('#mview'); return v?{pin:!!v.querySelector('#mv-pin'),mk:!!v.querySelector('#mv-mkpin'),twin:!!v.querySelector('#mv-twin'),says:(v.querySelector('#mv-twin')||{}).textContent||''}:null; });
    const made2=await q.evaluate(()=>window.__atlasTrack.pins('logT')); await q.waitForTimeout(400); let st=await state();
    ok('pictures taken 30 m from a place the Atlas got from a tip still make a pin, and the pin is shown',made2===1&&st.made.length===1&&st.shown.includes(st.made[0]),JSON.stringify([made2,st]));
    ok('the pin the tip came from, made before the tip, still steps aside',!st.shown.includes(oldId)&&st.all===2,JSON.stringify(st));
    await q.evaluate(()=>window.__atlasTrack.media('logT','t2')); await q.waitForTimeout(600); let V2=await view2();
    ok('the viewer of a picture on that pin goes to its pin, and does not offer to make another',!!V2&&V2.pin&&!V2.mk,JSON.stringify(V2));
    await q.evaluate(()=>window.__atlasTrack.media('logO','o1')); await q.waitForTimeout(600); V2=await view2();
    ok('a picture whose pin has stepped aside says the Atlas has the place, and does not offer to make another pin',!!V2&&V2.twin&&!V2.mk&&!V2.pin&&/Atlas has/.test(V2.says),JSON.stringify(V2));
    if(V2&&V2.twin){ await q.click('#mview #mv-twin'); await q.waitForTimeout(800); }
    ok('that button opens the public place',(await q.evaluate(()=>location.hash.slice(1)))===tip.id&&!(await q.evaluate(()=>!!document.querySelector('#mview'))),await q.evaluate(()=>location.hash));
    st=await state();
    ok('and through all of it no pin was made that cannot be seen',st.all===2&&st.shown.length===1,JSON.stringify(st));
    await c2.close(); }
  ok('no script errors',errs.length===0,errs.join(' | '));
  await b.close();
  if(fails.length){ console.log('\n'+fails.length+' FAILED'); process.exit(1); } console.log('\npins test passed');
})();
