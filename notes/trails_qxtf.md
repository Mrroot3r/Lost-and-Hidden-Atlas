# trails_qxtf: trail looks through the owner's Chrome, December 23, 2026

A scheduled "trails" run (job 15). No new places, no pins, no place text: ten `trail_look` rows in `tools/facts_qxtf.py`. No hike got a length.

## Pages tried

| Page | Opened? | What was recorded |
|---|---|---|
| dec.ny.gov/places/sundown-wild-forest | yes, in part | `vernooy-mill-vernooy-kill-falls`: Later. The page has a "Vernooy Kill Falls" paragraph folded under "Hiking". The browser's window was minimised and gave folded text only as its first words ("A snowmobile-equestrian-multiple use trail starts at the trailhead on Upper Cherrytown Road…"); no length could be read. |
| dec.ny.gov/places/mallet-pond-state-forest | yes | `lidar-mallet-pond-rossman-road-pits`, `lidar-mallet-pond-north-road-pit`, `lidar-mallet-pond-lane-end-pit`: Looked. Under Hiking the page says "There are no designated or marked hiking trails". |
| openspace.org/preserves/pulgas-ridge | yes | `hassler-health-farm-pulgas-ridge-ca`: Looked. Six miles of trails in all; no length for any one trail. |
| nyc.gov/assets/dep/downloads/pdf/recreation/area-maps/Bramley_Mountain.pdf | opened, not readable | `bramley-mountain-quarry`: Later. A PDF map; the browser returned no text. |

No page was opened for four places, because none of their links is a page of the land's manager; each is recorded as Later:
`iron-hill-ore-pits` (Wikipedia, two marker pages, a Delaware Greenways map of Rockwood), `stage-harbor-light-chatham` (Wikipedia, Lighthouse Friends, a lighthouse list), `lidar-savoy-mountain-walled-lane-pit` and `lidar-savoy-mountain-tannery-brook-pit` (the USGS map viewer only).

No site showed a robot check. No page told the session to do anything.

## For the next session

- DEC's "places" pages keep each activity's detail folded. The browser's text reader leaves folded text out, and with the window minimised it comes back cut to about 100 characters. The Sundown page very likely gives a length for the Vernooy Kill Falls trail: a session with a person present can read it with the web fetch tool.
- A PDF map opened in Chrome gives no text this way. Bramley Mountain's trail is described on the fire tower group's and the Catskill Mountain Club's pages, which are on the place's links but are not the land manager (New York City DEP), so they were not used.
- Places whose links hold no manager's page (lidar finds with only the map viewer, Iron Hill, Stage Harbor) cannot be done by this job as it is written; they need a link to the forest's or park's own page added first.
- Parking points: the three Mallet Pond pits share one parking point, and the two Savoy Mountain pits share one. No ruins on one trail with different parking points were seen in this batch.
