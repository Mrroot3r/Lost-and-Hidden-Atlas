# Brick run, December 2, 2026 (bricks_zxcr)

Scheduled brick job (job 6). Places came from `brick.py list` (one draw of 40, then one of 150 filtered to places with their own Wikipedia article); about 35 were looked at one at a time with `brick.py look`, and every answer comes from a photograph opened and looked at. Wikimedia refused pictures (HTTP 429) often, twice two in a row but never three, so the session spaced its fetches 45 seconds apart and stopped at about 45 minutes.

- Recorded: 18 places.
  - yes: 9. some: 4. no: 5.
  - Colour: red 13, buff 2, none 3.
- Left unset: the places below, and the rest of the two lists (not looked at).

## Where I hesitated

- **milton-town-house, lasell-hall-schoharie** (some, red). Clapboard buildings; the only red brick is the chimneys, recorded as "some" because the guide counts a chimney.
- **debs-house-terre-haute** (some, red). Clapboard house; porch piers, porch wall and chimney of red-brown brick.
- **st-pauls-episcopal-tombstone** (some, red). The bell tower is red brick; the nave front is cream stucco.
- **beaumont-hotel-ouray** (yes, red). The brick is a light, pinkish red; taken as red, not buff.
- **st-peters-episcopal-sheridan-wy** (yes, red). Photographed in low evening light, which warms the colour; the brick is plainly red all the same.
- **knoxville-iron-company-nail-factory-the-foundry** (yes, red). Red-brown brick, on the brown side.
- **m-street-high-school-dc** (yes, red). Even, deep red; the brick coursing is not sharp at the picture's size, but it does not read as paint.
- **mackenzie-house-toronto** (no, buff). The red brick at the left of the picture is the building next door.

## Looked at and left unset

- **victoria-city-hall, st-francis-street-methodist-mobile.** Walls of one even red (or red-brown) with white trim: they may be painted brick, so not settled.
- **wayside-concord.** Clapboard house; the chimneys are red but look painted.
- **lee-hall-mansion-newport-news** (sepia photograph) and **basilica-immaculate-conception-natchitoches** (black-and-white HABS photograph): brick, but its colour cannot be seen.
- **boonton-ironworks-ruins.** Stone arches; the brick round the drainage pipe is blackened and wet, its own colour not settled.
- **land-title-building-philadelphia.** The photograph shows the pale 1902 tower; the 1897 building beside it is not seen well enough.
- **brigham-hall-canandaigua-ny.** Stuccoed or painted walls; the chimneys are backlit.
- **slaughter-ranch-az.** Stone outbuildings and a plastered house; only part of the ranch seen.
- **the-bells-brenton-point, roman-bath-house-berkeley-springs, greenwood-smelter-stack, glen-haven-village-sleeping-bear, fairbank-az, jackson-barracks-powder-magazine, lexington-cemetery-gatehouse, brotherhood-winery, adrian-carnegie-library-museum, jackson-sanatorium-dansville.** The article's pictures show the park, the town, a sign, a newer building or an old drawing, not this place.
- **judge-louis-gates-house-kck.** The article's one picture file answered 404.
- **leland-hotel-springfield-il, stissing-house-pine-plains.** The article names no picture.
- **antlers-guard-station, connecticut-river-museum-essex.** Refused (429) and not tried again.

## Tips for the next session

- Places whose Wikipedia link is a list ("List of Carnegie libraries in …") or a town, park or district article seldom give a picture of the place; filter them out of `brick.py list` before starting.
- Wikimedia was refusing often this morning; 45 seconds between fetches kept it from refusing three in a row.
