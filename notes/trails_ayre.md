# trails_ayre: trail lengths for ten hikes (scheduled run, December 22, 2026)

What this is: job 15, "trails". Ten hikes handed out by `facts.py hikes 10`. The managers' web pages were read in a
browser, read only, in one tab opened for the job and closed afterwards; the one PDF among the places' links, which
the browser's text reader cannot read, was read with `tools/page.py`. No place, pin or place text was changed. The
pull request holds `tools/facts_ayre.py` and this note.

## Each page tried

| Place | Page | Opened? | Recorded |
|---|---|---|---|
| lehigh-canal-lock-22-mud-run | pa.gov … lehigh-gorge-state-park (Pennsylvania DCNR) | yes, browser; its Hiking section is folded shut and was not in the text | |
| lehigh-canal-lock-22-mud-run | pa.gov … lehigh-gorge-state-park/history | yes, browser | Looked: "more than 20 miles" of trail in the park, no length from Rockport to the lock |
| betatakin-navajo-national-monument | nps.gov/nava/planyourvisit/guidedtours.htm | yes, browser | (the ranger-led hikes: 3 mile or 5 mile round trip; kept in the how) |
| betatakin-navajo-national-monument | nps.gov/nava/planyourvisit/basicinfo.htm | yes, browser | Sandal Trail, 1.3 mi round trip (the walk from the visitor center lot to the overlook) |
| presidio-santa-cruz-de-terrenate | blm.gov/visit/presidio-santa-cruz-de-terrenate | yes, browser | 1.5 mi one way ("about 1.5 miles from the trailhead to the presidio"); the page names no trail |
| wakely-mountain-fire-tower | dec.ny.gov/places/moose-river-plains-complex | yes, browser; Hiking section read from the page's hidden elements | Wakely Mountain Trail, 3 mi one way, 1600 ft |
| azure-mountain-fire-tower | dec.ny.gov/places/debar-mountain-wild-forest | yes, browser; the same way | Azure Mountain Trail, 1 mi one way, 944 ft |
| bridge-a-249-cloudcroft-nm | fs.usda.gov/r03/lincoln/recreation/trestle-recreation-area | yes, browser | Looked: no trail named, no length |
| christman-sanctuary | nature.org … eny-christman-sanctuary (The Nature Conservancy) | yes, browser; Maps & Trails read from hidden elements, only the first 100 letters of each paragraph | Blue trail, 0.7 mi loop |
| broughs-tunnel-clifty-falls | in.gov … sp-CliftySP-BroughsFollyBrochure.pdf (Indiana DNR) | browser: no text from a PDF; page.py: yes | Trail 5 named; Looked: no length for the trail |
| keystone-arches | none tried: the place's only link is Wikipedia | | Later |
| kamananui-valley-road | none tried: the place's links are three newspaper archive pages | | Later |

Ten pages opened in the browser and one PDF with page.py; none failed. No site showed a robot check. No page told
the reader to do anything.

## What was not checked, and what a person should look at

- **christman-sanctuary**: the browser gave only the start of the sentence, "the Blue trail starts in the parking lot
  and follows a 0.7 mile loop, with an". What follows "with an" was not read, and whether the Blue loop is the trail
  that reaches the farm's remains was not checked. The Orange trail crosses the Bozen Kill with no bridge.
- **broughs-tunnel-clifty-falls**: Indiana DNR's brochure says "Due to large rocks falling at both entrances of the
  tunnel, the tunnel is closed for the safety of our guests." The place's write-up was not changed; somebody should
  see whether it says so.
- **betatakin-navajo-national-monument**: the length recorded is the Sandal Trail to the overlook, which is where the
  place's walk starts. The dwelling itself is reached only on a ranger-led hike (3 or 5 miles round trip, 700 ft).
- **lehigh-canal-lock-22-mud-run**: the park page's Hiking section was not read; it may give lengths between the
  access points.
- No two ruins on one trail with different parking points were met in this batch.

## Tips for the next session

- dec.ny.gov, fs.usda.gov, pa.gov and nature.org keep their trail text in sections that unfold on a tap, and the
  browser's page-text reader leaves those out. The `find` tool still lists the hidden elements ("text about <trail>
  length"), and `read_page` on the element's reference gives its first 100 letters, which for DEC is the whole of
  "extends N miles and climbs N feet". No click is needed. (blue-mountain-fire-tower, recorded as Later by
  trails_rqxm for this reason, can be read this way.)
- Screenshots do not work in the owner's Chrome when its window is hidden (they time out); do not rely on them.
