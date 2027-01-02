/* Keeps the Atlas on the phone so it opens with no signal, and opens it from that copy when there is one.
   The page opens from the copy kept here, not from the site (the owner, January 1, 2027: "even though I've opened the Atlas on this
   browser multiple times, it still takes like 30 seconds to load"). Until then the page was fetched fresh at every visit, and the page
   held every place: 62 MB. A visit now waits for nothing. The newer build comes in behind it: this file changes at every build, so the
   browser installs the new one, which fetches the new page into its own store before it takes over (install, below); the page then
   learns that a newer build is in and offers Reload (siteNew in app.js). Only a device with no copy waits for the site.
   Three stores: the page and its scripts (thrown away at each new build), old survey maps, and the old rail and canal lines.
   The lines come one state to a file (data/lines/), each address carrying a stamp of the file's content, so a state is
   fetched again only when its lines change, not at every build; the copy it replaces is dropped then. */
const V='__V__', SHELL='atlas-shell-'+V, KEEP='atlas-topo', LINES='atlas-lines', PLACES='atlas-places';
self.addEventListener('install',e=>{ self.skipWaiting();
  e.waitUntil(caches.open(SHELL).then(c=>c.addAll(['./','app.js?v='+V,'leaflet.js?v=1.9.4','data/sites.js?v='+V])      /* the page, the app, the map library and the places (data/sites.js: tools/make.py), all or none */).catch(()=>{})); });
/* The build before this one is kept one more round (prev): a page of it that is still starting when this script takes over, which is
   every visit on a slow phone with a quick connection, then gets its own app.js from the device and not this build's from the site. */
self.addEventListener('activate',e=>{ e.waitUntil(caches.keys().then(ks=>{ const old=ks.filter(k=>k.indexOf('atlas-shell-')===0&&k!==SHELL).sort(), prev=old[old.length-1];
  return Promise.all(ks.filter(k=>k!==SHELL&&k!==prev&&k!==KEEP&&k!==LINES&&k!==PLACES).map(k=>caches.delete(k))); }).then(()=>self.clients.claim())); });
/* the page asks which build this script holds, to say "Newer places are in" when it is newer than the page on screen (app.js, swAsk) */
self.addEventListener('message',e=>{ if(e.data==='atlas-v'&&e.source) e.source.postMessage({atlasV:V}); });
self.addEventListener('fetch',e=>{ const r=e.request; if(r.method!=='GET') return; const u=new URL(r.url); if(u.origin!==self.location.origin) return;
  const topo=u.pathname.indexOf('/topo/')>=0, lines=u.pathname.indexOf('/data/lines/')>=0||u.pathname.indexOf('/data/dt/')>=0,      /* a start city's drive times are kept like a state's lines: not thrown away at each build */ fixed=topo||lines||u.search.indexOf('v=')>=0;
  /* The write-ups of the places (data/p/, 256 files, each named with a stamp of its content: tools/make.py) are kept in a store of
     their own, which a new build does not throw away: a file is fetched again only under a new name, and the copy it replaces goes then. */
  if(u.pathname.indexOf('/data/p/')>=0){ e.respondWith((async()=>{ const c=await caches.open(PLACES), hit=await c.match(r); if(hit) return hit;
    const net=await fetch(r); if(net.ok){ const pre=u.pathname.replace(/-[0-9a-f]{8}\.json$/,'-'); for(const k of await c.keys()){ if(new URL(k.url).pathname.indexOf(pre)===0) await c.delete(k); } await c.put(r,net.clone()); } return net; })()); return; }
  /* The page itself, kept as './' however it was asked for: this script's own folder, or index.html in it. Not every address opened
     in a tab: version.json or an old map opened by its own address is that file (until January 2, 2027 the kept page was the answer). */
  const home=self.location.pathname.replace(/[^/]*$/,''), page=u.pathname===home||u.pathname===home+'index.html';
  e.respondWith((async()=>{ const c=await caches.open(topo?KEEP:lines?LINES:SHELL);
    if(page){ const hit=await c.match('./',{ignoreSearch:true}); if(hit) return hit; const net=await fetch(r); if(net.ok) c.put('./',net.clone()); return net; }
    if(fixed){ const hit=await c.match(r)||(topo||lines?null:await caches.match(r)); if(hit) return hit; const net=await fetch(r);      /* a file with a stamp in its address: from this build's store, or the store kept from the build before */
      if(net.ok){ if(lines) await c.delete(r,{ignoreSearch:true}).catch(()=>{}); c.put(r,net.clone()); } return net; }
    const cached=await c.match(r,{ignoreSearch:true});
    try{ const net=await Promise.race([fetch(r),new Promise((_,no)=>setTimeout(()=>no(new Error('slow')),cached?4000:30000))]); if(net.ok) c.put(r,net.clone()); return net; }
    catch(err){ if(cached) return cached; throw err; } })()); });
