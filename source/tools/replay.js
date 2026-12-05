#!/usr/bin/env node
/* Play a debug report back (the owner, December 5, 2026: "a proper debugging tool").
   A reader saves one under Guide, "Debug report": the app's diary of what it did and why, the settings, and the last walks with
   where and when each picture was taken (tools/debug_test.js is the test of both ends).

     node tools/replay.js <report.json> [--url http://localhost:8766/index.html] [--out <folder>] [--diary 60] [--all]

   It prints what the report says went wrong (faults, warnings, the phone's own status), then loads each walk into the build at
   --url on a screen the size of the reader's, makes the photo pins again from nothing, and prints every decision with its
   distance, and whether the pins come out as they did on the phone. It saves pictures of the walk and of each photo in the viewer.
   So a fault seen in the field can be watched here, and a fix can be shown to change the outcome before it is published.

   A REPORT HOLDS WHERE SOMEBODY WALKED. It is never put in the repository, a note, a pull request or a test (tests use a
   made-up walk), and this tool refuses to write its pictures inside the repository or the working folder. */
const fs=require('fs'), os=require('os'), path=require('path');
const a=process.argv.slice(2), opt=(k,d)=>{ const i=a.indexOf(k); if(i<0) return d; const v=a[i+1]; a.splice(i,2); return v; }, flag=k=>{ const i=a.indexOf(k); if(i<0) return false; a.splice(i,1); return true; };
const url=opt('--url','http://localhost:8766/index.html'), nd=+opt('--diary',40), all=flag('--all'); let out=opt('--out',null); const file=a[0];
const die=m=>{ console.error(m); process.exit(2); };
if(!file) die('Which report? node tools/replay.js <report.json> [--url <the build to play it on>] [--out <folder for the pictures>]');
/* nothing of a real walk may land where a commit could pick it up */
function inRepo(p){ p=path.resolve(p); const home=path.resolve(__dirname,'..'); if(p===home||p.startsWith(home+path.sep)) return home;
  for(let d=p;;){ if(['.git','.setup_commit','GUIDE.md'].some(f=>fs.existsSync(path.join(d,f)))) return d; const up=path.dirname(d); if(up===d) return null; d=up; } }
out=out?path.resolve(out):fs.mkdtempSync(path.join(os.tmpdir(),'atlas-replay-'));
{ const r=inRepo(out); if(r) die('Not there: '+out+' is inside '+r+', where a commit could pick it up. A report holds where somebody walked. Give --out a folder under '+os.tmpdir()+'.'); }
let R; try{ R=JSON.parse(fs.readFileSync(file,'utf8')); }catch(e){ die('That file could not be read as a debug report: '+e.message); }
if(!R||R.atlas!=='debug'||!Array.isArray(R.diary)) die('That is not a debug report (it does not say atlas: "debug"). A shared walk or a backup is a different file.');
const when=t=>{ const d=new Date(t*1000), z=n=>String(n).padStart(2,'0'); return z(d.getMonth()+1)+'-'+z(d.getDate())+' '+z(d.getHours())+':'+z(d.getMinutes())+':'+z(d.getSeconds()); };
const line=x=>'  '+when(x[0])+'  '+String(x[1]).padEnd(7)+x[2];
const hms=s=>{ s=Math.max(0,Math.round(s)); const h=Math.floor(s/3600), m=Math.floor(s%3600/60); return (h?h+' h ':'')+m+' min'; };
const walks=Array.isArray(R.walks)?R.walks:[], pins=Array.isArray(R.pins)?R.pins:[], scr=Array.isArray(R.screen)?R.screen:[390,844,2];

