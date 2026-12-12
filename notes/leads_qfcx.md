# leads_qfcx: Leads: Fort Norfolk, Musgrove Mill, the Octagon House at Irvington, two at Austin, Nevada
state: Nevada, New York, Ontario, South Carolina
region: midh, nv, on, sc
date: 2026-12-12
places: 5
file: data_leads_qfcx.py

## What this batch is
A scheduled leads session (job 3), sixteen leads from `leadq.py next 16`, all sixteen settled or put back. Outcomes: 4 added (five places: one lead covered two at Austin, Nevada), 2 onmap, 4 gone, 0 dropped, 2 nosource, 4 later, none left untouched. Added: the Fort Norfolk site and its national historic site plaque in Turkey Point Provincial Park, Ontario (Parks Canada's federal designations directory, Ontario's Historical Plaques, Ontario Parks); the Musgrove Mill battlefield with the Musgrove house ruins and mill site on the British Camp Trail (South Carolina State Parks' own pages, Wikipedia); the Armour-Stiner Octagon House in Irvington, open for ticketed tours (Wikipedia, the house's own tour page); and at Austin, Nevada, the Nevada Central turntable pit (Register form 03000759) and St. Augustine's Church, now a cultural centre (Register form 03000758, Wikipedia, an AP story of 2014 on Crux). Pages were read with `page.py`, `wiki_raw.py` and `form.py`; all five pins looked at on the aerial; facts recorded for three places; pictures chosen for two (Fort Norfolk: nothing on Commons fits). Not checked: anything on the ground; Ontario Parks' day-use fee; the Octagon House's tour dates (sold online, by season); St. Augustine's opening times (none found); who owns the turntable now (the 2003 form says private, the federal land map says BLM, so it is written as look-from-the-road); no build dates recorded (the sources give only "built" years or spans). Red brick: no for the turntable and the Fort Norfolk site, '?' for the other three (St. Augustine's has brick walls by its form, but the 2014 story says the building was painted over the years, and no picture was looked at).

Closed without a place: Toledo's 1890 library at Madison and Ontario (gone, razed 1940 for a parking lot, Toledo's Attic "Then and Now"); the Centennial Exposition's Main Exhibition Building (gone, demolished 1881, Wikipedia); the Springfield, Illinois Home for the Friendless (gone, demolished 1935, SangamonLink); the first North Carolina State House (gone, burned 1831; the Capitol on the Atlas stands on its square); Saint Mary's College, Notre Dame (onmap, saint-marys-college-le-mans-hall); the Lee's Summit bundle (onmap with the Todd George house; Sherwood is in the downtown district entry; the Bailey farm has rows of its own; Morningside Acres is a 1950s to 1970s ranch-house district the Register calls Modern Movement); Mount Wilson State Hospital (nosource: only Asylum Projects, which says the grounds are the North Oaks retirement community, with nothing on which buildings stand); St. Paul's, Lynn (nosource: the Lynn library's picture set has a St. Paul's M.E. Church with no address; nothing says which church the video meant).

Put back (`later`): Smart's Pond dam, Troy (the Rensselaer Land Trust site would not connect); the old Summit County jail, Akron (akron.thomconte.com reset, the 1892 county history on ldsgenealogy.com 403); St. John's Universalist, Muncie (rootsweb and a Washington Times copy of an AP story both 403; Muncie's Universalists were the First Universalist Church at E. Jackson and S. Madison); Sacred Heart, Columbia, Missouri (the parish site 403; the web fetch tool asked for an approval nobody could give).

Where I hesitated: Smart's Pond was first written as nosource, but a page had failed, so it was put back as later. The Musgrove Mill entry is filed as a landmark, not a fort: the battle left no earthworks, and the things to see are the house ruins and the mill site. The Lee's Summit bundle was closed as onmap with one id though only two of its four places are on the Atlas; the reason line says where the other two stand.

## Leads
| Place | Where | What is known | What is missing |
|---|---|---|---|

## Tips
- `leadq.py done ... nosource` refuses a reason that mentions a page that could not be reached, even one not needed for the answer. If a page failed at all, use `later`.
- The web fetch tool asks for approval on a church's own site found by search and lost five minutes waiting; in an unattended run, skip it once `page.py` gets a 403.
- `photo_find.py look` on three places took about four minutes without a Commons login: run it in the background from the start.
