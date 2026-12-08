# leads_wqwc

## What this batch is

A scheduled leads run on December 8, 2026: sixteen leads from `tools/leadq.py next 16`, all sixteen settled. Outcomes: 7 added (8 places), 0 onmap, 2 gone, 1 dropped, 5 nosource, 1 later; none left untouched.

Added:
- `scottish-rite-center-fort-wayne`: the 1924–1925 Mizpah Shrine auditorium by Guy Mahurin, Scottish Rite Center from 1953, now the Robert Goldstine Performing Arts Center (History Center blog, University of Saint Francis pages). The video's "Scottish Rite Cathedral" that was "long gone" is the older one at Washington and Clinton streets, not written up.
- `buzbys-general-store-chatsworth`: Register record, Stockton University Special Collections, PhillyVoice, an NJ Pine Barrens forum thread. Whether it is open now is not confirmed (`conf='mixed'`); the Register form online is an unreadable scan.
- `central-methodist-church-spokane`: the video said "first methodist"; Spokane's first Methodist Episcopal congregation is Central Methodist, 518 W. Third Ave (cornerstone 1905, opened May 26, 1907), now New Community Church. `conf='mixed'`: PCAD calls it cream-coloured stone, the Spokesman-Review a brick building; a church blog names red brick bands, hence `brick='some'`.
- `camp-toumey-ccc-cornwall`: CT DEEP's own page says remnants of buildings and fireplace chimneys lie near the forest headquarters. The pin is the headquarters (`prec='area'`); the remains themselves were not located.
- `middle-creek-tributary-bridge`: the 1985 Register form has a text layer after all (the lead said scan). Pin moved onto the road where the creek's tree line meets it; the bridge cannot be seen under the trees.
- `menifee-high-school-gymnasium` and `plumerville-school-building`: two of the three Conway County listings in one lead (the lead is recorded as added with the gymnasium's id). Both from their Register forms. The gym's pin is the form's UTM (NAD27), which matches the Register list point; on the aerial it falls between several buildings and which one is the gym was not settled. The third listing, the Cleveland School cafeteria (92001194), a small frame building unoccupied in 1992, was read and not added.
- `lincoln-park-portland-me`: Wikipedia and the 1989 Register form (1868 granite and cast-iron fence, 1871 fountain).

Closed without a place: Salt Palace (burned 1910), Kansas City Tuberculosis Hospital No. 2 (the 1928 annex at Leeds; demolished 1971), Atlantic City City Hall (the present hall is a 1968 building; nothing read makes it one to write up), Davenport's Washington School (School No. 1 of 1866; no source says it stands), Pinecrest at Pineville (a working state centre; no old building named), the W. H. Zinn house in Lafayette (no address found), the Pioneer Bridge tablet at Blue Mountain Lake (no source for the bridge), the Paul Cuffee grave (Shinnecock tribal land, no invitation found: dropped).

Later: the Denver Elks Club building. The Denver Public Library's digital records answered HTTP 405; the lodge's 1911 stone building on 17th Street may or may not stand.

Hesitations: the Atlantic City City Hall (closed as nosource rather than dropped, because nothing read describes the 1968 building's style); the Pendergast KC record for the TB hospital refused the shell (403) and was read with the web fetch tool, which is why that lead could be closed as gone.

Not checked: hours for every place except Mohawk State Forest; service times for the Spokane church; brick for the Fort Wayne hall, Buzby's, Camp Toumey, Menifee and Plumerville (left `?`).

## Leads

| Place | Where | What is known | What is missing |
|---|---|---|---|
| Cafeteria Building, Cleveland School | Co. Rd. 511, Cleveland, Conway County, AR (Register 35.390833, -92.711389) | Register form 92001194: c. 1930 one-storey Craftsman frame building on stone piers, unoccupied in 1992 | Whether it stands; a reason to add it beyond being old |
| Old Scottish Rite Cathedral, Fort Wayne | Washington and Clinton streets, Fort Wayne, IN | History Center blog: the original Scottish Rite Cathedral stood there | When it was lost; probably gone |

## Tips

- `page.py -g` takes the pattern right after `-g`; `-g -i '...'` reads `-i` as the pattern and the pattern as an address. Case-insensitive matching is written into the pattern (`[Ss]cottish`).
- `-n 4000` must come before `-g`, or the number is read as an address.
- Old Register forms that `form.py` prints UTM references for convert with rasterio, which setup installs: `from rasterio.warp import transform; transform('EPSG:26715','EPSG:4326',[E],[N])` (NAD27, zone 15 here). A 2002 Arkansas form's figures matched the Register point only as NAD27.
- `leadq.py done` refuses a reason that mentions a failed page ("answered 403") even when other sources settle the lead; read the failed page another way (the web fetch tool opened pendergastkc.org) or leave it as later.
