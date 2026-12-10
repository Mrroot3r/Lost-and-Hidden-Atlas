# leads_nnnv: Leads: a white brick church, a Route 66 arch, Richmond College's first building, a Yale tower, the Jefferson Memorial, a distiller's stone farm, a mill of the 1690s and an adobe fort site
state: Arizona, Connecticut, District of Columbia, Idaho, Kentucky, Quebec, Utah, Virginia
region: az, ctsw, dc, id, ky, qc, ut, va
date: 2026-12-10
places: 8
file: data_leads_nnnv.py

## What this batch is
A scheduled leads run: sixteen leads from `leadq.py next 16`. Outcomes: 8 added, 3 on the map already (Elks Temple Boise, First Church of Christ Scientist Tacoma, Forbes Textile Mill Hespeler), 3 gone (Tonge's Island, the old Tremont House in Galveston, the original Lowell School in Tacoma), 1 dropped (Kenworthy Theatre, Moscow), 1 nosource (a Woodmen of the World building in Dallas), 0 later, 0 not reached. The eight added: Our Lady of Limerick (Glenns Ferry), Old Trails Bridge (Topock), Columbia, the first building of Richmond College (Richmond), Bingham Hall (Yale), the Thomas Jefferson Memorial, the Jacob Spears house and distillery (Bourbon County, Kentucky), the Moulin du Petit-Pré (Château-Richer) and the Fort Harmony site (Utah). Sources were read with `form.py`, `wiki_raw.py` and `page.py`: Register records and forms, Park Service pages, Wikipedia, Virginia DHR, Richmond BizSense, Historic Buildings of Connecticut, Buildings of New England, HMdb, ExploreKYHistory, Le Soleil (October 2026), the Diocese of Boise's list of churches, Washington DAHP's Tacoma school survey. Not checked: anything on the ground; service times at Glenns Ferry (only directories found, so `hours='?'`); who owns the Fort Harmony monument ground now (the 1979 form says private; OpenStreetMap maps it as a small park with a lot on South 2900 East); whether the public may enter Yale's Old Campus; red brick at Columbia and the Moulin (left `?`). No pin marks only a trailhead; Our Lady of Limerick is `site`, because the church could not be told apart on the aerial. No page failed in a way that stopped a lead (wchsutah.org and cedarcityutah.com would not open, archipediavm reset; other sources covered them).

Hesitations: the Kenworthy Theatre was dropped because the Register gives "Modern Movement" and its front is a 1949 terra cotta facade and marquee on a 1908 to 1928 building; a person may judge the neon-signed theatre worth having all the same. Old Trails Bridge straddles the state line; it is filed under `az` and check.py accepted the pin. Its dates disagree (Register 1915–1916, Park Service "1914"; end of road traffic 1947 or 1948), so it is `conf='mixed'`, as is the Spears farm (marker 1790, Register 1810). Tonge's Island was closed as gone: the designation is a low rise in farmland and marsh, and the monument stands inside Fort Beauséjour, already on the Atlas. The Lowell School lead named 1892; the survey says only that the original Lowell was demolished after the 1949 earthquake.

## Leads
Places you read about and could not finish. One row each. Leave the table header.

| Place | Where | What is known | What is missing |
|---|---|---|---|

## Tips
- `facts.py` refuses a "how" that is only a source's name ("Wikipedia"): give the source and what it says.
- `photo_find.py look` on two places ran past the two-minute shell limit; start it in the background.
