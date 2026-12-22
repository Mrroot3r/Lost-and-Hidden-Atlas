# towns_yexl: Old village centres: Skaneateles, Manlius, Katonah, Garrison Landing
state: New York
region: cny, midh
date: 2026-12-22
places: 4
file: data_towns_yexl.py

## What this batch is
Towns job, scheduled run. Drew the Cohoes region, then took New York at large from `gaps.py ny --districts 12` (12 districts shown; 122 town centres in the state were left). Four town entries, each one place of kind `town`: Skaneateles Historic District (84002818), Manlius Village Historic District (73001232), Katonah Village Historic District (83001830) and Garrison Landing Historic District (82001243). Sources: the Park Service record for each (name, address, architect, years), the text of the nomination as printed by Living Places for Skaneateles, Manlius and Katonah, and the Wikipedia article for each (for Garrison Landing, whose Living Places page and Park Service form could not be opened, Wikipedia is the only description, and it cites the nomination). The Park Service forms are not digitized and the state's copies are in CRIS, which no tool here reads. Where the nomination disagrees with itself the entry says so: the Skaneateles stone mill (1842 and 1845) and bank at 33 East Genesee (1858 in the nomination, 1888 with a tower of 1895 in a Wikipedia caption; the entry leaves the bank out), and the Katonah library (1928 and 1930). Pins: address lookups, each looked at on the aerial; the Manlius pin was moved onto the little green triangle of Academy Park with the pixel tool. Parking points come from OpenStreetMap lots and were looked at on the aerial; whether they are open to visitors, and any fees, were not checked (the Manlius parking point was dropped because the nearest mapped lot is a gravel area by a factory). Not checked: anything on the ground, whether each named building still stands as described (the nomination texts are from 1973 to 1983), the present use of the Skaneateles stone mill, the Manlius Old Baptist Church and the Garrison station, the library hours, and who owns the Garrison common. Red brick is `?` for all four: the Skaneateles and Manlius sources say brick for some buildings, never red.

Districts set aside: Pultneyville (85002325) onatlas, Gates Hall entry; North Blenheim (74001303) onatlas; Geneseo (08000659) onatlas; East Bloomfield (89001947) nosource (Wikipedia has two sentences and no other source opened); Mount Morris South Main Street (96000177) notwanted (three blocks of one residential street). Brockport West Side (100006145), East Marion Main Road (100004238) and the Woodstock NYA camp (92000455) were not reached.

## Leads
Places you read about and could not finish. One row each; delete the example row. Leave the table header.

| Place | Where | What is known | What is missing |
|---|---|---|---|
| East Bloomfield Historic District | East Bloomfield, Ontario County, NY (42.89522, -77.43472) | Register record 89001947: 49 properties, 90 contributing resources round the village green, listed 1989 (Wikipedia) | Any source describing the buildings: the Register form, Living Places and the state's copy could not be opened |
| Skaneateles stone mill | 1 Fennell Street, Skaneateles | Nomination: stone flour and feed mill of 1842 or 1845, the last of the mills on the lake outlet | Whether it stands and what it is now, and its hours if any |

## Tips
- Living Places prints the nomination text for many New York districts at `livingplaces.com/NY/<County>/<Town or Village>/<Name>.html`; the middle part is not always the village (Katonah is under `Bedford_Town`, Skaneateles under `Skaneateles_Village`), so try the town name and the municipality in turn. `page.py --all` read three of the four.
- `gaps.py ny --districts` marks as TOWN CENTRE some districts that are plainly residential (Mount Morris South Main Street, Katonah); read the nomination before deciding.
- `resync.sh` took about a minute and `publish.sh` stopped once because main had moved during the build; build again after the resync before publishing to a new branch name.
