# trails_rcjj: trail lengths for ten hikes (December 22, 2026)

A scheduled "trails" run (job 15), reading through the owner's Chrome under the rules of job 13: one tab of its own, read only, closed at the end. No new places, no pins, no place text. The pull request holds `tools/facts_rcjj.py` and this note.

`facts.py hikes 10` handed out ten hikes. Five got a length, four were looked at and give none, one is "later".

## Pages tried

Ten pages, all ten opened. No site showed a robot check, asked for a sign-in or told the session to do anything.

| Place | Page | Opened? | Recorded |
|---|---|---|---|
| loon-lake-mountain-fire-tower | dec.ny.gov, Debar Mountain Wild Forest | yes | Loon Lake Mountain Trail, 2.8 mi one way, 1,600 ft climb ("extends 2.8 miles and ascends 1,600 feet from the trailhead to the summit") |
| snowy-mountain-fire-tower | dec.ny.gov, Jessup River Wild Forest | yes | Snowy Mountain Trail, 3.8 mi one way, 2,000 ft climb ("ascends 2000 feet and 3.8 miles from the Snowy Mountain Trail Parking Area to the fire tower") |
| onteora-lake-bluestone-quarries | dec.ny.gov, Bluestone Wild Forest | yes, in part | Later: the Hiking section is folded shut and only its first hundred letters could be read ("roughly 29 miles of trail, much of which is built for mountain bi…") |
| st-thomas-nv | nps.gov, Hike the St. Thomas Trail | yes | St. Thomas Trail, 2.5 mi round trip, 85 ft ("Distance: 2.5 miles round trip"; "Elevation Gain: 85 ft. elevation change") |
| fort-bowie-az | nps.gov/fobo, Places To Go | yes | 3 mi round trip ("the three miles round trip to the ruins and back to your car"); the page gives the trail no name, so none is recorded |
| pulaski-tunnel-wallace | fs.usda.gov, Pulaski Tunnel Trail | yes | Pulaski Tunnel Trail (Trail 38), 4 mi round trip ("the four-mile round trip to the Pulaski Tunnel overlook"); no climb given |
| lidar-platte-falls-lane-end-farm-site | mdc.mo.gov, Platte Falls Conservation Area | yes | Looked: no trail named, no length |
| sams-point-berry-picker-shacks | parks.ny.gov, Sam's Point Area | yes | Looked: no trail length; a trail map PDF is linked, not opened |
| herrick-farm-duanesburg | schenectadycountyny.gov/nature | yes | Looked: only "over 2.75 miles of trails" for the two forests together |
| bear-mountain-monument | portal.ct.gov, Other State Parks and Forests (Mount Riga State Park) | yes | Looked: no length, only the way to the Undermountain Trail parking |

Not opened: the second NPS link for Fort Bowie (its hours page) and the Wikipedia, marker-database and hiking-site links, which are not the manager's pages.

## Not checked, and worth a person's look

- **The two DEC lengths are "one way" by the sentence's sense** (the trail "extends 2.8 miles … from the trailhead to the summit"; "3.8 miles from the … Parking Area to the fire tower"), not by the words "one way". Both quotes were read cut off at about a hundred letters; nothing after the cut is recorded.
- **Onteora Lake**: the rest of DEC's Hiking paragraph may or may not give the loop's length. A person can read it in a moment by opening the section.

## Tips for the next trails session

- **DEC pages (dec.ny.gov/places/…) open in Chrome, but each activity's text sits in a folded section** that the page-text tool leaves out, and clicking the heading did not change what it returned. The accessibility-tree reader shows the folded text, cut at about 100 letters a paragraph: ask the find tool for the trail's name, then read that element. That is enough where the sentence gives the miles early, and not where it does not (Bluestone).
- Screenshots timed out (the owner's Chrome window was not on screen), so everything was read as text.
- mdc.mo.gov's page-text result is only its hunting block; the "Things to Do When You Visit" list has to be read from the tree.

## Parking points

No two of these ten places share a trail, so there was nothing to compare.
