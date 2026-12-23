# mobile_tnlk: Mobile County, Alabama: old churches, houses and a boundary stone
state: Alabama
region: al
date: 2026-12-23
places: 24
file: data_mobile_tnlk.py

## What this batch is
Twenty-four old places in Mobile County, Alabama, taken from the National Register lists for the city and the county: four Black churches near downtown (State Street A.M.E. Zion, St. Louis Street Baptist, Stone Street Baptist, Emanuel A.M.E.), the Davis Avenue library, Africatown with the Old Plateau Cemetery, Murphy High School and the Carlen House on its grounds, the Dave Patton House, Trinity Episcopal, Saint Matthew's and Saint Francis Xavier, Magnolia Cemetery, the Condé-Charlotte, Gates-Daves and Georgia Cottage houses, Washington Firehouse No. 5, the Old City Hospital, the Protestant Children's Home, the Richards-DAR House, Ellicott's Stone, the Citronelle depot, Magee Farm at Kushla, and Bellingrath. Sources: the Register forms (nearly all have text), Wikipedia as raw text, SAH Archipedia, the Historic American Buildings Survey's reports, the Encyclopedia of Alabama, and the owners' own pages for hours. Every pin was looked at on the aerial and on the LiDAR sheet (Murphy High School's LiDAR tile timed out; the building is plain on the aerial).

Also moved: the pin of the United States Marine Hospital (batch mobile_vfgi). It was on a smaller building of 1931; the hospital of 1842 at 800 St. Anthony Street is 130 m to the southeast.

Pictures: 23 of the 24 have a photograph chosen by eye from Wikimedia Commons, for use where the Wikipedia article brings none. The Davis Avenue library has only a photograph of its sign there, so none was chosen. The red brick answers were read from the same photographs, many of them more than ten years old. Georgia Cottage (black and white only) and Magee Farm (too far off) stay unsettled. Bellingrath's form says "buff colored brick", but a photograph of the courtyard shows old brick from red-brown to nearly white, so it is recorded as mixed.

Not checked: anything on the ground; parking in the city; the inside of most buildings today; service times at five of the seven churches (Saint Matthew's and Saint Francis Xavier's own sites refuse, the others print none); who runs the park round Ellicott's Stone now and whether the path over the railroad is a marked crossing; how much of Georgia Cottage and the Gates-Daves House shows from the street. The Carlen House and Georgia Cottage are under trees on the aerial, so the aerial does not prove they stand: the state's list of November 2024 does not mark them lost, and it does mark others.

## Leads
Places you read about and could not finish. One row each.

