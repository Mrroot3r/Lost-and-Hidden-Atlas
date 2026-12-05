// A steadier track: a finished field log is drawn tidied. A tangle of points in one small area (a visit indoors) becomes one dot with
// the time spent, a jump out and back is left out, and real walking and driving are left alone. The saved points are never changed.
//   node tools/track_test.js http://localhost:8766/index.html      (serve the built site first, as for smoke.js)
// Run it after changing cleanTrack(), tidyOf(), ptsOf(), mPos(), how showLog() draws a stay, or the "Show tracks as recorded" setting.
// Every track here is made up, round a made-up spot: no real walk is kept in the repository.
const { chromium } = require('playwright');
(async()=>{
  const url=process.argv[2]||'http://localhost:8766/index.html';
  const fails=[]; const ok=(name,cond,extra)=>{ console.log((cond?'ok   ':'FAIL ')+name+(extra!==undefined?'  ['+extra+']':'')); if(!cond) fails.push(name); };
  const b=await chromium.launch({proxy:{server:process.env.HTTPS_PROXY||'http://x',bypass:'localhost,127.0.0.1'}});
  const c=await b.newContext({viewport:{width:390,height:844},hasTouch:true,isMobile:true});
  const p=await c.newPage(); const errs=[]; p.on('pageerror',e=>errs.push(e.message));
  await p.goto(url); await p.waitForFunction(()=>window.__atlasMap); await p.waitForTimeout(600);
  // ---- the made-up walk: 300 m along a street at walking pace, 50 minutes "indoors" (few points, drifting up to 70 m, one jump 200 m
  // out and back), then 300 m on. Metres are laid on a flat grid round 40 N, 75 W.
  const T0=1700000000, LAT=40, LON=-75, ll=(x,y,t)=>[+(LAT+y/111320).toFixed(5),+(LON+x/(111320*Math.cos(LAT*Math.PI/180))).toFixed(5),t];
  let seed=7; const rnd=()=>{ seed=(seed*1103515245+12345)%2147483648; return seed/2147483648; };
  const walk=[]; let t=T0; for(let x=-300;x<0;x+=5){ walk.push(ll(x,0,t)); t+=4; }
  const tIn=t; let nIn=0;
  for(let k=0;k<40;k++){ t+=30+Math.floor(rnd()*110); walk.push(ll(-35+rnd()*70,-30+rnd()*60,t)); nIn++;
    if(k===12){ for(let q=1;q<=5;q++){ t+=2; walk.push(ll(10,-40*q,t)); nIn++; } for(let q=4;q>=1;q--){ t+=2; walk.push(ll(14,-40*q,t)); nIn++; } } }      // the jump: 200 m south in 10 s, and back
  t+=200; const tOut=t; for(let x=0;x<=300;x+=5){ walk.push(ll(x,0,t)); t+=4; }
  const R=await p.evaluate(P=>{ const r=window.__atlasTrack.clean(P); return {n:r.pts.length,stays:r.stays,cut:r.cut,pts:r.pts}; },walk);
  const m=(a,b)=>Math.hypot((a[0]-b[0])*111320,(a[1]-b[1])*111320*Math.cos(LAT*Math.PI/180)), len=Q=>Q.reduce((s,q,i)=>i?s+m(Q[i-1],q):0,0);
  ok('the indoor tangle is one stay',R.stays.length===1,JSON.stringify(R.stays));
  if(R.stays.length===1){ const s=R.stays[0];
    ok('the stay runs from arriving to leaving, give or take a few minutes',Math.abs(s.t0-tIn)<=300&&Math.abs(s.t1-tOut)<=120,[s.t0-tIn,s.t1-tOut].join(' '));
    ok('its dot is where the time was spent, within 30 m of the middle of the drift',m([s.la,s.lo],[LAT,LON])<=30,Math.round(m([s.la,s.lo],[LAT,LON]))+' m'); }
  ok('the jump 200 m out and back is gone: nothing in the tidied track is more than 60 m off the street',R.pts.every(q=>Math.abs((q[0]-LAT)*111320)<=60),Math.round(Math.max(...R.pts.map(q=>Math.abs((q[0]-LAT)*111320))))+' m');
  ok('the walking before and after is kept point for point',R.pts.filter(q=>q[2]<tIn-20).length>=55&&R.pts.filter(q=>q[2]>tOut+20).length>=55&&Math.abs(len(R.pts)-600)<=60,Math.round(len(walk))+' m -> '+Math.round(len(R.pts))+' m');
  ok('the saved points are not touched',walk.length===60+nIn+61&&R.cut===walk.length-R.n);
  // ---- left alone: a drive, a slow look round outdoors, a short track
  const drive=[]; t=T0; for(let x=0;x<200;x+=5){ drive.push(ll(x,0,t)); t+=4; } for(let x=200;x<4200;x+=30){ drive.push(ll(x,0,t)); t+=2; } for(let x=4200;x<4400;x+=5){ drive.push(ll(x,0,t)); t+=4; }
  const Rd=await p.evaluate(P=>{ const r=window.__atlasTrack.clean(P); return [r.pts.length,r.stays.length]; },drive);
  ok('a walk, a drive and a walk: every point is kept, and no stay is made up',Rd[0]===drive.length&&Rd[1]===0,Rd.join(' ')+' of '+drive.length);
  const round=[]; t=T0; for(let k=0;k<200;k++){ const a=k/200*2*Math.PI*3; round.push(ll(60*Math.cos(a),60*Math.sin(a),t)); t+=4; }      // three times round a 120 m circle, 13 minutes
  const Rr=await p.evaluate(P=>{ const r=window.__atlasTrack.clean(P); return [r.pts.length,r.stays.length]; },round);
  ok('walking round the outside of a building at walking pace is not a stay',Rr[0]===round.length&&Rr[1]===0,Rr.join(' '));
  ok('a track of a few points is returned as it is',await p.evaluate(P=>window.__atlasTrack.clean(P).pts.length,walk.slice(0,6))===6);
  // ---- on the map: the finished log is drawn tidied, with one dot and its label; what was filmed inside sits by the dot; the setting shows it raw
  const media=[{k:'v',n:'a.mp4',t:tIn+600,d:20,la:walk[75][0],lo:walk[75][1]},{k:'v',n:'b.mp4',t:tIn+1500,d:20,la:walk[85][0],lo:walk[85][1]},{k:'i',n:'c.jpg',t:tIn+900,la:walk[80][0],lo:walk[80][1]},{k:'v',n:'d.mp4',t:T0+40,d:10,la:walk[10][0],lo:walk[10][1]},{k:'i',n:'e.jpg',t:T0+80,la:walk[20][0],lo:walk[20][1]}]; media.forEach(x=>{ x.th='data:image/gif;base64,R0lGODlhAQABAAAAACH5BAEKAAEALAAAAAABAAEAAAICTAEAOw=='; });      // a one-pixel preview each, as the phone would give, so the viewer has a picture to show
  const log={id:'logtidy',name:'Made-up walk',site:null,t0:T0,t1:walk[walk.length-1][2],pts:walk,notes:[],media:media};
  await c.addInitScript(([log])=>{ if(location.protocol==='about:'||sessionStorage.getItem('injT')) return; sessionStorage.setItem('injT','1'); const U=JSON.parse(localStorage.getItem('lost-hidden-atlas-v1')||'{}'); U.logs=[log]; localStorage.setItem('lost-hidden-atlas-v1',JSON.stringify(U)); },[log]);
  await p.goto('about:blank'); await p.goto(url); await p.waitForFunction(()=>window.__atlasMap); await p.waitForTimeout(800);
  await p.click('#tab-log'); await p.waitForTimeout(400);
  await p.evaluate(()=>{ const b=[...document.querySelectorAll('#v-log button')].find(x=>x.textContent.trim()==='Show on map'); b&&b.click(); }); await p.waitForTimeout(1200);
  const seen=()=>p.evaluate(()=>{ const m=window.__atlasMap; let line=0, far=0; m.eachLayer(l=>{ if(l.getLatLngs&&l.options&&l.options.weight===3.5){ const q=l.getLatLngs(); line=q.length; q.forEach(x=>{ far=Math.max(far,Math.abs(x.lat-40)*111320); }); } });
    const lab=document.querySelector('.staylab'), vp=[...document.querySelectorAll('.vidpin')].map(x=>{ const r=x.getBoundingClientRect(); return [Math.round(r.left),Math.round(r.top)]; }); return {line,far:Math.round(far),lab:lab?lab.textContent.split(' \u00b7 ')[0]:'',vp,sum:(document.querySelector('#v-log').innerText.match(/[\d.]+ (mi|km|ft|m)\b/)||[''])[0]}; });
  const tidy=await seen(); await p.screenshot({path:'/tmp/track_tidy.png'});
  ok('the log is drawn tidied: far fewer points than were saved, none off the street, and a dot that says how long',tidy.line>100&&tidy.line<walk.length-30&&tidy.far<=60&&/^here (\d+ min|\d+ h \d\d)$/.test(tidy.lab),JSON.stringify([tidy.line,walk.length,tidy.far,tidy.lab]));
  // ---- what was shot on the walk (the owner, November 28, 2026, looking at 17 dots and 11 badges piled round one stay: "that big grid of dots
  // is not working ... way too small ... get rid of the dots, get rid of the videos"). At a stay nothing is set out on the map: its label is one
  // button with the counts, and it opens a viewer with arrows and a swipe. Along the track a photo keeps a dot where it was taken, big enough
  // for a thumb; a video is only the orange stretch it was filmed on.
  const shot=()=>p.evaluate(()=>{ const lab=document.querySelector('.staylab span'), d=[...document.querySelectorAll('.phpin')].map(x=>{ const r=x.getBoundingClientRect(); return [Math.round(r.width),Math.round(r.height)]; }), v=document.querySelector('#mview'), nx=v&&v.querySelector('.mnav.next'), nr=nx?nx.getBoundingClientRect():null; return {pos:nr?[Math.round(nr.left),Math.round(nr.top)]:null,popup:!!document.querySelector('.leaflet-popup .mpop'),ring:document.querySelectorAll('.mhere').length,full:!!document.querySelector('#mfull'),prevOff:!!(v&&v.querySelector('.mnav.prev')&&v.querySelector('.mnav.prev').disabled),vid:document.querySelectorAll('.vidpin').length,dots:d,lab:lab?lab.textContent:'',labH:lab?Math.round(lab.getBoundingClientRect().height):0,view:v?{n:(v.querySelector('.mcount')||{}).textContent||'',title:(v.querySelector('b')||{}).textContent||'',prev:!!v.querySelector('.mnav.prev'),next:!!v.querySelector('.mnav.next'),navW:v.querySelector('.mnav.next')?Math.round(v.querySelector('.mnav.next').getBoundingClientRect().width):0}:null}; });
  let S=await shot();
  ok('no video badges on the map, and no dots for what was shot during the stay: only the photo taken out on the track has a dot, a thumb wide',S.vid===0&&S.dots.length===1&&S.dots[0][0]>=28&&S.dots[0][1]>=28,JSON.stringify([S.vid,S.dots]));
  ok('the stay\'s label says how long and how much was shot there, and is tall enough to tap',/^here 1 h 06 \u00b7 1 photo \u00b7 2 videos$/.test(S.lab)&&S.labH>=30,S.lab+' '+S.labH);
  await p.evaluate(()=>document.querySelector('.staylab span').click()); await p.waitForTimeout(700); S=await shot();
  ok('tapping the label opens the viewer at the first thing shot there, with a count and arrows a thumb wide',!!S.view&&/^2 of 5$/.test(S.view.n)===false&&/^3 of 5$/.test(S.view.n)&&S.view.prev&&S.view.next&&S.view.navW>=40,JSON.stringify(S.view));
  ok('the viewer is a card in the panel, not a bubble that follows each picture about; a ring marks where this one was shot',!!S.view&&!S.popup&&S.ring===1,JSON.stringify([S.popup,S.ring]));
  { const o=await p.evaluate(()=>{ const v=document.querySelector('#mview').getBoundingClientRect(), mp=document.querySelector('#map').getBoundingClientRect(), n=document.querySelector('#mview .mnav.next').getBoundingClientRect(), r=document.querySelector('.mhere').getBoundingClientRect(); return {clear:v.top>=mp.bottom-1||v.left>=mp.right-1||v.right<=mp.left+1||v.bottom<=mp.top+1,arrowLow:innerHeight-n.bottom,ringIn:r.top>=mp.top&&r.bottom<=mp.bottom&&r.left>=mp.left&&r.right<=mp.right}; });
    ok('the card leaves the whole map free, the ring is in sight on it, and the arrows sit at the bottom of the screen for a thumb',o.clear&&o.ringIn&&o.arrowLow<70,JSON.stringify(o)); }
  await p.evaluate(()=>document.querySelector('#mview .mnav.next').click()); await p.waitForTimeout(600); const S2=await shot();
  ok('the arrow goes to the next thing in the order it was shot',!!S2.view&&S2.view.n==='4 of 5'&&S2.view.title!==S.view.title,JSON.stringify(S2.view));
  ok('the arrows have not moved a pixel, so a thumb can stay where it is (the owner, December 5, 2026: "I had to move my finger to tap the square")',!!S.pos&&!!S2.pos&&S.pos[0]===S2.pos[0]&&S.pos[1]===S2.pos[1],JSON.stringify([S.pos,S2.pos]));
  { const r=await p.evaluate(()=>{ const e=document.querySelector('#mview .mswipe').getBoundingClientRect(); return [e.left+e.width/2,e.top+e.height/2]; }); await p.mouse.move(r[0]-20,r[1]); await p.mouse.down(); await p.mouse.move(r[0]+40,r[1],{steps:4}); await p.mouse.move(r[0]+90,r[1],{steps:4}); await p.mouse.up(); await p.waitForTimeout(600); }
  const S3=await shot(); ok('a swipe to the right goes back one',!!S3.view&&S3.view.n==='3 of 5',JSON.stringify(S3.view));
  ok('after a swipe the arrows are still where they were',!!S3.pos&&S3.pos[0]===S.pos[0]&&S3.pos[1]===S.pos[1],JSON.stringify([S.pos,S3.pos]));
  // a tap on the picture shows it over the whole screen, inside the app; the arrows there stay put too (the owner, December 1, 2026)
  { const tap=async()=>{ const r=await p.evaluate(()=>{ const e=document.querySelector('#mview .mswipe').getBoundingClientRect(); return [e.left+e.width/2,e.top+e.height/2]; }); await p.mouse.click(r[0],r[1]); await p.waitForTimeout(500); };
    const fl=()=>p.evaluate(()=>{ const f=document.querySelector('#mfull'); if(!f) return null; const r=f.getBoundingClientRect(), n=f.querySelector('.mnav.next'), q=n?n.getBoundingClientRect():null; return {w:Math.round(r.width),h:Math.round(r.height),vw:innerWidth,vh:innerHeight,n:(f.querySelector('.mcount')||{}).textContent||'',img:!!f.querySelector('img'),pos:q?[Math.round(q.left),Math.round(q.top)]:null}; });
    await tap(); let F=await fl();
    ok('a tap on the picture shows it over the whole screen',!!F&&F.w===F.vw&&F.h===F.vh&&F.img&&F.n==='3 of 5',JSON.stringify(F));
    await p.evaluate(()=>document.querySelector('#mfull .mnav.next').click()); await p.waitForTimeout(500); const F2=await fl();
    ok('its arrows go on through the walk and stay where they are',!!F2&&F2.n==='4 of 5'&&F2.pos[0]===F.pos[0]&&F2.pos[1]===F.pos[1],JSON.stringify([F,F2]));
    await p.evaluate(()=>document.querySelector('#mfull .mclose').click()); await p.waitForTimeout(400); const S3b=await shot();
    ok('closing it comes back to the card, at the picture it had got to',!S3b.full&&!!S3b.view&&S3b.view.n==='4 of 5',JSON.stringify(S3b.view)); }
  await p.evaluate(()=>{ document.querySelector('#mview .mclose').click(); }); await p.waitForTimeout(300); const Sx=await shot();
  ok('the cross puts the viewer away, and the ring with it',!Sx.view&&Sx.ring===0,JSON.stringify([!!Sx.view,Sx.ring]));
  await p.evaluate(()=>{ document.querySelector('.phpin').click(); }); await p.waitForTimeout(700); const S4=await shot();
  ok('tapping the photo\'s dot out on the track opens the same viewer at that photo',!!S4.view&&S4.view.n==='2 of 5'&&/^Photo/.test(S4.view.title),JSON.stringify(S4.view));
  await p.evaluate(()=>{ const b=[...document.querySelectorAll('#v-log button')].find(x=>x.textContent.trim()==='Photos and videos'); b&&b.click(); }); await p.waitForTimeout(700); const S5=await shot();
  ok('the log\'s card has "Photos and videos", which opens the viewer at the first of the walk',!!S5.view&&S5.view.n==='1 of 5',JSON.stringify(S5.view));
  ok('at the first one the back arrow is still there, greyed out, so nothing shifts',S5.view.prev&&S5.prevOff&&S5.pos[0]===S.pos[0]&&S5.pos[1]===S.pos[1],JSON.stringify([S5.prevOff,S5.pos,S.pos])); await p.evaluate(()=>document.querySelector('#mview .mclose').click());
  await p.evaluate(()=>window.__atlasSet('rawTrack',true)); await p.waitForTimeout(700); const raw=await seen(); await p.screenshot({path:'/tmp/track_raw.png'});
  ok('"Show tracks as recorded" draws every saved point, the jump included, and no dot',raw.line===walk.length&&raw.far>=190&&raw.lab==='',JSON.stringify([raw.line,raw.far,raw.lab]));
  ok('the distance in the summary is the tidied one, shorter than the raw',tidy.sum!==''&&raw.sum!==''&&parseFloat(tidy.sum)<parseFloat(raw.sum),tidy.sum+' vs '+raw.sum);
  await p.evaluate(()=>window.__atlasSet('rawTrack',false)); await p.waitForTimeout(500); const again=await seen();
  ok('switched back, it is tidied again',again.line===tidy.line&&again.lab===tidy.lab,JSON.stringify([again.line,again.lab]));
  ok('no script errors',errs.length===0,errs.join(' | '));
  await b.close();
  if(fails.length){ console.log('\n'+fails.length+' FAILED'); process.exit(1); } console.log('\ntrack test passed');
})();
