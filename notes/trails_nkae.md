# trails_nkae: trail lengths, read through the owner's Chrome (December 23, 2026)

A scheduled "trails" run (PROMPTS.md, job 15). No new places, no pins, no place text: only
`source/tools/facts_nkae.py`. Ten hikes from `facts.py hikes 10`; one got a length, two were
recorded as looked, seven as later.

## Pages tried

| Place | Page | Opened? | Recorded |
|---|---|---|---|
| boquillas-ore-tramway | nps.gov/places/marufo-vega-ore-terminal-trails.htm | yes | trail "Ore Terminal Trail", 8 mi, 800 ft. The page says "about 8 miles (13 km) in length" and does not say one way or round trip, so `trail_way` is left out |
| boquillas-ore-tramway | nps.gov/places/ore-tramway-wayside.htm | yes | nothing more (no length) |
| partridge-run-hill-farms | dec.ny.gov/places/partridge-run-wildlife-management-area | yes | Looked: parking areas listed, no length to the farm sites; only a 0.6 mile accessible interpretive loop at Boys Camp Road Extension |
| partridge-run-hill-farms | dec.ny.gov/places/partridge-run-state-forest | yes | same look; no length |
| glorieta-baldy-lookout-tower | fs.usda.gov/r03/santafe/recreation/glorieta-baldy-lookout | yes | Looked: no trail named, no length |
| skoki-ski-lodge | historicplaces.ca/en/rep-reg/place-lieu.aspx?id=2030 | yes | Later: the Register entry gives no length, and the place has no link to Banff National Park's own trail page |
| shannondale-springs-ruins | wvdnr.gov/wp-content/uploads/2022/11/ShannondaleSpringsWMA_11x17.pdf | opened as a drawn map, no readable text | Later |
| fort-sully-leavenworth-ks | home.army.mil/leavenworth/about/gate-information | no: Chrome showed its "Privacy error" page; left alone | Later |
| kaunolu-village | none of the manager's (links: gohawaii.com, Wikipedia); none opened | - | Later |
| otis-incline | none of the manager's (links: Scenic Hudson, Catskill Archive, a blog); none opened | - | Later |
| lidar-beaver-meadow-trail-house-site | none of the manager's (only the USGS old-map viewer) | - | Later |
| lidar-stowell-road-house-site | none of the manager's (only the USGS old-map viewer) | - | Later |

No site showed a robot check. No page told the session to do anything.

## For a person to look at

- **Glorieta Baldy Lookout**: the Forest Service's page carries the notice "Lookout is closed until
  further notice". The place's access line was not changed by this job; it may need that said.
- **Boquillas ore tramway**: the map will show 8 mi with no "one way" or "round trip", because the
  Park Service's page does not say which.
- Five of the ten hikes have no link to the land manager at all, so the browser has nothing to
  read for them. A link to the manager's page (DEC's Beaver Meadow State Forest page for the two
  Smyrna house sites, Kaaterskill Wild Forest for the Otis incline, Parks Canada's Banff page for
  Skoki) would let a later run settle them.
- None of the ten has a parking point (`th=`) yet, so there were no ruins on one trail with
  differing parking points to report.

## Not checked

The smoke test in a browser was not run by this session; `all.sh` built clean and `publish.sh`
ran `check.py` on the sources (0 errors).
