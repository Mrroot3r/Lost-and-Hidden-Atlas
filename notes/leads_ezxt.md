# leads_ezxt: Leads settled December 9, 2026
state: Connecticut, Florida, Maryland, New York, Quebec
region: adk, ctsw, fl, md, nyc, qc
date: 2026-12-09
places: 6
file: data_leads_ezxt.py

## What this batch is
A scheduled leads session. It was handed 16 leads by `leadq.py next 16` and settled all 16: 6 added, 4 already on the map, 3 gone, 3 with no source that could carry an entry, none left for later, none not reached. Added: the Donnelly House in Mount Dora, FL (Register record and 1974 form, Wikipedia, HMdb marker, a 2023 magazine piece that shows it still stands); the New Haven Armory on Goffe Street, which had a wing built for the Second Company Governor's Foot Guard (Connecticut's 2020 nomination, Wikipedia, WSHU 2026); the Macdonald-Stewart Library Building at McGill (McGill's bicentennial and library pages); Hughes A.M.E. Chapel near Bucktown, MD, now the Nause-Waiwash longhouse (Wikipedia, the Maryland Historical Trust summary, the National Park Service's page, which says it is open by appointment; the address point sits on the chapel at the road crossing, which settles the position the earlier note could not find); the Cedar Point furnace site at Port Henry, NY, where only a tailings-block warehouse is left on private marina ground (Lakes to Locks Passage tour stop 27, Moriah's 2017 waterfront plan); and Old Bethel Cemetery at Stony Brook/Setauket (Register record and nomination). Pins were looked at on the aerial; the Donnelly House pin was moved from the nomination's point, which fell in the street, to the address point; the Cedar Point pin marks the marina only (area). Not checked: hours at any of them, parking at the Setauket cemetery, the cemetery's owner, whether non-McGill visitors may enter the library, the tour times inside the Donnelly House. One built date (the armory's dedication, September 1930) and facts for each place were recorded. Pictures: the McGill building and the Hughes chapel got Commons photographs; the Cedar Point site and Old Bethel Cemetery have none (the Commons pictures named "Bethel AME Church Cemetery" are of the later church's burial ground about 370 m away). Smoke test run on the workspace build: no page errors.

Hesitations: the video lead "Foot Guard Armory" (New Haven) could mean an older armory; the Goffe Street armory was taken because its nomination says it had a wing built for the Foot Guard's own use. The Mount Dora lead named three houses; only the Donnelly House was added (the Purdy Villa and the Pendleton House are private homes, left as the row below). The Donnelly House form says only that George F. Barber "may have" designed it, so no architect was recorded. The Tampa video's "First National Bank" was closed as gone: both its 1895 building (moved, burned 1977) and its 1926 tower (demolished 1993) are gone.

## Leads
| Place | Where | What is known | What is missing |
|---|---|---|---|
| Purdy Villa; William Kimbrough Pendleton House | Eustis, FL (3045 Eudora Rd.; 1208 Chesterfield Rd.) | Register 04000143 and 83001427; both forms read with `form.py` (frame villa of 1883 built by G. D. Clifford; Queen Anne house of c. 1876 and 1886 on West Crooked Lake) | Both are private homes: whether either is worth a view-only pin, and a look at the aerial |
| Bethel AME Church and Manse | Setauket, NY (Christian Ave. and Locust St.) | Wikipedia article "Bethel AME Church and Manse"; the later church of the Old Bethel congregation, across from Laurel Hill Cemetery | Not read; services and access |

## Tips
- `leadq.py`, `built.py`, `facts.py` and `photo_find.py` each give their own four letters to the file they write (lead_ezxt, built_jztz, facts_zddt, pics_ktjg); that is expected and `publish.sh` takes them all.
- The Lakes to Locks Passage tour pages (passageport.org/journey/the-story-of-iron-in-crown-point-moriah/…) read well with `page.py -n 100000 -g` and say what is left at each iron site round Port Henry.
