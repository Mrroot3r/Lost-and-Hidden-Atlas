# sanat_grlk_ggew: Tuberculosis sanatoriums, Michigan, Wisconsin and Minnesota
state: Michigan, Minnesota, Wisconsin
region: mi, mn, wi
date: 2026-12-08
places: 8
file: data_sanat_grlk_ggew.py

## What this batch is

Eight tuberculosis sanatorium places in Michigan, Wisconsin and Minnesota, none on the Atlas before: the Maybury Sanatorium site in Maybury State Park (Northville Township) and Herman Kiefer Hospital (Detroit) in Michigan; Lake View Sanatorium (Madison), Muirdale (Wauwatosa), Statesan, the state sanatorium at Wales, and Tomahawk Lake Camp (now inside the McNaughton Correctional Center) in Wisconsin; Nopeming (near Duluth) and Glen Lake Children's Camp (Eden Prairie, the one piece left of Glen Lake Sanatorium) in Minnesota. Sources: Wikipedia's articles; the National Register records and forms for Lake View (93000258), Muirdale (100002857), Statesan (88000454), Tomahawk Lake Camp (91001987) and Glen Lake Children's Camp (99000932); the Wisconsin Historical Society's Tomahawk Lake record; the Wisconsin DOC's McNaughton page; the Michigan DNR's Maybury page, the Friends of Maybury's pages and the HMdb record of the Maybury marker (read with the web fetch tool; page.py gets 403); the Detroit Development Tracker; the Eden Prairie Historical Society; Asylum Projects for Statesan's closure. Every pin was looked at on the aerial; Lake View's was moved onto the building. Not checked: which Maybury buildings survive and where (Wikipedia says three doctors' houses, the DNR page says "the former sanitorium building"); Herman Kiefer's present state inside the stalled redevelopment; Statesan's condition since 2011 and which building on the aerial is the 1929 hospital; Nopeming's owner today; red brick at Kiefer, Statesan, Nopeming, Maybury and the Glen Lake camp; whether Lake View's county offices let the public in.

## Leads

| Place | Where | What is known | What is missing |
|---|---|---|---|
| Minnesota State Sanatorium for Consumptives (Ah-gwah-ching) | Shingobee Township, near Walker, MN (Wikipedia 47.07056, -94.57167) | State sanatorium 1907 to 1962, then a state nursing home to 2008; demolished 2010 except a small gazebo; 50 acres went to the DNR for a wildlife management area, 60 to Cass County; NRHP 2001, delisted 2019 (Wikipedia, MNopedia) | Whether the gazebo still stands, the WMA's name and parking; a marker or cemetery |
| Michigan State Sanatorium | Howell, MI | Opened September 1907; Howell State Hospital 1961, Hillcrest Regional Center 1978; closed 1982, buildings demolished 1985, land sold to developers 1987 (Asylum Projects) | Whether anything (marker, cemetery) is left to see |
| Pureair Sanatorium | South of Bayfield, WI (NRHP 81000034) | Tri-county sanatorium begun 1918, opened 1920, closed 1975; light brick with local brownstone (Register form); a 2022 blog says it was demolished in the early 1990s and the sewage plant ruin is left | A second source on demolition; the doctors' and nurses' residences in the listing; owner and access |
| River Pines Sanatorium | Whiting (Stevens Point), WI, 1800 Sherman Ave | Founded 1906 by Dr. Thomas H. Hay; the state survey (1978) lists the building as not demolished | Current use, style, whether it still stands |
| Northern Michigan Tuberculosis Sanatorium | Near Gaylord, MI | Built 1936 to 1937; Alpine Center 1972; closed 1981; Otsego County bought it in 1982; now courts, a high school and agencies (Asylum Projects) | Style (may be too late or modern), a second source |
| Jackson County Sanatorium (Northlawn Hospital) | Erie Street, Jackson, MI | Opened 1931, closed 1971; two-storey brick building now parole and Friend of the Court offices (Asylum Projects) | A second source, a pin |
| Children's Preventorium of Ramsey County | 210 N. Owasso Blvd, Shoreview, MN | On the Cuenca Sanatorium site; preventorium 1915 to 1953; brick main building of 1928 after a fire (MNopedia); now Lake Owasso Residence (Asylum Projects) | Whether the 1928 building still stands |
| Pokegama Sanatorium | Near Pine City, MN | Opened 1905, closed 1944; a radio station page says remnants exist | A real source, a pin, owner |
| Lake Julia Sanatorium | Puposky, MN | Opened 1916, rest home 1954 to 1968 (Asylum Projects) | What is left, owner |
| Mineral Springs Sanatorium | Near Cannon Falls, MN | Opened 1915; demolished 1991 except the administrator's house; private homes now (Asylum Projects) | Probably nothing to add |
| Sunnyrest Sanatorium | Crookston, MN | Opened June 1, 1916, closed 1967; listed as demolished (Asylum Projects) | Probably nothing to add |

## Tips

- Asylum Projects pages are the quickest overview for Midwest county sanatoria, but they often give no surviving buildings or current use; treat them as leads and check status on the aerial.
- HMdb answers 403 to page.py but the web fetch tool read the Maybury marker page; the marker positions for Michigan are in build/pock/mi.json (key m).
- nearby.py fails with a JSON error while another session's build_sites.py is writing build/sites.json; wait and run it again.
