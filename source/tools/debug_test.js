#!/usr/bin/env node
/* The debug diary and the debug report (the owner, December 5, 2026: "a proper debugging tool ... easier for you to fix stuff and me
   to test stuff"). The app keeps a short diary of what it did and why; "Save debug report" under Guide packs it with the last
   walks, and tools/replay.js plays such a file back.
   node tools/debug_test.js http://localhost:8766/index.html      run it after changing dlog(), debugReport() or what is written to the diary
   A real walk is never put in the repository: the walk here is made up. */
const { chromium } = require('playwright'); const fs=require('fs'), os=require('os'), path=require('path'), cp=require('child_process');
const url=process.argv[2]||'http://localhost:8766/index.html'; let fails=0;
const ok=(n,c,x)=>{ console.log((c?'ok   ':'FAIL ')+n+(c||x==null?'':'  ['+String(x).slice(0,300)+']')); if(!c) fails++; };
const LAT=40, LON=-75, MLAT=111320, MLON=111320*Math.cos(LAT*Math.PI/180), T0=1795000000, LS='lost-hidden-atlas-v1', DLS='lost-hidden-atlas-dbg';
const ll=(x,y)=>[+(LAT+y/MLAT).toFixed(6),+(LON+x/MLON).toFixed(6)], at=x=>T0+Math.round(x/1.4);
const pts=[]; for(let x=0;x<=300;x+=2){ const p=ll(x,0); pts.push([p[0],p[1],at(x)]); }
const ph=(id,t,x,y)=>{ const p=ll(x,y); return {k:'i',id:id,n:id+'.jpg',t:t,la:p[0],lo:p[1],th:'data:image/gif;base64,R0lGODlhAQABAAAAACH5BAEKAAEALAAAAAABAAEAAAICTAEAOw=='}; };
const log={id:'logA',name:'Made-up walk',site:null,t0:T0,t1:at(300),pts:pts,notes:[],media:[ph('a1',at(100),100,0),ph('a2',at(110),110,0),ph('b1',at(200),200,0)]};
(async()=>{ const b=await chromium.launch(); const c=await b.newContext({viewport:{width:390,height:844},hasTouch:true,isMobile:true}); const p=await c.newPage(); const errs=[]; p.on('pageerror',e=>errs.push(String(e.message)));
  await p.addInitScript(a=>{ if(!localStorage.getItem(a[0])) localStorage.setItem(a[0],JSON.stringify({logs:[a[1]].concat(a[2])})); },[LS,log,[1,2,3,4].map(i=>({id:'logO'+i,name:'Older walk '+i,site:null,t0:T0-i*86400,t1:T0-i*86400+60,pts:[[LAT,LON,T0-i*86400],[LAT+0.0001,LON,T0-i*86400+60]],notes:[],media:[]}))]);   // four older walks, so the report has more than it takes
  await p.goto(url); await p.waitForFunction(()=>window.__atlasDbg&&window.__atlasNM&&window.__atlasNM.sites().length>100,null,{timeout:60000}).catch(()=>{}); await p.waitForTimeout(800);
  const D=()=>p.evaluate(()=>window.__atlasDbg.log().map(x=>x[1]+' '+x[2]));
  ok('the app keeps a diary',await p.evaluate(()=>!!window.__atlasDbg&&Array.isArray(window.__atlasDbg.log())));
  let d=await D();
  ok('it begins each run by saying what is running: the app or the web page, the screen, how many places',d.some(x=>/^start /.test(x)&&/web/.test(x)&&/390/.test(x)&&/\d{4,} places/.test(x)),d.slice(0,3).join(' | '));
  // why the pictures made the pins they made
  await p.evaluate(()=>window.__atlasTrack.pins('logA')); d=await D();
  ok('pins: a picture that joins a pin says why, with the distance and the limit',d.some(x=>/^pins /.test(x)&&/a2\.jpg/.test(x)&&/joins/.test(x)&&/10 m/.test(x)&&/25 m/.test(x)),d.filter(x=>/^pins /.test(x)).join(' | '));
  ok('pins: a picture that starts a new pin says how far it was from the one before',d.some(x=>/^pins /.test(x)&&/b1\.jpg/.test(x)&&/new pin/.test(x)&&/100 m/.test(x)),d.filter(x=>/^pins /.test(x)).join(' | '));
  ok('pins: and the walk\'s sum: how many pictures made how many pins',d.some(x=>/^pins /.test(x)&&/Made-up walk/.test(x)&&/3 pictures/.test(x)&&/2 pins/.test(x)),d.filter(x=>/^pins /.test(x)).join(' | '));
  // a pin the reader moved: how far, and it comes with the report
  const mv=await p.evaluate(()=>{ const l=window.__atlasTrack.log('logA'), id=l.media[0].pp, s=window.__atlasNM.sites().find(x=>x.id===id); window.__atlasDbg.move(id,s.lat+0.00027,s.lon); return {id:id,lat:+(s.lat+0.00027).toFixed(6),lon:s.lon}; }); d=await D();
  ok('a pin that was moved says how far it went and how',d.some(x=>/^move /.test(x)&&x.indexOf(mv.id)>0&&/\b30 m\b/.test(x)),d.filter(x=>/^move /.test(x)).join(' | '));
  // what the reader did and saw
  await p.evaluate(()=>window.__atlasTrack.media('logA','a2')); await p.waitForTimeout(500); d=await D();
  ok('the viewer: which picture, and where the card sat',d.some(x=>/^viewer /.test(x)&&/2 of 3/.test(x)&&/a2\.jpg/.test(x)&&/panel/.test(x)),d.filter(x=>/^viewer /.test(x)).join(' | '));
  await p.evaluate(()=>window.atlasOpen('joliet-iron-works')); await p.waitForTimeout(500); d=await D();
  ok('a place that was opened',d.some(x=>x==='open joliet-iron-works'),d.slice(-4).join(' | '));
  ok('and opening a place puts the picture card away, which would sit on top of its page',await p.evaluate(()=>!document.querySelector('#mview')));
  await p.evaluate(()=>window.__atlasSet('hideSpots',true)); d=await D();
  ok('a setting that was changed',d.some(x=>/^set hideSpots=true/.test(x)),d.slice(-3).join(' | '));
  // faults
  await p.evaluate(()=>{ setTimeout(()=>{ throw new Error('made-up fault'); },0); }); await p.waitForTimeout(300); d=await D();
  ok('a fault in the page is written down with where it was',d.some(x=>/^error /.test(x)&&/made-up fault/.test(x)),d.slice(-3).join(' | '));
  await p.evaluate(()=>{ Promise.reject(new Error('made-up refusal')); }); await p.waitForTimeout(300); d=await D();
  ok('and one in something the page was waiting for',d.some(x=>/^error /.test(x)&&/made-up refusal/.test(x)),d.slice(-3).join(' | '));
  errs.length=0;
  await p.evaluate(()=>window.__atlasDbg.banner('The made-up thing could not be done.')); d=await D();
  ok('a warning shown to the reader',d.some(x=>/^banner /.test(x)&&/made-up thing/.test(x)),d.slice(-3).join(' | '));
  // it is kept small, apart from the reader's own data, and through a restart
  const n=await p.evaluate(()=>{ for(let i=0;i<2200;i++) window.__atlasDbg.add('test','line '+i); return window.__atlasDbg.log().length; });
  ok('the diary keeps the last 1,500 lines and no more',n===1500,String(n));
  await p.evaluate(()=>window.__atlasDbg.save());
  const st=await p.evaluate(a=>({main:(localStorage.getItem(a[0])||'').indexOf('made-up fault'),own:(localStorage.getItem(a[1])||'').length}),[LS,DLS]);
  ok('it is stored apart from the reader\'s places and walks, so a backup does not carry it',st.main===-1&&st.own>1000,JSON.stringify(st));
  // the report
  const R=JSON.parse(await p.evaluate(()=>window.__atlasDbg.report()));
  ok('the report says what made it: app, screen, settings, how much is on the map',R.atlas==='debug'&&R.v===2&&!!R.made&&!!R.ua&&Array.isArray(R.screen)&&R.screen[0]===390&&R.set&&R.set.hideSpots===true&&R.counts&&R.counts.places>100&&R.counts.walks===5,JSON.stringify([R.atlas,R.v,R.screen,R.counts]));
  ok('it carries the diary',Array.isArray(R.diary)&&R.diary.length===1500&&R.diary[R.diary.length-1][2]==='line 2199');
  ok('and the last walks whole: the track, the pictures\' times and places, which pin each went to',Array.isArray(R.walks)&&R.walks.length===3&&R.walks[0].id==='logA'&&!R.walks.some(w=>w.id==='logO3')&&R.walks[0].pts.length===pts.length&&R.walks[0].media.length===3&&!!R.walks[0].media[0].pp,JSON.stringify(R.walks&&R.walks[0]&&R.walks[0].media));
  ok('but no picture itself: not even the small previews',JSON.stringify(R).indexOf('data:image')===-1);
  ok('the pins those pictures made come with it',Array.isArray(R.pins)&&R.pins.length===2&&R.pins.every(x=>x.from&&x.from.log==='logA'),JSON.stringify(R.pins&&R.pins.map(x=>x.id)));
  { const q=(R.pins||[]).find(x=>x.id===mv.id), other=(R.pins||[]).find(x=>x.id!==mv.id);
    ok('a moved pin comes with where the reader put it; one left alone does not',!!q&&Array.isArray(q.to)&&Math.abs(q.to[0]-mv.lat)<1e-6&&Math.abs(q.to[1]-mv.lon)<1e-6&&!!other&&!other.to,JSON.stringify([q&&q.to,other&&other.to])); }
  // the phone's own record of every position fix (the owner, December 5, 2026: "please start recording the accuracy"): read and summed up here
  { const FX=['1796000000,40.000000,-75.000000,3.9,1.2,f,k,40.00000,-75.00000','1796000002,40.000010,-75.000000,4.1,1.3,f,s','1796000004,40.000030,-75.000000,4.0,1.2,f,k,40.00003,-75.00000',
      '1796000006,40.000050,-75.000000,60.0,-1,g,a','1796000008,40.000400,-75.000000,5.0,1.1,f,k,40.00040,-75.00000','1796000010,40.000410,-75.000000,-1,-1,f,f','not a line',''].join('\n');
    const S=await p.evaluate(t=>window.__atlasDbg.fixes(t),FX);
    ok('fixes: counted, by where they came from and by what became of each',!!S&&S.n===6&&S.kept===3&&S.src.f===5&&S.src.g===1&&S.why.k===3&&S.why.s===1&&S.why.a===1&&S.why.f===1,JSON.stringify(S));
    ok('fixes: the accuracy the phone claimed: the middle and the worst',!!S&&S.acc&&S.acc.med===4.1&&S.acc.max===60,JSON.stringify(S&&S.acc));
    ok('fixes: a jump is found: 39 m in 2 s',!!S&&S.jumps.length===1&&S.jumps[0].m===39&&S.jumps[0].s===2&&S.jumps[0].t===1796000008,JSON.stringify(S&&S.jumps));
    ok('fixes: and said in words',!!S&&/6 fixes/.test(S.words)&&/blended/.test(S.words)&&/3 kept/.test(S.words)&&/1 jump/.test(S.words)&&/39 m in 2 s/.test(S.words),S&&S.words);
    R.walks[0].fx=FX; }
  // deleting a walk takes its untouched photo pins with it; one the reader moved or named stays (his third pin, December 5, came from a walk he had deleted)
  { const G=await p.evaluate(()=>{ const before=window.__atlasNM.sites().filter(x=>x.mine).map(x=>x.id), n=window.__atlasTrack.drop('logA'); return {n:n,before:before,after:window.__atlasNM.sites().filter(x=>x.mine).map(x=>x.id),log:!!window.__atlasTrack.log('logA')}; }); d=await D();
    ok('deleting a walk takes the photo pin nobody touched, and keeps the one that was moved',G.n===1&&G.before.length===2&&G.after.length===1&&G.after[0]===mv.id&&!G.log,JSON.stringify(G));
    ok('and the diary says so',d.some(x=>/^log deleted/.test(x)&&/Made-up walk/.test(x)&&/1 untouched/.test(x)&&/1 .*stay/.test(x)),d.filter(x=>/^log /.test(x)).join(' | '));
    // the pin that stays keeps its pictures (the owner, December 6, 2026: he deleted a walk and the church pin he had kept and sent lost its photo)
    const K=await p.evaluate(id=>{ const pin=window.__atlasNM.sites().find(x=>x.id===id), h=window.__atlasTrack.log('loose'); return {from:pin&&pin.from, held:h?h.media.filter(m=>m.pp===id).map(m=>m.n||m.id):null, listed:[...document.querySelectorAll('#v-log .logrow,#v-log .logitem')].length}; },mv.id);
    ok('the pin that stays keeps its pictures: they move to the holder for photos without a walk',!!K.held&&K.held.length>=1&&K.from&&K.from.log==='loose'&&K.from.ph===1,JSON.stringify(K));
    ok('and the diary counts them',d.some(x=>/^log deleted/.test(x)&&/picture/.test(x)&&/kept/.test(x)),d.filter(x=>/^log /.test(x)).join(' | ')); }
  // an older walk comes with the report when it is the one shown on the map (the owner's Troy walk, December 5, 2026: by the time the report could
  // say where he had moved its pins, three newer walks had pushed it out)
  { const W=await p.evaluate(async()=>{ window.__atlasTrack.show('logO4'); const a=JSON.parse(await window.__atlasDbg.report()).walks.map(w=>w.id); window.__atlasTrack.hide(); const b=JSON.parse(await window.__atlasDbg.report()).walks.map(w=>w.id); return [a,b]; });
    ok('the walk shown on the map comes with the report besides the last three; hidden again, it does not',W[0].join()==='logO1,logO2,logO3,logO4'&&W[1].join()==='logO1,logO2,logO3',JSON.stringify(W)); }
  // the button
  // tapping the tab you are already on leaves the page where it was (the owner, December 5, 2026: "If you tap log while it's already selected, it's going to scroll slightly")
  { await p.evaluate(()=>{ const x=document.querySelector('#mapback'); if(x&&!x.hidden) x.click(); }); await p.click('#tab-log'); await p.waitForTimeout(500);
    const y=await p.evaluate(async()=>{ const v=document.querySelector('#v-log'); v.scrollTop=140; const a=v.scrollTop; document.querySelector('#tab-log').click(); await new Promise(r=>setTimeout(r,500)); return [a,document.querySelector('#v-log').scrollTop,v.scrollHeight-v.clientHeight]; });
    ok('tapping Log while Log is showing does not move the page',y[0]>=40&&y[1]===y[0],JSON.stringify(y)); }      // the tab is short now: there is not much to scroll
  // the debug report sits in Settings, with the other things about the app itself (the owner, December 5, 2026: "the debug thing should be in settings ... rather than guide")
  await p.click('#tab-guide'); await p.waitForTimeout(400);
  ok('the Guide tab no longer holds the debug report',await p.evaluate(()=>![...document.querySelectorAll('#v-guide details summary')].some(x=>/^Debug report/.test(x.textContent))));
  await p.evaluate(()=>{ const b=[...document.querySelectorAll('#v-guide button')].find(x=>x.textContent.trim()==='Open Settings'); b.click(); }); await p.waitForTimeout(600);
  const B=await p.evaluate(()=>{ const s=[...document.querySelectorAll('#sheet-b details summary')].find(x=>/^Debug report/.test(x.textContent)); if(!s) return null; s.parentNode.open=true; const d=s.parentNode; return {save:!!d.querySelector('#dbg-save'),clear:!!d.querySelector('#dbg-clear'),text:d.textContent}; });
  ok('Settings has "Debug report": a button to save it, and a plain word that it holds where you walked',!!B&&B.save&&/where you walked/.test(B.text)&&/1,500|1500/.test(B.text),JSON.stringify(B));
  // through a restart
  await p.reload(); await p.waitForFunction(()=>window.__atlasDbg&&window.__atlasNM&&window.__atlasNM.sites().length>100,null,{timeout:60000}).catch(()=>{}); await p.waitForTimeout(600); d=await D();
  ok('after a restart the earlier lines are still there, and the new run says it started',d.some(x=>x==='test line 2199')&&/^start /.test(d.filter(x=>/^start /.test(x)).pop()||'')&&d.indexOf('test line 2199')<d.length-1,String(d.length));
  // the replay tool plays a saved report back (tools/replay.js)
  const dir=fs.mkdtempSync(path.join(os.tmpdir(),'atlasdbg-')), f=path.join(dir,'report.json'); fs.writeFileSync(f,JSON.stringify(R));
  const r=cp.spawnSync(process.execPath,[path.join(__dirname,'replay.js'),f,'--url',url,'--out',path.join(dir,'out')],{encoding:'utf8',timeout:240000});
  const out=(r.stdout||'')+(r.stderr||'');
  ok('replay.js plays the report back: the walk, the pins the pictures make now, and why',r.status===0&&/Made-up walk/.test(out)&&/a2\.jpg.*joins/.test(out)&&/b1\.jpg.*new pin/.test(out)&&/2 pins now, 2 in the report/.test(out),out.slice(-500));
  ok('replay.js says which pins the reader moved and how far from where the camera stood',/moved 1 of 2 pins/.test(out)&&/\b30 m\b/.test(out),out.slice(-700));
  ok('replay.js reads the phone\'s fixes out: how many, the accuracy claimed, the jump',/6 fixes/.test(out)&&/39 m in 2 s/.test(out),out.slice(-900));
  ok('it saves pictures of what the phone showed: the walk and each picture in the viewer',fs.existsSync(path.join(dir,'out'))&&fs.readdirSync(path.join(dir,'out')).filter(x=>/\.png$/.test(x)).length>=4,fs.existsSync(path.join(dir,'out'))?fs.readdirSync(path.join(dir,'out')).join():'no folder');
  ok('it will not write into the repository or the working folder: a real walk stays out',cp.spawnSync(process.execPath,[path.join(__dirname,'replay.js'),f,'--url',url,'--out',path.join(__dirname,'..','research','replay')],{encoding:'utf8',timeout:60000}).status!==0);
  fs.rmSync(dir,{recursive:true,force:true});
  ok('no script errors but the two made up',errs.length===0,errs.join(' | '));
  await b.close(); console.log(fails?fails+' FAILED':'debug test passed'); process.exit(fails?1:0); })();
