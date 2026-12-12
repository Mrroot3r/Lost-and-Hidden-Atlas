# leads_csdk: Leads settled: Pleasure Beach, a Kingman courthouse, a Fort Worth bank, a New Orleans asylum and a Maine light
state: Arizona, Connecticut, Louisiana, Maine, Texas
region: az, ctsw, la, mec, tx
date: 2026-12-12
places: 5
file: data_leads_csdk.py

## What this batch is
A scheduled leads run: sixteen leads from `tools/leadq.py next 16`, all settled or put back. Outcomes (in `tools/lead_csdk.py`): 5 added, 1 onmap, 3 gone, 2 dropped, 4 nosource, 1 later, 0 not reached.

Added: Pleasure Beach (Steeplechase Island) at Bridgeport (Wikipedia, the Bridgeport History Center, Atlas Obscura, Clio, and the city's Pleasure Beach page for the water taxi); the Mohave County Courthouse and Jail at Kingman (the 1983 Register nomination read through `form.py`, and Wikipedia); the City National Bank Building in Fort Worth (Historic Fort Worth and Downtown Fort Worth Inc.); St. Anna's Asylum, now The Saint Anna, in New Orleans (SAH Archipedia, one source only); Hendricks Head Light at Southport, Maine (Wikipedia, the Boothbay Register, nelights.com, mainesmidcoast.com). Sources were read with `page.py`, `wiki_raw.py` and `form.py`; web searches only found addresses.

Not checked: nothing on the ground. Hours were read only for the Pleasure Beach water taxi (the city says it was closed for the 2026 season). Whether the public may go into the Kingman courthouse today, and what the building is used for now, was not found. Pleasure Beach: which park buildings stand today rests on Atlas Obscura (the theater and the pavilion) and the 2023 aerial, which shows the octagonal theater; sources disagree on when the park closed (1953 or 1958), so it is `conf='mixed'`. The Kingman jail's designer is given two ways (Register form: J. M. Wheeler; Wikipedia: the Pauly Jail Company), so it is `conf='mixed'` too. St. Anna's rests on SAH Archipedia alone. Hendricks Head's viewpoint comes from lighthouse guides and the local paper, not from the town. No usable Commons picture for the Fort Worth bank or St. Anna's (both recorded as none). Build dates were recorded for the Kingman courthouse only (Register form: August 1, 1914 to July 13, 1915, so it is marked fast).

How each lead ended, and where I hesitated:
- Indianapolis Masonic Temple: on the map already (indianapolis-masonic-temple).
- Sunnyrest Sanatorium, Crookston, and Wabash Valley Sanitarium, Lafayette: gone. Each rests on Asylum Projects' "demolished", with no date.
- Hartford Public High School: gone. Keller's 1883 building on Hopkins Street was pulled down for I-84 (Archiseek, Connecticut Museum Quest); the 1963 school on Forest Street is mid-century and not wanted.
- Grace and Holy Innocents, Albany: dropped. The Clinton Avenue district form calls it an unobtrusive brick building of 1951 and names nothing worth seeing.
- Devitt's Camp, Allenwood: dropped. The grounds are a working residential treatment centre (White Deer Run), and no source says which camp buildings survive or names a public viewpoint.
- E. G. Wright law office (Sioux Falls), Water Works Park pumping station (Detroit), Becker Homestead (Selkirk), Taberg furnace: nosource. For Detroit, SAH Archipedia names a 1910 High Lift and a 1924 Low Lift building and a trade paper a "Pumping Station No. 2" of 1914 on gated grounds now being rebuilt; I could not tell which the video meant or pin it, so I did not add it.
- Atlantic Hotel, Bridgeport: later. The Connecticut Historical Society's catalogue record answered with an error page; the Fairfield Museum's record gives only the corner (Fairfield Avenue and Water Street).

Pages that failed: emuseum.chs.org (error page), detroit1701.org (403), visitmaine.com (403), history.uscg.mil (403). Asylum Projects and SAH Archipedia did read through `page.py`.

## Leads
Places you read about and could not finish. One row each.

| Place | Where | What is known | What is missing |
|---|---|---|---|
| Water Works Park High Lift Building | Detroit, MI (Water Works Park, East Jefferson Avenue) | SAH Archipedia: High Lift Building 1910 and Low Lift Building 1924, Field, Hinchman and Smith; grounds gated | Which buildings stand after the rebuilding, and a pin on each |

## Tips
- SAH Archipedia pages read fine with `page.py` in this session, though `page.py`'s "what to try next" list says the shell cannot reach sah-archipedia.org.
- The Becker Homestead marker text is in the Town of Bethlehem's marker list (townofbethlehem.org/DocumentCenter/View/2571), readable when HMdb answers 403.
