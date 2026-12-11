# leads_bxfx: Leads: Evansville depot columns, Coffee Run, downtown Utica, a Chenango Canal lock
state: Delaware, Indiana, New York
region: de, in, mohw, scho
date: 2026-12-11
places: 4
file: data_leads_bxfx.py

## What this batch is
A scheduled leads run (job 3, sixteen leads from `leadq.py next 16`). All sixteen were settled: 4 added, 2 onmap, 4 gone, 0 dropped, 6 nosource, 0 later; none left untouched. Added: the Four Freedoms Monument on the Evansville riverfront (the salvaged limestone columns of the 1907 depot that became the C&EI depot, razed 1965; from the C&EI depot lead), the Coffee Run cemetery at Hockessin (Wikipedia, the HMdb marker and MidAtlantic Roots), the Downtown Genesee Street Historic District in Utica (the 2018 Register form, read with `form.py`), and the Chenango Canal marker on Route 12 south of Norwich (HMdb only, `conf='mixed'`: the lock remains were not found on the aerial and the New York LiDAR did not load). On the map already: the Superior No. 1 pagoda (Excelsior Springs) and the Gould greenhouse (inside the Lyndhurst entry). Gone: the Allegheny Market House (1966), Portland's Belasco Theatre (1909), the Rookery in Evansville (c1964; HistoricEvansville's own notes cite a 1978 article saying it still stood, not settled) and Lynn's 1895 Central Square station (no year in the source). Nosource: the Kimball and Lowell store in Janesville (a photo caption only), the John Sealy nursing school (no building identified), St. Anthony of Padua in Lancaster (one local list only: 1870, Edwin F. Durang), Boone Furnace (marker text only, no access), the Hermann glass works (no position) and the Bearmouth inn (no position or owner). Not checked: owners of the Coffee Run cemetery and of the ground at the Evansville monument (both `view`), hours anywhere, parking at Coffee Run. Pins: the Evansville pin is Clio's address point on Riverside Drive (a round plaza about 100 m south may be the monument); the Coffee Run pin is the marker at the gate; the Utica pin is the district's Register point; the Norwich pin is the marker, not the lock. Pages that failed: emuseum.org's "Evansville Lost" blog (404), LancasterHistory's journal PDF (drawn by script). Hesitated over: St. Anthony of Padua, Lancaster (a standing 1870 church that would make a good entry with one more source and a parish page for Mass times) and the Chenango marker (kept as a marker entry with the lock unlocated).

## Leads
| Place | Where | What is known | What is missing |
|---|---|---|---|
| St. Anthony of Padua Church | 501 E. Orange St. at Ann St., Lancaster, PA | Lancaster Streetscape church list: parish organized and church built 1870, architect Edwin F. Durang; parish house dated 1896 | A second source (the Lancaster Historical Society journal PDF would not render) and the parish's own page for service times |

## Tips
- `page.py`'s `-n` takes its number before `-g`; `-g -n 3000 '...'` reads both as addresses.
- The C&EI depot lead in Evansville led to its columns in the riverfront Four Freedoms Monument (USI archives blog `amusingartifacts.org`): a gone building can leave a piece worth an entry.
