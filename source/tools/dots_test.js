// Pins as one picture, and the icons painted on it. (The owner, December 21, 2026: "there are a lot of dots now"; "if we could get the performance to a place where at the
// 50 mile zoom that it actually ran properly, that would be amazing"). With the switch "Pins as one picture" on, the place pins are not
// elements on the page, one each, but are all drawn on one canvas that moves and stretches with the map; a tap is matched to the pin under
// it. The chosen place and the favourites keep pins of their own. The numbered discs and the heat stand in only from the 100-mile view out.
// Since December 22, 2026 (the owner, having tried it on his phone: "The new picture way works great and performs better make it the default")
// it is how the app comes, the old way is the switch, and close in each pin is its kind's icon ("icons alone look better than badges").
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
      discsP:d&&d.discs?d.discs.length:null, tiny:d?d.tiny:null, look:d?d.look:null, n:d?d.n:null, nIn:d?d.pts.filter(q=>q[1]>=0&&q[1]<=r.width&&q[2]>=0&&q[2]<=r.height).length:null, covers:d?d.covers:null, z:m.getZoom(), sel:decodeURIComponent(location.hash.replace(/^#/,''))}; });
  // wait until the pins have stopped being added (the old way adds them a lot a frame)
  const settle=async p=>{ let last=-1; for(let i=0;i<40;i++){ const s=await state(p); const n=s.pins+(s.n||0); if(n===last) return s; last=n; await p.waitForTimeout(250); } return state(p); };
  const PH={viewport:{width:390,height:844},hasTouch:true,isMobile:true};

  // ---- the picture is how the app comes, with the owner's choices as its starting values; the old way is the switch
  let p=await open(PH); await view(p,7); let s=await settle(p);
  ok('as the app comes, the pins are one picture: no pin elements, and every place painted at the 50-mile view with no discs',s.cv===1&&s.pins<=3&&s.discs===0&&s.discsP===0&&s.n>1500,JSON.stringify(s));
  ok('its starting values are the ones the owner chose: tiny pins far out, bubbles from the 100-mile view, gathered close together, dots from the 50-mile view',s.tiny===0.55&&await p.evaluate(()=>{ const P=window.__atlasDotsTest.pref; return P('dotsFrom')===6&&P('dotsTiny')===55&&P('clusPx')===40&&P('pinLook')==='icon'&&P('iconFrom')===7&&P('iconSize')===22; }),JSON.stringify(s));
  await pref(p,'dots',false); s=await settle(p);
  ok('switched off, the old way: no picture, and the 50-mile view shows the numbered discs as elements',s.cv===0&&s.n===null&&s.discs>0,JSON.stringify(s));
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
  await pref(p,'dotsFrom',6); await view(p,6); await pref(p,'clusPx',40); s=await settle(p); const tight=s.discsP; await pref(p,'clusPx',80); s=await settle(p); const loose=s.discsP; await pref(p,'clusPx',40);
  ok('how far bubbles reach is a setting: reaching a short way makes more of them than reaching a long way',tight>loose*1.2&&loose>5,tight+' against '+loose);
  await pref(p,'cluster',false); await view(p,7); await pref(p,'dotsTiny',70); s=await settle(p); const small=s.tiny; await pref(p,'dotsTiny',100); s=await settle(p);
  ok('how small the pins get far out is a setting',small===0.7&&s.tiny===1,small+' then '+s.tiny); await pref(p,'dotsTiny',55); await pref(p,'cluster',true);
  // the choices sit in a fold under the switch in Settings (six of them: Settings stays short), and only while the switch is on
  await p.click('#lb-opt'); await p.click('#sheet-set'); await p.waitForTimeout(300);
  const KEYS=['dotsFrom','clusPx','dotsTiny','pinLook','iconFrom','iconSize'];
  const rows=()=>p.evaluate(K=>K.map(k=>{ const e=document.querySelector('#set-'+k); return e&&e.checkVisibility()?e.value+':'+[...e.options].map(o=>o.textContent).join('/').slice(0,400):''; }),KEYS);
  let rw=await rows();
  ok('Settings: the choices are folded away until asked for',rw.every(x=>!x)&&await p.evaluate(()=>!!document.querySelector('#set-dots-more summary')),JSON.stringify(rw));
  await p.click('#set-dots-more summary'); await p.waitForTimeout(250); rw=await rows();
  ok('Settings: opened, there are six: where bubbles start, how far they reach, how small pins get, icons or stars, where icons give way to dots, how large icons are',rw.every(x=>x)&&/^6:/.test(rw[0])&&/Never/.test(rw[0])&&/100 mi/.test(rw[0])&&/^icon:/.test(rw[3])&&/Stars/.test(rw[3])&&/^7:/.test(rw[4])&&/3 mi/.test(rw[4])&&/50 mi/.test(rw[4])&&/100 mi/.test(rw[4])&&/^22:/.test(rw[5]),JSON.stringify(rw));
  await p.selectOption('#set-dotsFrom','0'); await p.waitForTimeout(400); await p.click('#sheet-x'); await view(p,6); s=await settle(p);
  ok('Settings: choosing "Never" there takes the bubbles off the 100-mile view',s.discsP===0&&s.n>2500,JSON.stringify(s));
  await p.click('#lb-opt'); await p.click('#sheet-set'); await p.waitForTimeout(300); await p.evaluate(()=>document.querySelector('#set-dots').click()); await p.waitForTimeout(500);
  ok('Settings: with the switch off the fold is not shown',await p.evaluate(()=>{ const e=document.querySelector('#set-dots-more'); return !e||!e.offsetParent; }));
  await p.evaluate(()=>document.querySelector('#set-dots').click()); await p.waitForTimeout(500); ok('Settings: and it comes back with it',await p.evaluate(()=>!!document.querySelector('#set-dots-more').offsetParent));
  await p.click('#sheet-x'); await pref(p,'dotsFrom',6);
  // ---- icons: close in each pin is its kind's icon, farther out a plain dot, and where one gives way to the other is a setting
  const TOWN=[42.6525,-73.757];
  // how much of the picture is painted round a place that stands apart: [width, height, painted pixels] in screen pixels
  const lonePin=()=>p.evaluate(()=>{ const d=window.__atlasDots(), r=window.__atlasMap.getContainer().getBoundingClientRect(), S=new Map(window.__atlasNM.sites().map(x=>[x.id,x]));
    const P=d.pts.filter(q=>q[1]>30&&q[1]<r.width-30&&q[2]>30&&q[2]<r.height-30&&!S.get(q[0]).mine&&S.get(q[0]).eff!=='hike'&&d.pts.every(b=>q===b||Math.hypot(q[1]-b[1],q[2]-b[2])>36)).map(q=>({id:q[0],cat:S.get(q[0]).cat,st:S.get(q[0]).st,box:d.inkBox(q[1],q[2],17)}));
    return {look:d.look,pins:P}; });
  await view(p,15,TOWN); await settle(p); let lp=await lonePin();
  const wide=q=>Math.max(q.box[0],q.box[1]);
  ok('close in, the pins are icons: larger than a dot, and places of different kinds have different shapes',lp.look==='icon'&&lp.pins.length>=3&&lp.pins.every(q=>wide(q)>=17&&wide(q)<=32)&&new Set(lp.pins.map(q=>q.cat+':'+q.box.join())).size>=Math.min(3,new Set(lp.pins.map(q=>q.cat)).size),JSON.stringify(lp).slice(0,300));
  const iconArea=lp.pins.reduce((a,q)=>a+q.box[2],0)/Math.max(1,lp.pins.length);
  await pref(p,'iconSize',26); const large=await lonePin(); await pref(p,'iconSize',18); const sml=await lonePin(); await pref(p,'iconSize',22);
  const avg=o=>o.pins.reduce((a,q)=>a+wide(q),0)/Math.max(1,o.pins.length);
  ok('how large the icons are is a setting',avg(large)>avg(lp)+1.5&&avg(sml)<avg(lp)-1.5,[avg(sml),avg(lp),avg(large)].map(x=>Math.round(x*10)/10).join(' < '));
  // (the owner, December 22, 2026, with the icons on his phone: the dots "should really start at like 50 miles. Because most of the stuff has been pretty viewable")
  await view(p,7,TOWN); s=await settle(p); const far7=s.look; await view(p,8,TOWN); s=await settle(p);
  ok('from the 50-mile view out the pins are plain dots, and icons from the 20-mile view in',far7==='dot'&&s.look==='icon',far7+' at zoom 7, '+s.look+' at zoom 8');
  await pref(p,'iconFrom',11); await view(p,11,[42.8,-74.05]); await settle(p); lp=await lonePin();      /* dots brought in to the 3-mile view, where pins stand apart enough to measure one */
  ok('a dot is small and round, whatever the kind',lp.look==='dot'&&lp.pins.length>=3&&lp.pins.every(q=>wide(q)<=15&&Math.abs(q.box[0]-q.box[1])<=2),JSON.stringify(lp).slice(0,300));
  await view(p,10,[42.8,-74.05]); await pref(p,'iconFrom',0); s=await settle(p); const never=s.look; await pref(p,'iconFrom',9); s=await settle(p); const at10=s.look; await view(p,9,[42.8,-74.05]); s=await settle(p); const at9=s.look; await pref(p,'iconFrom',7);
  ok('where icons give way to dots is a setting: "Never" keeps icons at every distance, "10 miles" keeps them to the 5-mile view',never==='icon'&&at10==='icon'&&at9==='dot',[never,at10,at9].join());
  await view(p,15,TOWN); await pref(p,'pinLook','star'); s=await settle(p); const stars=s.look; await pref(p,'pinLook','icon'); s=await settle(p);
  ok('"Stars and dots" brings back the pins as they were, on the same picture',stars==='star'&&s.look==='icon'&&s.cv===1,stars+' then '+s.look);
  // what is left of the place shows in the icon: solid, half filled, in outline (the star, the round pin and the ring said this before)
  const st3=await p.evaluate(()=>{ const D=window.__atlasGo.pinDraw, I=window.__atlasGo.pinIcon, out={};
    for(const cat of ['inst','canal']){ const n=document.createElement('canvas').getContext('2d'); n.fillStyle=/--ci:([^;]+);/.exec(I({id:'no-such-place',cat:cat,st:'standing'}).options.html)[1]; const ink=n.fillStyle, C=[1,3,5].map(i=>parseInt(ink.slice(i,i+2),16));
      for(const st of ['standing','ruins','traces','gone']){ const c=document.createElement('canvas'); c.width=c.height=48; const g=c.getContext('2d'); D(g,{id:'no-such-place',cat:cat,st:st},24,24,false,'#fff','#00f','icon',22);
        const im=g.getImageData(0,0,48,48).data; let top=0, low=0; for(let y=0;y<48;y++) for(let x=0;x<48;x++){ const i=(y*48+x)*4; if(im[i+3]>200&&Math.abs(im[i]-C[0])+Math.abs(im[i+1]-C[1])+Math.abs(im[i+2]-C[2])<70){ if(y<24) top++; else low++; } }
        out[cat+' '+st]=[top,low]; } }
    return out; });
  // [colour in the upper half, colour in the lower half]: a ruin has far less above than a standing place and as much below; a filled icon with nothing left has little in either
  const halfOf=(m,c,line)=>{ const s=m[c+' standing'], r=m[c+' ruins'], g=m[c+' gone']; return s[0]>20&&s[0]>r[0]*1.3&&r[1]>=s[1]*0.85&&(line||r[1]>g[1]*1.3)&&(!m[c+' traces']||m[c+' traces'].join()===r.join()); }, half=(c,line)=>halfOf(st3,c,line);
  ok('an icon is solid for a place still standing, and for ruins or traces only its lower half is',half('inst'),JSON.stringify(st3));
  ok('an icon drawn as a line does the same: its upper half is faint for ruins or traces',half('canal',true),JSON.stringify(st3));
  ok('where nothing is left the icon is in outline: less of its colour than a ruin has, top and bottom',st3['inst gone'][1]<st3['inst ruins'][1]/1.3&&st3['inst gone'][0]<st3['inst standing'][0]/1.3&&st3['inst gone'][0]>8,JSON.stringify(st3));
  // the chosen place has a pin of its own: it is the icon too, with its ring
  const one=await p.evaluate(()=>{ const d=window.__atlasDots(), r=window.__atlasMap.getContainer().getBoundingClientRect(), q=d.pts.find(q=>q[1]>40&&q[1]<r.width-40&&q[2]>40&&q[2]<r.height-40&&d.pts.every(b=>q===b||Math.hypot(q[1]-b[1],q[2]-b[2])>30)); return q?{id:q[0],x:r.left+q[1],y:r.top+q[2]}:null; });
  if(one){ await p.touchscreen.tap(one.x,one.y); await p.waitForTimeout(700);
    const own=await p.evaluate(()=>{ const e=document.querySelector('.leaflet-marker-pane svg.pin.ic.sel'); return e?{paths:e.querySelectorAll('path').length,w:Math.round(e.getBoundingClientRect().width)}:null; });
    ok('the chosen place keeps a pin of its own, and it is its icon',(await state(p)).sel===one.id&&!!own&&own.paths>=2&&own.w>=20,JSON.stringify(own));
    // the ring round the chosen place (the owner, December 23, 2026: among a crowd of one icon, LiDAR finds seen from far out, he could not tell which one he had tapped).
    // A circle well clear of the icon, centred on it, the only one on the map, taking no taps; it keeps its size when the icons are drawn small from far out.
    const ringOf=()=>p.evaluate(()=>{ const e=document.querySelector('.leaflet-marker-pane svg.pin.ic.sel'), r=e&&e.parentNode.querySelector('.selring'); if(!r) return null; const a=e.getBoundingClientRect(), b=r.getBoundingClientRect(), cs=getComputedStyle(r);
      return {w:Math.round(b.width),h:Math.round(b.height),icon:Math.round(a.width),dx:Math.round((b.left+b.width/2)-(a.left+a.width/2)),dy:Math.round((b.top+b.height/2)-(a.top+a.height/2)),round:cs.borderTopLeftRadius,taps:cs.pointerEvents,line:parseFloat(cs.borderTopWidth),n:document.querySelectorAll('.leaflet-marker-pane .selring').length}; });
    const ring=await ringOf();
    ok('the chosen place has a ring round it: a circle well clear of its icon, centred on it, the only one on the map, and it takes no taps',!!ring&&ring.n===1&&ring.w===ring.h&&ring.w>=ring.icon+14&&Math.abs(ring.dx)<=1&&Math.abs(ring.dy)<=1&&ring.round==='50%'&&ring.taps==='none'&&ring.line>=2.5,JSON.stringify(ring));
    const wasFar=await p.evaluate(()=>{ const c=window.__atlasMap.getContainer(), f=c.classList.contains('zfar'); c.classList.add('zfar'); return f; }); await p.waitForTimeout(80); const ringFar=await ringOf();
    await p.evaluate(f=>{ if(!f) window.__atlasMap.getContainer().classList.remove('zfar'); },wasFar);
    ok('from far out, where the icon is drawn small, the ring is as large as before',!!ring&&!!ringFar&&ringFar.w===ring.w&&ringFar.icon<=ring.icon,JSON.stringify({near:ring,far:ringFar}));
    // painted, as it is for the length of a pinch (pinDraw), the chosen place has the same ring: a whole circle in the accent colour, well outside the icon
    const cring=await p.evaluate(id=>{ const cv=document.createElement('canvas'); cv.width=cv.height=96; const g=cv.getContext('2d'); g.translate(48,48);
      window.__atlasGo.pinDraw(g,{id:id,cat:'lidar',st:'ruins'},0,0,false,'#ffffff','#ff00ff','icon',22);
      const d=g.getImageData(0,0,96,96).data, hit=r=>{ let n=0; for(let a=0;a<360;a+=10){ const x=Math.round(48+r*Math.cos(a*Math.PI/180)), y=Math.round(48+r*Math.sin(a*Math.PI/180)), i=(y*96+x)*4; if(d[i]>200&&d[i+1]<90&&d[i+2]>200&&d[i+3]>200) n++; } return n; };
      let best=0, at=0; for(let r=12;r<=34;r++){ const n=hit(r); if(n>best){ best=n; at=r; } } return {best:best,at:at}; },one.id);
    ok('painted for a pinch, the chosen place has the same ring: a whole circle in the accent colour, well outside the icon',cring.best>=34&&cring.at>=17,JSON.stringify(cring));
    // the same three as elements (the chosen place and favourites are elements): photographed, and the kind's colour counted above and below the middle
    const dom={}; for(const cat of ['inst','canal']) for(const st of ['standing','ruins','gone']){
      await p.evaluate(([cat,st])=>{ let b=document.getElementById('icprobe'); if(!b){ b=document.createElement('div'); b.id='icprobe'; b.style.cssText='position:fixed;left:0;top:0;width:44px;height:44px;z-index:99999;background:#808080;display:flex;align-items:center;justify-content:center'; document.body.appendChild(b); }
        b.innerHTML=window.__atlasGo.pinIcon({id:'no-such-place',cat:cat,st:st}).options.html; },[cat,st]);
      const png=(await p.screenshot({clip:{x:0,y:0,width:44,height:44}})).toString('base64');
      dom[cat+' '+st]=await p.evaluate(async png=>{ const im=new Image(); im.src='data:image/png;base64,'+png; await im.decode(); const c=document.createElement('canvas'); c.width=im.width; c.height=im.height; const g=c.getContext('2d'); g.drawImage(im,0,0);
        const n=document.createElement('canvas').getContext('2d'); n.fillStyle=getComputedStyle(document.querySelector('#icprobe svg.pin.ic')).getPropertyValue('--ci').trim(); const C=[1,3,5].map(i=>parseInt(n.fillStyle.slice(i,i+2),16)), d=g.getImageData(0,0,c.width,c.height).data, k=(c.width/44)*(c.width/44);
        let top=0, low=0; for(let y=0;y<c.height;y++) for(let x=0;x<c.width;x++){ const i=(y*c.width+x)*4; if(Math.abs(d[i]-C[0])+Math.abs(d[i+1]-C[1])+Math.abs(d[i+2]-C[2])<70){ if(y<c.height/2) top++; else low++; } } return [Math.round(top/k),Math.round(low/k)]; },png); }
    await p.evaluate(()=>{ const b=document.getElementById('icprobe'); if(b) b.remove(); });
    ok('as an element a ruin is the same: in outline, with its lower half filled in',halfOf(dom,'inst')&&dom['inst gone'][0]<dom['inst standing'][0]/1.3,JSON.stringify(dom));
    ok('and a line icon is faint above and full below',halfOf(dom,'canal',true),JSON.stringify(dom)); await p.evaluate(()=>window.__atlasDotsTest.shut()); await p.waitForTimeout(300); }
  else ok('(a pin stood apart to tap in the town view)',false);
  // the legend shows the icons
  const leg=await p.evaluate(async()=>{ const t=document.querySelector('#tab-guide,[data-tab="guide"]'); if(t) t.click(); await new Promise(r=>setTimeout(r,400)); const L=document.querySelector('.guide-legend'); return L?{icons:L.querySelector('.legend').querySelectorAll('svg.gl').length,kinds:window.__atlasKinds().all.length,text:L.textContent.slice(0,60),said:/Solid[^.]*standing/.test(L.textContent)&&/Half[^.]*ruins/.test(L.textContent)&&/outline[^.]*nothing left/i.test(L.textContent)&&/dot[^.]*farther out/i.test(L.textContent)}:null; });
  ok('the legend shows each kind beside its icon, and says what solid, half filled, outline and a dot mean',!!leg&&leg.icons===leg.kinds&&leg.kinds===41&&leg.said,JSON.stringify(leg));
  await p.evaluate(()=>{ const t=document.querySelector('#tab-map,[data-tab="map"],#tab-list,[data-tab="list"]'); if(t) t.click(); }); await p.waitForTimeout(300);

  // ---- a filter: only what passes is painted
  await pref(p,'cluster',true); await view(p,8);
  const filt=await p.evaluate(async()=>{ document.querySelector('#fg-cat .chip[data-k="worship"]').click(); await new Promise(r=>setTimeout(r,500)); const d=window.__atlasDots(), S=new Map(window.__atlasNM.sites().map(x=>[x.id,x.cat]));
    const o={n:d.n,other:d.pts.filter(q=>S.get(q[0])!=='worship'&&S.get(q[0])!=='synagogue').length}; document.querySelector('#fg-cat .chip[data-k="worship"]').click(); await new Promise(r=>setTimeout(r,400)); o.after=window.__atlasDots().n; return o; });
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
  ok('pinch: stretched far it is made again, sharp, with the pins as large as they had grown (up to twice their size: flight_test.js)',pin.deep.cv===1&&near(pin.deep.fit)&&pin.deep.fit.stretch<=1.45&&pin.deep.fit.mag>1.5&&most(pin.deep.ink,0.98),JSON.stringify(pin.deep));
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
  await p.context().close();
  // ---- which places a bubble gathers. The reckoning is the old discs' own (tools/places_test.js tests it on them, the old way); here it is checked as painted,
  //      with the starting values the app comes with, on a first visit
  { const q=await open({viewport:{width:412,height:915},deviceScaleFactor:2,hasTouch:true,isMobile:true}); await q.waitForTimeout(1500);
    const over=()=>q.evaluate(()=>{ const d=window.__atlasDots(), D=d?d.discs:[], bad=[]; for(let i=0;i<D.length;i++) for(let j=i+1;j<D.length;j++){ const k=Math.hypot(D[i].x-D[j].x,D[i].y-D[j].y); if(!(k>=(D[i].r+D[j].r)*0.8)) bad.push(D[i].n+'/'+D[j].n+' '+Math.round(k)+'px'); }
      return {n:D.length,sum:D.reduce((a,x)=>a+x.n,0),lone:d?d.n:0,bad:bad.slice(0,6),heat:document.querySelectorAll('img.heatimg').length,els:document.querySelectorAll('.leaflet-marker-pane .clus').length}; });
    let o=await over();
    ok('a first visit opens on painted bubbles, not the heat and not elements: several, and no two overlap by more than a sliver',o.n>=8&&o.bad.length===0&&o.heat===0&&o.els===0,JSON.stringify(o));
    for(const [la,lo,z] of [[42.7,-73.8,6],[44,-71.5,5],[39,-96,4]]){ await view(q,z,[la,lo]); await settle(q); o=await over();
      ok('zoom '+z+' near '+la+','+lo+': no two painted bubbles overlap by more than a sliver',o.n>=2&&o.bad.length===0,o.n+' bubbles; overlapping: '+o.bad.join(', ')); }
    await view(q,3,[39,-96]); await settle(q); o=await over(); const all=await q.evaluate(()=>{ const D=JSON.parse(document.getElementById('d-sites').textContent); return (D.sites||D).length; });
    ok('no place is lost: with the whole map in view the numbers and the lone pins add up to every place',Math.abs(o.sum+o.lone-all)<=2,(o.sum+o.lone)+' of '+all);
    for(const z of [4,6]){ await view(q,z,[42.5,-74.5]); await settle(q);
      const at=await q.evaluate(()=>{ const m=window.__atlasMap.getContainer().getBoundingClientRect(), D=window.__atlasDots().discs.filter(x=>x.x>30&&x.x<m.width-30&&x.y>30&&x.y<m.height-30).sort((a,b)=>b.n-a.n)[0]; return D?[m.left+D.x,m.top+D.y]:null; });
      if(at){ await q.touchscreen.tap(at[0],at[1]); await q.waitForTimeout(1100); } const z1=await q.evaluate(()=>window.__atlasMap.getZoom());
      ok('a tap on the biggest painted bubble at zoom '+z+' goes closer, though it took in its neighbours',!!at&&z1>z,z+' -> '+z1); }
    await view(q,6,[42.5,-74.5]); await settle(q); const at2=await q.evaluate(()=>{ const m=window.__atlasMap.getContainer().getBoundingClientRect(), D=window.__atlasDots().discs.filter(x=>x.x>30&&x.x<m.width-30&&x.y>30&&x.y<m.height-30).sort((a,b)=>b.n-a.n)[0]; return D?[m.left+D.x,m.top+D.y]:null; });
    if(at2){ await q.mouse.dblclick(at2[0],at2[1]); await q.waitForTimeout(1600); } const zd=await q.evaluate(()=>window.__atlasMap.getZoom());
    ok('a double tap on a painted bubble goes three steps in or more from where the map stood (a single tap goes two)',!!at2&&zd>=9,'6 -> '+zd);
    // a search that leaves few places: each is a pin of its own however far out
    // After typing in the search box the test lets go of it, as a reader puts the keyboard away: on a phone the list has the whole screen while the box has the keyboard (searchStart in app.js), and the map cannot be touched.
    // Before a word is typed the places' write-ups are fetched (window.__atlasNM.all()): they come in behind a search since January 2027, and the
    // list and the map grow as they do, so a count read while they were still coming did not match what was drawn a moment later.
    await view(q,4,[40,-95]); await settle(q); const f0=await over(); let left=0; for(const w of ['lighthouse','lime kiln','covered bridge','trolley park','ice house']){ await q.evaluate(()=>window.__atlasNM.all()); await q.fill('#q',w); await q.evaluate(()=>document.querySelector('#q').blur()); await q.waitForTimeout(900); left=await q.evaluate(()=>window.__atlasNM.visible().length); if(left>5&&left<=400) break; }      /* a word that leaves few enough: the Atlas grows, and 'covered bridge' alone passed 400 in December 2026 */
    await settle(q); const f1=await over();
    ok('few: a search that leaves a few hundred places or fewer paints every one as its own pin, zoomed right out',f0.n>5&&left>5&&left<=400&&f1.n===0&&f1.lone>=left*0.7&&f1.lone<=left,JSON.stringify({before:f0.n,left:left,after:f1.n,lone:f1.lone}));
    await q.evaluate(()=>window.__atlasNM.all()); await q.fill('#q',''); await q.evaluate(()=>document.querySelector('#q').blur()); await q.waitForTimeout(900); await settle(q); ok('few: clearing it brings the bubbles back',(await over()).n>5);
    // the heat, when it is chosen, stands in over the same distances as the bubbles would
    await pref(q,'heat',true); await view(q,6,[42.7,-73.8]); await q.waitForTimeout(900); const h6=await over(); await view(q,7,[42.7,-73.8]); await settle(q); const h7=await over();
    ok('heat chosen: at the 100-mile view it is the heat, with no bubbles and no crowd of pins; at the 50-mile view the pins are painted and the heat is gone',h6.heat===1&&h6.n===0&&h6.lone<=5&&h7.heat===0&&h7.lone>500,JSON.stringify({at100:h6,at50:{heat:h7.heat,lone:h7.lone}}));
    // The heat has a distance of its own (December 23, 2026). The owner, after changing where the bubbles start: "the heat map is broken ... It doesn't work after I
    // changed the distance settings". It was tied to "Bubbles start at": with that at Never the heat never showed, with it at the 200-mile view only there, and with
    // the bubbles switched off altogether not at all, though the heat's own switch was on.
    await pref(q,'dotsFrom',0); await view(q,6,[42.7,-73.8]); await q.waitForTimeout(900); const hn=await over();
    ok('heat chosen, bubbles at Never: the heat still shows at the 100-mile view',hn.heat===1&&hn.n===0,JSON.stringify(hn));
    await pref(q,'dotsFrom',5); await view(q,6,[42.7,-73.8]); await q.waitForTimeout(900); const h5=await over();
    ok('heat chosen, bubbles from the 200-mile view: the heat still shows at the 100-mile view',h5.heat===1,JSON.stringify(h5));
    await pref(q,'dotsFrom',6);
    await pref(q,'heatFrom',8); await view(q,8,[42.7,-73.8]); await q.waitForTimeout(900); const h8=await over(); await view(q,9,[42.7,-73.8]); await settle(q); const h9=await over();
    ok('the heat starts where its own setting says: set to the 20-mile view it is there at 20 miles and gone at 10',h8.heat===1&&h9.heat===0&&h9.lone>100,JSON.stringify({at20:h8.heat,at10:h9.heat,lone:h9.lone}));
    const tapped=await q.evaluate(async()=>{ window.__atlasMap.setView([42.7,-73.8],8,{animate:false}); await new Promise(r=>setTimeout(r,900)); const h=window.__atlasHeat(); if(!h||!h.hot) return 'no heat';
      window.__atlasMap.fire('click',{latlng:L.latLng(h.hot[0],h.hot[1])}); await new Promise(r=>setTimeout(r,300)); return document.body.innerText.match(/(One place|\d+ places) around here/)?'said':'silent'; });
    ok('a tap on the heat says how many places are there, at the heat\'s own distance',tapped==='said',tapped);
    await pref(q,'heatFrom',6);
    await pref(q,'cluster',false); await view(q,6,[42.7,-73.8]); await q.waitForTimeout(900); const hc=await over();
    ok('heat chosen with the bubbles switched off altogether: the heat still shows',hc.heat===1,JSON.stringify(hc));
    await pref(q,'cluster',true); await view(q,7,[42.7,-73.8]); await settle(q);
    // Settings: the distance is offered beside the heat's switch, and only while the switch is on
    await q.click('#lb-opt'); await q.click('#sheet-set'); await q.waitForTimeout(400);
    const hrow=()=>q.evaluate(()=>{ const e=document.querySelector('#set-heatFrom'); return e?{shown:!!e.offsetParent,val:e.value,opts:[...e.options].map(o=>o.textContent).join('|')}:null; });
    const r1=await hrow(); ok('Settings: with the heat on, "Heat map starts at" is offered, at the 100-mile view to begin with',!!r1&&r1.shown&&r1.val==='6'&&/100 mi/.test(r1.opts)&&/10 mi/.test(r1.opts),JSON.stringify(r1));
    await q.evaluate(()=>document.querySelector('#set-heat').click()); await q.waitForTimeout(400); const r2=await hrow();
    ok('Settings: with the heat off the row is not shown',!r2||!r2.shown,JSON.stringify(r2));
    await q.evaluate(()=>{ const x=document.querySelector('#sheet-x'); if(x) x.click(); }); await q.waitForTimeout(300);
    await pref(q,'heat',false);
    // a place of the reader's own is a diamond whatever the pins look like
    const mine=await q.evaluate(()=>{ const D=window.__atlasGo.pinDraw, mk=(s,look)=>{ const c=document.createElement('canvas'); c.width=c.height=48; const g=c.getContext('2d'); D(g,s,24,24,false,'#fff','#00f',look,22); return c.toDataURL(); }, own={id:'no-such-place',mine:true,cat:'landmark',st:'standing'};
      const a=mk(own,'icon'), b=mk(own,'star'), c=mk(own,'dot'), other=mk({id:'no-such-place',cat:'landmark',st:'standing'},'icon'); return {same:a===b&&b===c,differs:a!==other,drawn:a.length>400}; });
    ok('a place of your own stays a diamond: painted the same whether pins are icons, stars or dots, and not as its kind\'s icon',mine.same&&mine.differs&&mine.drawn,JSON.stringify(mine));
    ok('no error on the page (bubbles)',q._errs.length===0,q._errs.join(' | ')); await q.context().close(); }
  await b.close();
  console.log(fails.length?fails.length+' FAILED':'dots test passed'); process.exit(fails.length?1:0);
})();
