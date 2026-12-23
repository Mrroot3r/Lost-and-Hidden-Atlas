# trails_tqvb: trail lengths for hikes, read through the owner's Chrome (December 23, 2026)

A scheduled "trails" run (PROMPTS.md, job 15). Ten hikes from `facts.py hikes 10`; the file is
`tools/facts_tqvb.py`. No places, pins or text were changed. One tab of the run's own, read only, closed at the end.

## Pages tried

| Place | Page | Opened? | Recorded |
|---|---|---|---|
| cold-springs-station-nv | nps.gov/places/cold-springs-pony-express-station.htm | yes | `trail_len` 2 mi, `trail_way` round trip ("a two-mile round-trip hike ... starting from Cold Springs Day-Use Area"). The page is the National Park Service's for the Pony Express National Historic Trail; it says the land is managed by the Bureau of Land Management. It names no trail. |
| hotel-basin-monte-sano-huntsville | landtrustnal.org Monte Sano Nature Preserve page | yes | `trail` High Trail; Looked: the page gives the whole High Trail as 3.33 mile, not the walk from the Three Caves trailhead to the hotel's remains, so no length was recorded. The trail map (a PDF) was not opened. |
| lidar-mallet-pond-old-road-pit | dec.ny.gov/places/mallet-pond-state-forest | yes | Looked: names no trail, gives no length |
| glen-mining-paint-works-johnsburg | dec.ny.gov/places/wilcox-lake-wild-forest | yes | Looked: lists parking areas and trails by name, no lengths, no mention of the paint mine or Huckleberry Mountain |
| high-falls-philmont | clctrust.org/public-conservation-areas/high-falls/ | redirected | Later: the address now lands on the Columbia Land Conservancy's front page at columbialand.org, which shows no High Falls page. scenichudson.org's High Falls page opened (not the manager; no trail length). |
| great-swamp-fight-monument, cima-park-fire-guard-station, wickahoney-stage-station, lidar-exeter-forest-track-house-site, eagle-lake-locomotives | none | not tried | Later: the place's links hold no page of whoever manages the land |

Six pages opened, none refused; no site showed a robot check. No page told the reader to do anything.

## For the next session or a person

- The Columbia Land Conservancy moved from clctrust.org to columbialand.org: the High Falls place's link is dead, and a new address for its page would let the length be read.
- Five of the ten have no manager's page among their links, so this job can never settle them as it stands: a link to the manager's page (Coronado National Forest for Cima Park, the Bureau of Land Management for Wickahoney, the Allagash Wilderness Waterway for Eagle Lake) would have to be added to the place first.
- The land trust's page shortens its text for the page reader; `get_page_text` returned only the events block there, and the page's outline had to be read instead.
- No two ruins on one trail with different parking points were met.