console.log('Debug report made '+R.made+' by '+(R.where==='android'?'the Android app':'the web page')+(R.data?', place data '+R.data:'')+', screen '+scr[0]+' by '+scr[1]+'.');
if(R.counts) console.log('On the map: '+R.counts.places+' places, '+(R.counts.mine||0)+' of the reader\'s own, '+R.counts.walks+' walk'+(R.counts.walks===1?'':'s')+'.');
{ const st=Object.keys(R.set||{}); console.log('Settings changed from the start: '+(st.length?st.map(k=>k+'='+JSON.stringify(R.set[k])).join(', '):'none')+'.'); }
if(R.phone) console.log('The phone said: '+JSON.stringify(R.phone).slice(0,600));
{ const D=R.diary, kinds={}; D.forEach(x=>{ kinds[x[1]]=(kinds[x[1]]||0)+1; });
  console.log('\nThe diary: '+D.length+' lines'+(D.length?', '+when(D[0][0])+' to '+when(D[D.length-1][0]):'')+'. '+Object.keys(kinds).sort().map(k=>k+' '+kinds[k]).join(', '));
  const runs=D.filter(x=>x[1]==='start'); if(runs.length){ console.log('Started '+runs.length+' time'+(runs.length===1?'':'s')+'; the last:'); console.log(line(runs[runs.length-1])); }
  const bad=D.filter(x=>x[1]==='error'), warn=D.filter(x=>x[1]==='banner');
  console.log(bad.length?'FAULTS ('+bad.length+'):':'No faults in the diary.'); bad.slice(-25).forEach(x=>console.log(line(x)));
  if(warn.length){ console.log('Warnings shown to the reader ('+warn.length+'):'); warn.slice(-25).forEach(x=>console.log(line(x))); }
  if(nd>0&&D.length){ console.log('The last '+Math.min(nd,D.length)+' lines:'); D.slice(-nd).forEach(x=>console.log(line(x))); } }
if(!walks.length){ console.log('\nNo walk in the report, so there is nothing to play.'); process.exit(0); }

