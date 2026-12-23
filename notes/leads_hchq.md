# leads_hchq: Leads settled: Bellefonte iron houses, Orient, Greenport
state: New York, Pennsylvania, Washington
region: nyc, pac, wa
date: 2026-12-23
places: 5
file: data_leads_hchq.py

## What this batch is
A scheduled leads run (December 23, 2026). Sixteen leads were handed out by `leadq.py next 16`; all sixteen were settled or put back: 3 added (5 places), 2 on the map, 1 gone, 2 dropped, 5 nosource, 3 later, 0 not reached.

Added: Logan Furnace Mansion, Harmony Forge Mansion and the Bellefonte Forge House near Bellefonte, Pennsylvania (one lead, closed with the Logan Furnace id), from their Wikipedia articles and the Park Service records (no form is digitized for any of the three). The First Thought fire lookout cab in the Orient Community Park, Washington, from a history of Washington's fire lookouts (willhiteweb.com) and a Waymarking page (the lead's coordinate is the park in Orient, not the mountain); `conf='mixed'` because no page of the club or the town was read and its opening times were not checked. The Greenport Village Historic District as a town entry, from Wikipedia and the Park Service record (listed September 13, 1984 by the record; Wikipedia says 1986: both given); the nomination itself could not be had (no Park Service file; New York's own file name answered nothing), so its best buildings are not named beyond those already on the map.

Not checked: anything on the ground; whether the three Pennsylvania houses can be seen from the road; Harmony Forge Mansion's walls; the pins of Harmony Forge Mansion and the Bellefonte Forge House are `area` (the first fell on a field, the second's Wikipedia point on an industrial yard; the second is now the address lookup of 4098 Axemann Road, and neither house could be picked out on the aerial). Logan Furnace Mansion's pin is on a small building among larger ones and was not confirmed as the house. No picture was found for the Orient lookout (the one Commons candidate near it is a gold specimen; its preview did not load, and the file's title and description settled it). Wikipedia did not answer the picture finder for the places with articles.

Outcomes in `tools/lead_hchq.py`:
- On the map: Colvin Covered Bridge (`colvin-covered-bridge-schellsburg`); Red Covered Bridge, reopening (`red-covered-bridge-princeton-il`: the repairs run to June 2027, so the access line still stands).
- Gone: Aeneas Mountain Lookout (bulldozed November 2024; Forest Fire Lookout Association's Washington report for 2024 and TrailChick).
- Dropped: Mausert's Camp ruins (a 1970s camp by the lead's own row); the rock list (Wolf Rocks … Spy House), left out on purpose by the session that wrote it, the Spy House being on the map already as the Seabrook-Wilson House.
- Nosource: the second Conecuh tower (Wikipedia names only Open Pond); Green Ridge fire tower (Ohio's Pike State Forest maps mark no tower, and no page says it can be visited); Liberty Hall / Littrell House, Moulton (the Alabama Register list gives a line only); Charlon House, Glen Cove (only real-estate listings); Bond District homestead (the Kohala Institute's address now carries an unrelated gambling site, so no manager's page for access).
- Later: Science Hill fire tower (school newsletters and minutes answered 404); Goff, Way and Brand warehouse (no Park Service record; New York's file answered 404); the four Tulare County lookouts (Sequoia National Forest pages answered 403).

Where I hesitated: the PA lead covers three houses and could close with only one id; all three were added. First Thought rests on two hobby pages, hence `conf='mixed'`. Green Ridge could have been `later`, but the pages that were read (the state's own forest maps) opened and say nothing, so it is `nosource`.

## Leads
| Place | Where | What is known | What is missing |
|---|---|---|---|
| Kohala Institute's Bond Homestead (Grace Center) | Kapaau, HI (20.2258, -155.7925) | Register form 78001016 describes the homestead; Images of Old Hawaii says it was restored by the Kohala Institute | A page of whoever runs it now that gives access or hours (kohalainstitute.org is no longer theirs) |

## Tips
- kohalainstitute.org has lapsed and now shows a gambling page: do not cite it.
- The Sequoia National Forest's recreation pages (fs.usda.gov/r05/sequoia/...) answer 403 to `page.py`.
- `wiki_raw.py` and `page.py` both found no article "Science Hill (New York)", though a web search lists it: the search index is stale.
