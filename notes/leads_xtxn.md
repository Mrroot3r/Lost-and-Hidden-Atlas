# leads_xtxn: Leads: a Florida school, a WPA park lodge, an Ybor City theatre, a ghost-town store and a law office
state: Florida, New Mexico, North Carolina, Tennessee
region: fl, nc, nm, tn
date: 2026-12-06
places: 5
file: data_leads_xtxn.py

## What this batch is
Twelve leads from the queue (`leadq.py next 12`), settled as: 5 added, 3 on the map already, 0 gone, 1 dropped, 3 nosource, 0 later. Added: Hastings High School, Florida (Register form 06000502 and two 2026 news reports on its renovation as a First Coast Technical College campus); the Cedar Forest Lodge and Jackson Cave overlooks of the Cedars of Lebanon State Park Historic District, Tennessee (the Register form at npgallery GetAsset 9ec49a43…, which has a text layer although the copy `form.py` found did not, and the state park's own pages); the Ritz Ybor in Tampa, built as the Rivoli Theatre (Wikipedia, the AIA Tampa Bay tour, the venue's page); the Brown Store at White Oaks, New Mexico (Legends of America, New Mexico Ghost Towns, OpenStreetMap position); Zollicoffer's Law Office in Henderson, North Carolina (Register record and the state's copy of the form, files.nc.gov VN0013). On the map already: Fourteen Foot Bank Light, the Galveston Causeway, and the Lee House lead at Lost River (it is the lee-cabin-lost-river entry; moving that pin is a job for a pins session, not done here). Dropped: St. Francis Hospital, Wichita, a working modern hospital with no early building named. Nosource: Hotel Jefferson (South Bend), Webster School (New Haven) and H. Sophie Newcomb Memorial College (New Orleans): no page read identifies the building the video meant. Not checked: anything on the ground; whether Zollicoffer's office is still a law office (the form is of 1978); who owns the Brown Store; red brick on the law office (left '?'). Pins: the Cedar Forest Lodge pin is an area pin (the building under it was not confirmed as the lodge, and no parking lot showed at the mapped spot, so no trailhead point was given); the other four sit on their buildings on the aerial.

Hesitations: the Hastings lead named two listings; the Hastings Community Center (07000057) was demolished in 2019 (Wikipedia; Abandoned Florida), so only the high school was added. The Hastings form gives the finish as December 1924 in its history and 1925 in its summary: both are in the entry and the dates row, conf='mixed'. The Newcomb lead could be the 1886–1918 campus or a building of the Broadway campus; with nothing to tell which, it was closed as nosource rather than guessed.

## Leads
Places you read about and could not finish. One row each; delete the example row. Leave the table header.

| Place | Where | What is known | What is missing |
|---|---|---|---|

## Tips
- `form.py 95001274` (Cedars of Lebanon) fetched an unreadable scan, but a web search turned up a second npgallery copy of the same form with a good text layer (GetAsset/9ec49a43-aaec-496b-b253-31159855334d): when the form is gibberish, search for the listing's name and try the other npgallery asset.
- North Carolina's own Register copies are at files.nc.gov/ncdcr/nr/<county code><4 digits>.pdf (VN for Vance); `page.py -g '<name>'` across a dozen numbers finds a listing in a minute.