const { chromium } = require('playwright'); const LS='lost-hidden-atlas-v1';
const safe=s=>String(s).replace(/[^A-Za-z0-9._-]+/g,'_').slice(0,40);
/* which pictures share a pin: a list of groups of picture names, so two runs can be compared whatever the pins are called */
const groups=media=>{ const g={}; media.forEach(m=>{ if(m.pp) (g[m.pp]=g[m.pp]||[]).push(m.n||m.id); }); return Object.values(g).map(x=>x.join('+')).sort(); };
(async()=>{ fs.mkdirSync(out,{recursive:true});
  const b=await chromium.launch(), c=await b.newContext({viewport:{width:Math.max(320,scr[0]|0),height:Math.max(480,scr[1]|0)},deviceScaleFactor:Math.min(2,+scr[2]||2),hasTouch:true,isMobile:true}), p=await c.newPage(); const errs=[]; p.on('pageerror',e=>errs.push(String(e.message)));
  /* the walks as they were recorded, with no pins yet: the pins are made again here */
  const fresh=walks.map(l=>Object.assign({},l,{media:(l.media||[]).map(m=>{ const x=Object.assign({},m); delete x.pp; return x; })}));
  await p.addInitScript(x=>{ if(!sessionStorage.getItem('replay')){ localStorage.clear(); localStorage.setItem(x[0],JSON.stringify({logs:x[1],set:x[2],custom:[]})); sessionStorage.setItem('replay','1'); } },[LS,fresh,R.set||{}]);
  await p.goto(url).catch(e=>{ console.error('\nThe build at '+url+' did not answer ('+String(e.message).split('\n')[0]+'). Start it first: python3 test/cors_server.py dist/web 8766'); process.exit(2); });
  const up=await p.waitForFunction(()=>window.__atlasDbg&&window.__atlasTrack&&window.__atlasNM&&window.__atlasNM.sites().length>100,null,{timeout:90000}).then(()=>true,()=>false);
  if(!up){ console.error('\nThe page at '+url+' has no diary: it is a build from before the debug report, or it did not load.'); await b.close(); process.exit(2); }
  await p.waitForTimeout(800); let shot=0, bad=0;
  const snap=async name=>{ const f=path.join(out,String(++shot).padStart(2,'0')+'-'+name+'.png'); await p.screenshot({path:f}); return f; };
  for(let wi=0; wi<walks.length; wi++){ const l=walks[wi], med=l.media||[], pts=l.pts||[]; let gap=0; for(let i=1;i<pts.length;i++) gap=Math.max(gap,pts[i][2]-pts[i-1][2]);
    console.log('\nWalk '+(wi+1)+' of '+walks.length+': '+l.name+'. '+pts.length+' points in '+hms((l.t1||0)-(l.t0||0))+', longest wait between two '+gap+' s, '+(l.notes||[]).length+' notes, '+med.length+' photos and videos'+((l.cuts||[]).length?', '+l.cuts.length+' split'+(l.cuts.length===1?'':'s')+' by the reader':'')+'.');
    const before=await p.evaluate(()=>window.__atlasDbg.log().length);
    const made=await p.evaluate(id=>window.__atlasTrack.pins(id),l.id);
    const said=await p.evaluate(n=>window.__atlasDbg.log().slice(n).filter(x=>x[1]==='pins').map(x=>x[2]),before);
    console.log('The pins, made again from nothing by this build:'); said.forEach(x=>console.log('  '+x));
    const now=await p.evaluate(id=>window.__atlasTrack.log(id).media.map(m=>({n:m.n,id:m.id,pp:m.pp})),l.id), was=pins.filter(x=>x.from&&x.from.log===l.id).length, gN=groups(now), gW=groups(med);
    console.log(made+' pin'+(made===1?'':'s')+' now, '+was+' in the report.');
    if(gN.join('|')!==gW.join('|')){ bad++; console.log('NOT THE SAME as on the phone. Pictures that share a pin'); console.log('  on the phone: '+(gW.join('   ')||'none')); console.log('  here:         '+(gN.join('   ')||'none'));
      console.log('  (a pin the reader made, split or deleted by hand, or a setting changed since, also shows as a difference)'); }
    else console.log('The same pictures share the same pins as on the phone.');
    { const mine=pins.filter(x=>x.from&&x.from.log===l.id), mv=mine.filter(x=>Array.isArray(x.to)), far=x=>{ const k=Math.cos(x.lat*Math.PI/180); return Math.round(Math.hypot((x.to[0]-x.lat)*111195,(x.to[1]-x.lon)*111195*k)); };
      if(mine.length&&!(R.v>=2)) console.log('This report is from a build that did not yet say where a pin was moved to'+(R.counts&&R.counts.moved?' (it counts '+R.counts.moved+' moved pins on the phone in all)':'')+'.');
      else if(mine.length){ const ds=mv.map(far).sort((a,b)=>a-b); console.log('The reader moved '+mv.length+' of '+mine.length+' pins from where the camera stood'+(ds.length?': '+ds.map(x=>x+' m').join(', ')+' (middle one '+ds[ds.length>>1]+' m)':'')+'.');
        mv.forEach(x=>console.log('  '+far(x)+' m  '+(x.auto?'':'"'+String(x.name).slice(0,50)+'"  ')+med.filter(m=>m.pp===x.id).map(m=>m.n).slice(0,3).join(', '))); } }
    /* what the phone's recorder wrote down for every fix: this is where a wandering position shows as the phone's own or the app's doing */
    if(l.fx){ const S=await p.evaluate(t=>window.__atlasDbg.fixes?window.__atlasDbg.fixes(t):null,l.fx); console.log(S?"The phone's fixes: "+S.words+'.':'(This build cannot read the fixes in the report: it is older than the report.)');
      if(S&&S.jumps.length>6) S.jumps.slice(6).forEach(j=>console.log('  jump: '+j.m+' m in '+j.s+' s at '+when(j.t)+(j.acc>=0?', claimed '+j.acc+' m':''))); }
    else if(R.where==='android') console.log("No fixes for this walk in the report: it was recorded before the app wrote them down.");
    await p.evaluate(id=>window.__atlasTrack.show(id,true),l.id); await p.waitForTimeout(1200); await snap('walk'+(wi+1)+'-'+safe(l.name));
    const show=all?med:med.slice(0,12);
    for(const m of show){ await p.evaluate(x=>window.__atlasTrack.media(x[0],x[1]),[l.id,m.id]); await p.waitForTimeout(450); await snap('walk'+(wi+1)+'-'+safe(m.n||m.id)); }
    if(show.length<med.length) console.log('(pictures of the first '+show.length+' of '+med.length+' in the viewer; --all for every one)');
    await p.evaluate(()=>{ const x=document.querySelector('#mview .mclose'); if(x) x.click(); }); }
  if(errs.length){ console.log('\nFaults in this build while playing it: '+errs.length); errs.slice(0,10).forEach(e=>console.log('  '+e)); }
  console.log('\n'+shot+' pictures of the screen in '+out);
  await b.close(); process.exit(errs.length?1:0); })();
