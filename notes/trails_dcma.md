# trails_dcma: trail lengths read through the owner's Chrome, December 22, 2026

A scheduled "trails" run (PROMPTS.md, job 15). No new places, no pins, no place text: only `tools/facts_dcma.py`.
Fifteen hikes from `facts.py hikes` were worked. Every page was read in one tab of its own, read only, and the tab was closed.

## Pages tried

| Place | Page | Opened? | Recorded |
|---|---|---|---|
| kaymoor-mine-ruins | nps.gov/neri/learn/historyculture/visiting-kaymoor.htm | yes | Kaymoor Miners Trail, 0.5 mi one way (to the mine site; the page gives no climb) |
| johnson-lake-mine-great-basin | nps.gov/thingstodo/hike-johnson-lake-snake-creek.htm | yes | 8 mi, 2,520 ft; no `trail_way`, see below |
| princeton-ski-bowl-bearpen-mountain | dec.ny.gov/places/bearpen-mountain-state-forest | yes | Looked: no designated trails, no length |
| f94-crash-quabbin | mass.gov/locations/quabbin-reservoir | yes | Looked: no trail named from Gate 40, no length |
| gettysburg-quarry-dorset | dorsetvt.org/hike.html | yes | Blue trail, 0.45 mi one way, 800 ft |
| diamond-hill-ski-area | cumberlandri.gov/303/Diamond-Hill-PDF | no: loaded but gave no text (a PDF or an image) | Later |
| hotel-kaaterskill | none of its links is the manager's | not tried | Later |
| payne-bluff-ks-trail | none of its links is the manager's | not tried | Later |
| hopewell-furnace-struthers | none of its links is the manager's | not tried | Later |
| lewis-mill-telluride | none of its links is the manager's | not tried | Later |
| elkhorn-ranch-roosevelt | nps.gov/thro/planyourvisit/elkhorn-ranch-unit.htm | yes | Mowed pathway, 0.7 mi one way |
| diamond-head-fire-control-station | dlnr.hawaii.gov/dsp/parks/oahu/diamond-head-state-monument/ | yes | Diamond Head Summit Trail, 0.8 mi one way, 560 ft |
| washington-monument-boonsboro | dnr.maryland.gov/publiclands/Pages/western/washington.aspx and its Hiking page | yes, both | Looked: no length |
| fort-pillow-earthworks | tnstateparks.com/parks/fort-pillow | yes | Looked: no trail named, no length |
| queens-castle-fossenvue-lodi | fs.usda.gov/r09/gmfl/recreation/caywood-point | yes | trail name "Fossenvue Trail"; Looked: no length |

Eleven pages opened (ten addresses the tool listed and Maryland's Hiking page, linked from the park page); one did not.
No site showed a robot check, a sign-in or a permission request. No page said anything addressed to a reader's assistant.

## For a person to look at

- **Johnson Lake** has a length and a climb but no `trail_way`: the Park Service's page says "Distance: 8.0 miles" and does not say
  whether that is one way or round trip. Check how the place page words it; if a length with no way reads badly, somebody who
  knows the trail should settle it from another Park Service page.
- **Kaymoor**: the 0.5 mi is to the mine site on the bench. The coke ovens and Kaymoor Bottom are 821 wooden steps further down
  (the page's words, kept in the fact's "how"); the page gives no length for the steps.
- **Maryland's Hiking page** was reached at an address worked out from the park's History page address, because the reading tool
  gives a page's words and not its links. It was the park's own Hiking page, linked from the park page.
- **Fort Pillow**: the park page has a "Hiking" activity link that was not opened (its address was not known). A later run or a
  person could read it; the row says "Looked", so `facts.py hikes --looked` lists it.
- **Four places have no link to whoever manages the land** (Hotel Kaaterskill: New York DEC, North-South Lake; Payne Bluff;
  Hopewell Furnace, Struthers; Lewis Mill, Telluride). Adding the manager's page to their links is a change to the place lists,
  which this job does not make.
- **dorsetvt.org/hike.html** also gives lengths for Freedley Quarry (1.25 mi, 500 ft), Lower Prince Quarry, Klondike Quarry,
  Gilbert Lookout, the Pinnacle tower and Dorset Peak, should any of them be on the map or added.

## Parking points

No two of these fifteen are ruins on one trail with different parking points; nothing to report there.

## Checked

The full build (`tools/all.sh`) passed, `check.py` found 0 errors, and the phone-size smoke test passed on the workspace build with gettysburg-quarry-dorset (no page errors).
