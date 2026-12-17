# syr_bldg_kssr: Syracuse churches and houses, New York
state: New York
region: cny
date: 2026-12-17
places: 17
file: data_syr_bldg_kssr.py

## What this batch is
Seventeen places in the city of Syracuse, New York, from the city's National Register list, none of them on the Atlas before: eight churches and a synagogue (People's A.M.E. Zion's empty 1911 church, Temple Concord's 1911 sanctuary kept inside a student apartment complex, Grace Episcopal, First English Lutheran, St. Patrick's on Tipperary Hill, St. Anthony of Padua, Trinity Episcopal, South Presbyterian), five houses (Gustav Stickley, Hamilton White, Alexander Brown, Barnes-Hiscock, Harriet May Mills), Central High School (reopened in 2025 as the STEAM High School), the Syracuse Boys Club building, and Onondaga and Elmwood parks. Sources: Wikipedia (read raw), the National Register records for every listing, the Park Service copies of the Register forms for St. Anthony of Padua, Trinity and South Presbyterian (the older forms are placeholders), the state's copy of the 2025 Boys Club nomination, the Historical Marker Database (two markers), the Preservation Association of Central New York's Freedom Trail pages, the Gustav Stickley House Foundation's restoration page (updated October 2026), Grace Church's building history, the St. Patrick parish history, the Diocese of Syracuse's Spanish Apostolate page, two state environmental notices and a June 2024 developer release on Temple Concord, and local news (WAER and Central Current on Central Tech, DemocracyWise and The Stand on People's A.M.E. Zion). Not checked: wall materials of Grace, First English Lutheran, Temple Concord, Hamilton White, Barnes-Hiscock and the Mills house (their forms could not be read), so brick is '?' there; whether Temple Concord's apartment complex has opened; the present owners and uses of the Alexander Brown House, Trinity and South Presbyterian; Mass and service times for every church but St. Anthony's Spanish Mass. Every pin was looked at on the state leaf-off aerial; six were moved onto the building (St. Patrick's, St. Anthony, South Presbyterian, Barnes-Hiscock, the Mills house) or the lake (Onondaga Park).

## Leads
| Place | Where | What is known | What is missing |
|---|---|---|---|
| St. Paul's Armenian Apostolic Church | 310 North Geddes Street, Syracuse, NY | Register record: built 1888 (James H. Kirby, architect) for the Park Avenue Methodist Church; the Armenian parish (1908) bought it in 1956; listed 2010 | Form not readable here; materials, condition, service times |
| Thornden Park | Ostrom Avenue and Madison Street, Syracuse, NY | Wikipedia: the Haskins estate bought by the city in 1921; E. M. Mills Rose Garden 1924; amphitheater (Sylvan Theatre) 1933 seating 6,000; listed 1994 | Left out for room; what survives of the estate |
| Alvord House | Salina (town of Salina), NY | Register list: stone farmhouse of the Alvord family, salt merchants, early 19th century (76001257) | Not researched (county list, outside the city) |
| Oliver Teall House | Syracuse, NY | Register 72000895, address restricted | form.py found no record or form; no position |
| St. Paul's Methodist Episcopal Church and Parsonage | Syracuse, NY | Register 100008718 (recent listing) | form.py found nothing; the state's copy was not tried by name |
| Ward Wellington Ward houses | Strathmore, Meadowbrook, University Hill, Syracuse, NY | About 30 houses in one Multiple Property listing (97000xxx), Arts and Crafts, 1910s-1920s | No source read that says more than the list; private houses |

## Tips
- From this machine the shell (page.py, form.py's state and Living Places steps) could not connect to livingplaces.com, parks.ny.gov, nccnews.newhouse.syr.edu, gracesyracuse.org, stpatricksandstbrigids.org, gustavstickleyhousefoundation.org, waer.org or centralcurrent.org; the web fetch tool read all of them that were tried, and HMdb (403 to page.py) too.
- The state's copy of a recent New York nomination is found by a web search for the listing's name: `www.parks.ny.gov/documents/shpo/national-register/SyracuseBoysClubSyracuseOnondagaCounty.pdf` read with the web fetch tool.
- Address lookups put three Syracuse church pins on the rectory or in the street (St. Anthony, St. Patrick's, South Presbyterian); `osmnear.py <lat> <lon> 150 buildings` found St. Patrick's and the Barnes-Hiscock House by name.
- South Presbyterian (cornerstone May 1906, first service April 1907) and St. Anthony of Padua (cornerstone June 1911, dedicated June 1912) both carry the "Seems impossible" mark from the Register forms' own dates.
