# leads_qmtp: Leads settled: a Parkersburg museum, Lynn's Civil War monument, the Stevenson Dam and old West Point
state: Connecticut, Massachusetts, Virginia, West Virginia
region: ctsw, nshore, va, wv
date: 2026-12-10
places: 4
file: data_leads_qmtp.py

## What this batch is
A scheduled leads run: sixteen leads from `leadq.py next 16`, all sixteen settled. 4 added, 2 on the map already, 2 gone, 4 dropped, 4 nosource, 0 later, 0 not reached.

Added: the Blennerhassett Museum of Regional History in the 1902 Starr Grocery building, Parkersburg (2023 Downtown Parkersburg Historic District nomination; hours and rates from the state park's 2025 schedule PDF); the Soldiers' Monument on Lynn Common, 1873 (Massachusetts Civil War Monuments Project, SAH Archipedia read with the web fetch tool); the Stevenson Dam, bridge and powerhouse on the Housatonic (Wikipedia and the Park Service record; the form is a photo scan only); the West Point Historic District, Virginia (Wikipedia and the Virginia DHR register page; the 1995 nomination PDF answered 504). Dates recorded for the Stevenson Dam (work begun 1917, completed 1919); facts recorded for three places; a picture chosen for the Lynn monument, none fitted the Parkersburg museum.

Not checked: brick for the museum (corbelled brickwork in the nomination, colour not seen), the dam and the district (`?`); what the museum shows inside; parking near the Stevenson Dam (the lot by the powerhouse looks like the plant's own, so no `th=` was given); walking room on the Route 34 bridge. The Lynn monument pin is `site`: the coordinates fall on the east end of the Common, but the monument could not be picked out on the aerial.

Outcomes:
- Galveston County Courthouse: dropped. The standing courthouse is the 1966 modern building (Texas Escapes); the 1898 one is a former courthouse the 1966 architect tried to save.
- Hoagland School, Fort Wayne: nosource. Built 1898 at Hoagland Avenue and Butler Street, closed 1982 (Fort Wayne Community Schools, quoted by the Allen County genealogy schools page). Nothing read says what became of it; the aerial shows only houses at that corner. A source for its demolition would close it as gone.
- Lindell Hotel, Lincoln: gone, demolished September 1968 (History Nebraska, read with the web fetch tool).
- Paul Cuffe Farm: dropped. Private house down a long drive; the Cuffe attribution is doubted.
- Masonic Temple, Ann Arbor: gone, demolished September 1975 for the federal building (Ann Arbor News via AADL).
- Atlas F site near Nebraska City: nosource. The marker says half a mile west; no source gives the site's position or owner.
- Southwestern Bell Telephone Building, Oklahoma City: onmap `pioneer-building-okc` (the Metropolitan Library calls the Pioneer building the Southwestern Bell Telephone Building; the Atlas entry already names the 1928 addition beside it). Hesitated: the lead's 1927–1928 is the addition, not the 1907 building.
- Central Presbyterian Church, Mobile: nosource. Only an ADAH postcard (1900–1929) at Dauphin and Ann Streets; no church is mapped there now.
- Stafford Cabin: onmap `stafford-cabin-chiricahua`.
- Frisco depot, Wichita: nosource. The Frisco used Union Station from 1914; no separate depot building was identified.
- Dam at Lake Purdy, Birmingham: dropped. Water Works land behind gated roads; no source says the public may see the dam. Hesitated: it is a wanted kind (1909 dam, raised 1929), and a page of the Water Works saying it can be seen from somewhere would bring it back.
- Maryknoll Sanatorium, Monrovia: dropped. The cottages gave way to a 1958 hospital, now the sisters' private retirement centre (Discover Nikkei).

## Leads
Places you read about and could not finish. One row each.

| Place | Where | What is known | What is missing |
|---|---|---|---|

## Tips
- Connecticut's leaf-off service (cteco.uconn.edu) failed every request through the proxy on December 10, 2026, and `pincheck.py` and `look.py` hang on it rather than falling through to Esri. `ortho.export(ortho.ESRI, lat, lon, half, px)` from a short Python line got the Esri picture.
- The smoke test reports `placeOk: false` for a Connecticut place while that service is down ("leafOff 0 of 9 tiles"); another place passes.
