# leads_kzvo: Leads settled December 6, 2026 (evening)
state: Manitoba, Massachusetts, Michigan, New York, Virginia
region: mb, mi, nshore, nyc, va
date: 2026-12-06
places: 6
file: data_leads_kzvo.py

## What this batch is
A scheduled leads session: twelve leads from `leadq.py next 12`, all settled (outcomes in `tools/lead_facw.py`). Added 6: the Grey Nuns' Convent at St. Francois Xavier (Manitoba Historical Society, Province of Manitoba, Canadian Register), the rebuilt Carp River Furnace charcoal kiln in Marquette (HMdb marker text, Mining Journal 2020, Iron Ore Heritage Trail), Heflin's Store at Little Georgetown, Virginia (DHR page, the DHR copy of the nomination, the Park Service record), Seaview Hospital on Staten Island (LPC designation report, Wikipedia, Untapped New York; `apart=` the Farm Colony ruins), the First Congregational Church / Smith Baker Center in Lowell (Lowell Sun via MassDevelopment, InsideLowell August 2026, UMass Lowell Center for Lowell History), and the Trout Pond mill pond and squab-farm ruins in Noyack (Noyac Civic Council history page quoting Mike Bottini's trail guide). Onmap 0, gone 3 (Bryant School, Helena, demolished 2019; St. Joseph Hospital, Fort Worth, demolished 2013; Slaughter Building, Dallas, believed demolished about 1942), dropped 0, nosource 3 (McKinley School, Parkersburg; the Breakers bathhouse, Galveston; the Heavenrich store, Saginaw), later 0. Sources were read with `page.py`, `form.py`, `wiki_raw.py` and, for three pages, the web fetch tool. Not checked: anything on the ground, hours (none of the six is `open`), parking for all six, and whether the public may walk the Seaview campus. Pictures: Smith Baker (Commons, 2011) and the Trout Pond spillway; none on Commons for the convent and the kiln; Heflin's Store and Seaview have Wikipedia pictures.

Where I hesitated:
- Heflin's Store: the store could not be picked out on the aerial or LiDAR (the last session could not either). The pin is worked out from the nomination's UTM corners, `prec='area'`, `conf='mixed'`; that it still stands is from the 2003 nomination only.
- Trout Pond: the pin is an OpenStreetMap ruin point; bare-ground LiDAR shows a small rectangular footing there, which fits the source's coop foundation, but nobody has confirmed it is that. The town's own park page was not found, so park hours and parking are not checked.
- Seaview: the women's pavilions were "unoccupied" in a 2017 article; their state in 2026 was not checked. Pin is the campus (`area`).
- Smith Baker: the Lowell Sun gives 1884, the Center for Lowell History 1885; both are in the text, `conf='mixed'`.
- McKinley School: closed nosource rather than gone. A 2024 article says the owners planned to tear down all but the gym and cafeteria, and a 2026 listing calls it the "former McKinley School site", vacant land; no source read says the 1904 building is down.

Pages that failed: Rosenberg Library digital pages (gthcdigital nodes 11789, 10985, 11589) answer 405 to the shell; 11789 read through the web fetch tool. 27east.com (429), globest.com (403), washingtontimes.com (403), commercialcafe.com (403), Southampton town archive item 717 (404).

## Leads
Places you read about and could not finish. One row each; delete the example row. Leave the table header.

| Place | Where | What is known | What is missing |
|---|---|---|---|
| Stover's grist mill ruins | Little Georgetown, VA, about half a mile east of Heflin's Store | The Heflin's Store nomination (DHR copy) says the ruins of Stover's stone grist mill remain below the extant stone miller's house | Position, owner, whether they can be seen from a public road |

## Tips
- `tools/utm.py <zone> <easting> <northing>` turns a Register form's UTM references into latitude and longitude; pyproj is not installed in the workspace.
- noyac.org/history read with `page.py --all` came back shorter than with `-g` and missed the Trout Pond excerpt; the web fetch tool gave it.
