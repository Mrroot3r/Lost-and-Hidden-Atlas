# brick-xhfr: red brick for 22 places already on the map, 17 parked

A brick session (PROMPTS.md, job 6), started by a schedule. Each answer is from a photograph named by the place's Wikipedia article, fetched from Wikimedia Commons and looked at; the article's address is in each row of `source/tools/bricks_xhfr.py`. Where a picture plainly showed the walls, their material went in `source/tools/facts_tsnm.py` (the tool chose that file's name). No new places, no pins.

## Counts

- yes: 5 (all red)
- some: 2 (both red: red brick chimneys on wooden buildings, Constitution Hall in Lecompton and Ashcroft Manor)
- no: 15 (none 7, maybe 7, buff 1)
- parked (unsure): 17
- Colours over all: red 7, none 7, maybe 7, buff 1.
- Left unset (no usable picture in the article, the place's other sources not tried): reformed-dutch-church-latham, stamford-depot-catskill-scenic-trail, hedley-mascot-mine, wompatuck-bunkers (picture of a bird), norwich-dlw-gatemans-tower (picture of the courthouse), irving-house-new-westminster, house-1413-lafayette-lexington-mo, joachim-staats-house, riverwood-mansion-nashville, green-corners-schoolhouse-glenville, providence-lock-44-ludwig-mill (picture of the canal-boat mules).

## Hesitations

- `marquette-harbor-light`: recorded no / maybe. Both aerial photographs show the keeper's house an even bright red with no courses to be seen, which reads as paint over the walls. A close photograph could show whether it is painted brick (still no) or bare red brick (yes).
- `temple-bnai-israel-natchez`: the brick is a tan-brown; recorded no / buff. It could be argued as dark.
- `boardwalk-hall-atlantic-city`, `union-station-kc`, `fine-arts-building-los-angeles`, `ricks-memorial-library-yazoo-city`: pale facings that may be buff brick, terracotta or stone from the distance of the picture; no / maybe.
- `thomas-county-courthouse-thomasville`, `monterosa-warrenton`: smooth painted or stuccoed walls with no courses; no / maybe.
- `roebling-delaware-aqueduct`: the aqueduct is stone and wood; the toll house in the entry's name shows only far off. Recorded no / none.
- `glessner-house-chicago`: parked rather than answered. The small aerial view shows the grey stone street fronts, but the courtyard walls are too small and shaded to tell their material.
- `franklin-square-theatre`, `old-akron-post-office-art-museum`, `orient-state-institute-oh`: the pictures show modern additions or gatehouses, not the old building; parked.
- `mordington-frederica`, `st-thomas-church-bath`, `burnside-plantation-williamsboro`, `shew-house-fish-house`, `lockville-dam-canal-powerhouse`: black-and-white pictures only; parked. Mordington and St. Thomas are plainly brick, colour unknown.
- `fort-reno-ok`, `fort-supply-ok`, `dwight-mission-marble-city`, `liberty-downtown-historic-district`, `bayhorse`, `jaffrey-center-meetinghouse`, `sioux-city-railroad-museum`, `pioneer-village-salem`: one building of several, another building, a locomotive, a filtered picture or a postcard interior; parked.

## Tips

- Wikimedia asked for waits of 13 to 49 seconds on about half the fetches; one command at a time never got a refusal.
