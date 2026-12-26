// "Report a bug" (the owner, December 25, 2026: "we have, like, sending stuff to the Atlas, but we don't have, like, bug reports").
//   - Settings has a section "Report a bug": a box for what went wrong, and what is sent with it shown before anything is sent
//   - it goes the way a report about a place does (the form, or a GitHub issue), as a problem whose place is "The Atlas app (not a
//     place)" and whose words begin "App bug:", which tools/inbox.py tells apart (tools/inboxrule_test.py)
//   - with it go the app and its build of places, the kind of device and browser, the size of the screen and the settings changed
//   - and NEVER where the reader is, where they start, a place of their own, a walk, or the name they gave for credit
//   node tools/bug_test.js http://localhost:8766/index.html      (serve the built site first, as for smoke.js)
// Run it after changing bugAbout(), bugDevice(), the "Report a bug" section of dataSections() or the 'bug' kind in shareLinks()/shareText().
const { chromium } = require('playwright');
(async()=>{
  const url=process.argv[2]||'http://localhost:8766/index.html';
  const fails=[]; const ok=(name,cond,extra)=>{ console.log((cond?'ok   ':'FAIL ')+name+(extra!==undefined?'  ['+String(extra).slice(0,300)+']':'')); if(!cond) fails.push(name); };
  const b=await chromium.launch({proxy:{server:process.env.HTTPS_PROXY||'http://x',bypass:'localhost,127.0.0.1'}});
  const errs=[];
  // a reader with a great deal that is nobody's business: a position, a start place, a last view, a place of their own, a name for credit
  const c=await b.newContext({viewport:{width:412,height:915},hasTouch:true,isMobile:true,geolocation:{latitude:42.8864,longitude:-78.8784,accuracy:12},permissions:['geolocation']}), p=await c.newPage(); p.on('pageerror',e=>errs.push(e.message));
  await c.route(u=>!/^http:\/\/localhost/.test(u.href),r=>r.fulfill({status:204,body:''}));
  await p.addInitScript(()=>{ try{ if(!localStorage.getItem('lost-hidden-atlas-v1')) localStorage.setItem('lost-hidden-atlas-v1',JSON.stringify({v:1,status:{},home:{id:'bost',by:1},last:{ll:[42.123456,-71.654321],z:14},
    set:{units:'km',creditName:'Zed Tester',kitSign:'Zed signs',iconSize:26},custom:[{id:'my-secret',mine:true,name:'Secret cellar',name2:'',town:'',years:'',reg:'',cat:'curio',st:'ruins',prec:'exact',acc:'view',eff:'walk',conf:'lead',lat:40.111111,lon:-75.222222,tags:[],story:'',look:'',hook:'',accn:'',links:[]}]})); }catch(e){} });
  await p.goto(url); await p.waitForFunction(()=>window.__atlasMap&&window.__atlasNM); await p.waitForTimeout(900);
  await p.click('#lb-loc').catch(()=>{}); await p.waitForTimeout(1200);      /* the position is on: the app knows where this reader stands */
  await p.click('#lb-opt'); await p.waitForTimeout(300); await p.click('#sheet-set'); await p.waitForTimeout(400);
  const S=await p.evaluate(()=>{ const d=document.querySelector('#bug-sec'); if(!d) return null; d.open=true; d.scrollIntoView({block:'center'}); const all=[...document.querySelectorAll('#sheet-b details>summary')].map(x=>x.textContent.trim()), r=d.getBoundingClientRect();
    return {title:d.querySelector('summary').textContent.trim(),before:all.indexOf('Report a bug')>=0&&all.indexOf('Report a bug')<all.indexOf('Debug report'),text:d.textContent,box:!!d.querySelector('textarea#bug-x'),send:!!d.querySelector('.sharebox'),right:Math.round(r.right),vw:innerWidth}; });
  ok('Settings has "Report a bug", above the debug report',!!S&&S.title==='Report a bug'&&S.before,JSON.stringify(S&&[S.title,S.before]));
  ok('it says what goes with the report, and that where you are never does',!!S&&/version|build/i.test(S.text)&&/screen/i.test(S.text)&&/settings/i.test(S.text)&&/never[^.]*where you are/i.test(S.text),S&&S.text.slice(0,300));
  ok('a box to say what went wrong, and nothing to send until something is said',!!S&&S.box&&!S.send&&S.right<=S.vw,JSON.stringify(S&&[S.box,S.send,S.right,S.vw]));
  await p.fill('#bug-x','It broke'); await p.waitForTimeout(500);
  ok('a few letters are not a report yet',await p.evaluate(()=>!document.querySelector('#bug-sec .sharebox')));
  const SAID='After a search for mill the list stays empty until I close the app';
  await p.fill('#bug-x',SAID); await p.waitForTimeout(600);
  const R=await p.evaluate(()=>{ const d=document.querySelector('#bug-sec'), f=d.querySelector('a.share-form'), g=d.querySelector('a.share-gh'), ab=d.querySelector('#bug-about'); const vals=u=>u?[...new URL(u).searchParams.values()]:[];
    return {about:ab?ab.textContent:'',form:f?f.href:'',fv:vals(f&&f.href),gh:g?g.href:'',gv:g?Object.fromEntries(new URL(g.href).searchParams.entries()):{},note:(d.querySelector('.sharebox .snote')||{}).textContent||'',copy:[...d.querySelectorAll('.sharebox button')].some(n=>/Copy as text/.test(n.textContent)),v:JSON.parse(document.getElementById('d-sites').textContent).v}; });
  ok('said in a sentence, it can be sent three ways, like a report about a place',/docs\.google\.com\/forms/.test(R.form)&&/issues\/new/.test(R.gh)&&R.copy,JSON.stringify([R.form.slice(0,60),R.gh.slice(0,60),R.copy]));
  ok('the words under the box are about fixing the app, not correcting the map',/app can be fixed/i.test(R.note)&&!/map can be corrected/i.test(R.note),R.note.slice(0,160));
  ok('what goes with it is shown: the Atlas and its build of places, the device, the screen, the settings changed',/Atlas on the web/.test(R.about)&&R.about.indexOf('places '+R.v)>=0&&/screen 412 x 915/.test(R.about)&&/units=km/.test(R.about)&&/iconSize=26/.test(R.about)&&/Chrome|Linux|Android/.test(R.about),R.about);
  const text=R.fv.find(v=>/^App bug: /.test(v))||'';
  ok('the form opens filled in: a problem, about "The Atlas app (not a place)", beginning "App bug:" with the reader\'s words and that line',R.fv.includes('A problem with a place')&&R.fv.includes('The Atlas app (not a place)')&&text.indexOf('App bug: '+SAID)===0&&text.indexOf(R.about)>0,JSON.stringify(R.fv).slice(0,300));
  ok('the GitHub issue is the problem template, titled as an app bug',R.gv.template==='problem.yml'&&/^App bug: After a search/.test(R.gv.title||'')&&R.gv.place==='The Atlas app (not a place)'&&(R.gv.more||'').indexOf(SAID)>=0&&(R.gv.more||'').indexOf(R.about)>=0,JSON.stringify(R.gv).slice(0,300));
  const all=[R.about,R.form,R.gh,decodeURIComponent(R.form),decodeURIComponent(R.gh)].join(' \n ');
  const leaks=['42.88','78.87','42.12','71.65','40.11','75.22','Zed','Secret','my-secret','bost','Boston','Buffalo'].filter(w=>all.indexOf(w)>=0);
  ok('NOTHING about the reader goes: no position, start place, last view, place of their own or name',leaks.length===0,leaks.join(', '));
  const copied=await p.evaluate(()=>window.__atlasGo&&window.__atlasGo.bugText?window.__atlasGo.bugText(document.querySelector('#bug-x').value):null);
  ok('copied as text it is the same report, and as clean',!!copied&&/^A bug in the Lost & Hidden Atlas app/.test(copied)&&copied.indexOf(SAID)>0&&copied.indexOf(R.about)>0&&!/42\.88|Zed|Secret|Boston/.test(copied),copied);
  await p.fill('#bug-x',''); await p.waitForTimeout(500);
  ok('emptied, there is nothing to send again',await p.evaluate(()=>!document.querySelector('#bug-sec .sharebox')));
  ok('no script errors',errs.length===0,errs.join(' | '));
  console.log(fails.length?fails.length+' FAILED':'bug report test passed'); await b.close(); process.exit(fails.length?1:0);
})();
