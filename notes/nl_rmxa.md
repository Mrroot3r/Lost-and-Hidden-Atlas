# nl_rmxa: Newfoundland and Labrador: St. John's houses and Water Street, Placentia, Renews, Rigolet, Makkovik, Fleur de Lys
state: Newfoundland and Labrador
region: nl
date: 2026-11-30
places: 11
file: data_nl_rmxa.py

## What this batch is
Eleven places in the province, drawn by `tools/choose.py --thinnest` (region nl). St. John's: Anderson House (about 1804, the Register's oldest surviving building), Martin McNamara House, the Old General Military Hospital (1851), Winterholme (1905–07, now an inn and spa), the Crow's Nest Officers' Club and the Bank of British North America on Water and Duckworth streets. Elsewhere: the Fort Frederick site at Placentia, Holy Apostles Church at Renews, the Hudson's Bay Company Net Loft at Rigolet and the White Elephant Building at Makkovik (both Labrador), and the Fleur de Lys Dorset soapstone quarries. Sources read: the Register of Historic Places statement for each, the Heritage Foundation's property pages (also the source of most pin positions), Parks Canada's federal designations directory, and MuseumsNL and provincial tourism pages for hours. Not checked: anything on the ground; interiors; who owns each building; parking (OpenStreetMap maps almost none); Winterholme's own hours (only a web search result's quote); church service times at Renews; how to reach Rigolet; the quarry's path and its owner (the pin is on the village, not the rock faces). The Crow's Nest's red brick is from a Commons photograph of its building.

## Leads
| Place | Where | What is known | What is missing |
|---|---|---|---|
| Okak National Historic Site | Okak Island, Labrador (Register 14408) | Register: over 60 archaeological sites, and the Moravian mission's building foundations, walkways and wharf visible on Okak Island | Any visitor access page (Nunatsiavut Government lists it); a position on the mission itself |
| Cape St. Mary's Light Tower | St. Bride's, NL | Federal heritage building; the provincial ecological reserve's visitor centre has 2026 hours | Parks Canada's page not opened; whether the tower can be entered |
| Queen Victoria Wing, old General Hospital | St. John's, NL (Register 2431) | Built 1897 as a women's hospital, beside the 1851 hospital | Present use and access |
| Water Street Historic District | St. John's, NL (Register 7700) | Register statement read: about twenty mid-19th-century buildings rebuilt after the 1846 fire | A walking route and a position; best told with Murray Premises, already on the map |

## Tips
- `tools/page.py` shows only a few matching sentences from a Register page; the statement is easier to read from the file it caches in research/pages/ with the tags stripped.
- A heritagenl.ca property page gives the building's position in its "Google map" link: the cached page holds it (`q=lat,lon`). The Register's Parks Canada entries have no coordinates. Wikidata's EntityData JSON gave a point for the quarries and the Crow's Nest.
- `heritagenl.ca/heritage-property/<name>-registered-heritage-structure/` works for guessed slugs; the hospital's is `old-general-military-hospital-city-of-st-johns-heritage-site`.
- Commons had no photograph for McNamara House, the hospital, the Renews church or the quarries.