| Place | Where | What is known | What is missing |
|---|---|---|---|
| Convent of Mercy | Mobile, AL (30.68889, -88.05278) | Register 91000845; Baroque Revival, 1908, now converted (Wikipedia list row) | A write-up; present use |
| Bishop Portier House | Mobile, AL (30.6899, -88.0450) | Register 70000109; Creole cottage of 1833; SAH Archipedia has a page | A write-up |
| Brisk & Jacobson Store | Mobile, AL (30.69222, -88.03972) | Register 73000361; four-story Italianate iron-front store of 1866 | A write-up |
| Raphael Semmes House; Marshall-Eslava-Hixon House | Mobile, AL | Brick townhouse of 1858 (Register 70000110); the second has SAH Archipedia node 7792 | A write-up each |
| South Lafayette Street Creole Cottages | Mobile, AL (30.68554, -88.07129) | Register 76000346; three cottages of 1852; the form has text | Whether all three stand |
| Aimwell Baptist; Mount Olive Missionary Baptist No. 1; Big Zion A.M.E. Zion | Mobile, AL | Register 08000458 and 08000459 (forms have text); Big Zion at 112 South Bayou Street, begun 1867 (HMdb 86573) | A write-up each |
| Creole Fire Station No. 1 | 13 North Dearborn Street, Mobile, AL | Built 1869 to 1872 for a company of free Creoles of color (SAH Archipedia); said to be a house now | A page that opens on its present state |
| Phoenix Fire Museum | Mobile, AL | Firehouse of 1859, taken down and rebuilt in the 1960s; city-owned (SAH Archipedia) | Whether it opens, and its hours |
| Catholic Cemetery (Stone Street Cemetery) | Toulminville, Mobile, AL (30.70963, -88.07413) | Register 91000843; 1848, laid out as a circle round the Daughters of Charity plot | Access and a recent source |
| Batre Buildings; Hannah Houses; Bush-Sands and Cluis houses | De Tonti Square, Mobile, AL | Brick rows and houses of the 1830s to 1868 (district form of 1985) | A recent source that each stands |
| Wilmer Hall | Old Shell Road, Spring Hill, Mobile, AL | Register 100012074; orphanage buildings from 1916 by John A. Wetzel (HMdb 310779) | The form; access |
| Citronelle Central Core and Barr's Subdivision districts; Clark and Thompson houses | Citronelle, AL | Register 89002424, 89002452, 89002454, 89002453 | A write-up; one town entry could cover them |
| Grand Bay Historic District | Grand Bay, AL (30.47611, -88.34222) | Register 90000918; 1907 to 1913; the form has text | What still stands |
| Davis-Oak Grove District | Mauvilla, AL (30.8616, -88.18701) | Register 88000445; farm buildings of about 1890 to 1900; the form has text | What still stands; access |
| Indian Mound Park | Dauphin Island, AL (30.2567, -88.1069) | Register 73000360; shell mounds; a state-run park | The managing body's own page inviting visitors (Native American sites rule) |
| Peter Lee's chimney; Lewis Quarters | Africatown, Mobile, AL | The chimney still stood in May 2019; Lewis Quarters was bought in 1870 | The exact spot, whose land, and what is left |
| Mount Vernon museum and train depot | Mount Vernon, AL | Named in HMdb's nearby list only | Any source |

## Tips
- **Is it still there?** The Alabama Historical Commission's list of every Register place in the state (November 25, 2024) marks the lost ones "NO LONGER EXTANT", "DEMOLISHED" or "MOVED", county by county: `python3 tools/page.py --all -n 400000 "https://ahc.alabama.gov/nationalregisterPDFs/National_Register_Properties_in_Alabama%2011_25_24.pdf"`. In Mobile County it marks the Miller-O'Donnell, Tschiener and Leatherbury houses as gone.
- `gaps.py` leaves out a listing within 300 m of any place on the map, so in a dense downtown it hides good ones: the firehouse, the city hospital, the Condé-Charlotte House, the children's home and Magnolia Cemetery were not in its list. Read the city's Wikipedia list with `wiki_raw.py --rows` beside it.
- `form.py` answered a 504 for three listings when eight ran at once; the same numbers read a minute later.
- De Tonti Square's form (72000169) has text at `npgallery.nps.gov/GetAsset/657254ca-93d1-45ae-81b9-e064b7da5666` although `form.py` says placeholder. The 1985 part describes the houses one by one.
- Historic American Buildings Survey reports read as text at `tile.loc.gov/storage-services/master/pnp/habshaer/al/al0400/al0456/data/al0456data.pdf` (same pattern for other numbers) though `loc.gov` item pages answer 403.
- National Geodetic Survey datasheets (`ngs.noaa.gov/cgi-bin/ds_mark.prl?PidBox=BH0103`) give the exact position and dated condition reports of a survey disk: good for old boundary stones.
- Would not open: al.com, mobilebaymag.com, mobarch.org, stmatthewsmobile.com, stfrancisxaviermobile.org (403). `mobile.org` and `alabama.travel` are drawn by script. The city has moved to `cityofmobile.gov`.
- `photo_find.py new` sat for minutes on English Wikipedia's refusals (HTTP 429) and printed nothing meanwhile. `photo_find.py look` signs in to Commons and took about four seconds a place after the sign-in; `brick.py look` does not sign in and was refused.
- One architect has two spellings on the map, "George B. Rogers" and "George Bigelow Rogers" (the Van Antwerp Building). A line in `SAME` in `tools/archrule.py` would join them.
- Look again in 2027: the Dave Patton House opening for tours, and the Africatown Welcome Center (due late June 2027).
