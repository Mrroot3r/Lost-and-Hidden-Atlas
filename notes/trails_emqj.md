# trails_emqj: trail lengths read through the owner's Chrome (December 23, 2026)

A scheduled "trails" run (job 15). No new places, no pins, no place text. One file of facts: `tools/facts_emqj.py`, eleven hikes.
Every page was read in one tab of its own, text only; nothing was typed, clicked through or downloaded. No site showed a robot check.

## Pages tried

| Place | Page | Opened? | Recorded |
|---|---|---|---|
| au-sable-light-station-grand-marais | nps.gov/piro/planyourvisit/au-sable.htm | yes | 1.5 mi one way ("It is a 1.5 mile walk (one way) to the lighthouse"); the page gives the route no trail name |
| trenton-falls-hotel | trentonny.gov/ , then its "Trenton Falls Scenic Trails" page (trentonny.gov/trenton-falls-scenic-trails/) | yes, both | Trenton Falls Scenic Trail, primary trail: 1 mi one way ("approximately 1 mile long", entrance/parking to the dam overlook) |
| lidar-south-road-house-site | mass.gov/locations/monroe-state-forest | yes | Looked: no trail length, nothing about South Road |
| rock-pond-graphite-mine | dec.ny.gov/places/pharaoh-lake-wilderness | yes | Looked: gives the trails in pieces, no one length to the mine |
| new-manchester-mill | gastateparks.org/SweetwaterCreek , then its trails page (gastateparks.org/SweetwaterCreek/Trails) | yes, both | Red (History) Trail (red blazes): 0.5 mi one way to the mill |
| rubicon-point-light-lake-tahoe | parks.ca.gov/?page_id=505 | yes | Looked: no length for the walk to the light |
| ramtail-factory-foster | landandwaterpartnership.org/documents/Hopkins.pdf | opened as a PDF with no readable text | Later |
| mine-hill-roxbury | roxburylandtrust.org/mine-hill-preserve (now leads to a 2024 event page), then the site's "Mine Hill" page (roxburylandtrust.org/preserve/mine-hill/) | yes, both | trail name "Blue loop trail"; Looked: no length for it |
| glastenbury | none: its one link is Wikipedia | not tried | Later |
| lidar-coakley-road-house-site | none: its one link is the USGS map viewer | not tried | Later |
| pahaquarry-copper-mine | none: its one link is Wikipedia | not tried | Later |

## For a person to look at

- **new-manchester-mill**: the park gives the Red Trail as "1 mile one way" and puts the mill "after half a mile". The half mile was recorded, because it is the walk to the ruins; the whole trail's mile is in the "how".
- **trenton-falls-hotel**: the town's page says the trails are owned by Brookfield Energy and open to the public two weekends a year only (in 2026: October 17 and 18). The place's access line may want to say so if it does not.
- **rock-pond-graphite-mine**: the DEC page's Hiking part is folded shut; its text was read without opening it, and each line came cut short at about 100 characters. It gives the Rock Pond Trail as "a 1.9-mile loop trail on the shores of Rock Pond" and the Rock Pond Connector Trail as leaving the Clear Pond Trail "approximately 1.7 miles from the Clear Pond Trailhead" and running 0.3 mi(les). The pieces were not added up by hand. A person reading the whole Hiking part could settle the trail's name and whether the page gives a length to the pond.
- **mine-hill-roxbury**: the place's link roxburylandtrust.org/mine-hill-preserve no longer leads to the preserve's page; the page is now roxburylandtrust.org/preserve/mine-hill/. It says "four miles of hiking trails" in all. The event page's "approximately 3 miles" is one day's guided hike and was not used.
- **mass.gov, roxburylandtrust.org, dec.ny.gov, gastateparks.org** each offer a trail map as a PDF download; none was opened (the job downloads nothing).
- Glastenbury, Pahaquarry and the Coakley Road house site have no link to a page of the land's manager, so a run that goes only to a place's own links can never read one. Adding the manager's page to each place's sources (Green Mountain National Forest; the National Park Service's Delaware Water Gap; the state forest at Otselic) would let a later run try. Five of the next eight hikes on the list are in the same position.

## Parking points

None of the eleven has a parking point yet, so no two ruins on one trail were found with different ones.

## Tips for the next run

- nps.gov, trentonny.gov, mass.gov, dec.ny.gov, gastateparks.org, parks.ca.gov and roxburylandtrust.org all opened in the browser at the first try.
- The value of `trail_look` must be short; the long account goes in the last argument.
