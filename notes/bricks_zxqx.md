# Brick run, December 3, 2026 (bricks_zxqx)

Scheduled brick job (job 6). Places came from `brick.py list` (one draw of 40, then three more draws filtered to places with their own Wikipedia article); about 55 were looked at one at a time with `brick.py look`, and every answer comes from a photograph opened and looked at. Wikimedia refused pictures (HTTP 429) four times, twice two in a row but never three; the session waited a minute or more after each and stopped at about 30 minutes of looking.

- Recorded: 29 places.
  - yes: 9. some: 6. no: 14.
  - Colour: red 15, buff 1, dark 1, none 12.
- Left unset: the places below, and the rest of the lists (not looked at).

## Where I hesitated

- **wells-inn-sistersville** (yes, red). Old survey photograph taken at dusk; the brick is a deep, even maroon-red. Brick coursing shows at the corners and it does not read as paint, but a fresh daylight picture would settle it better.
- **maquoketa-carnegie-library-ia** (no, dark). Brown brick by its own colour, not red.
- **adirondac-upper-works** (some, red). The 1854 furnace is dark stone; only the brick top of the stack is red.
- **roxbury-fish-hatchery, point-lookout-light, lincoln-house-dennysville** (some, red). Clapboard or white-painted buildings; the only red brick is the chimneys, counted as "some" as the guide says.
- **salisbury-house-des-moines** (some, red). Red brick wings beside a flint-and-stone centre: part, not the main thing.
- **norman-studios-jacksonville** (no, none). The picture shows the main studio building only (clapboard); the other buildings of the complex were not seen.
- **oheka-castle, dundurn-castle, old-mississippi-state-capitol, fairmount-water-works-philadelphia** (no, none). Pale stone or rendered walls; no brick to be seen. Brick could lie under render, but none shows.
- **us-courthouse-tampa-1905** (no, buff). Tan brick between white marble.

## Looked at and left unset

- **victoria-city-hall, mellenville-station.** Red walls of one even colour; they may be painted brick (Mellenville shows fresher red patches), so not settled. Victoria City Hall was also left by the run of December 2.
- **magnolia-grove-greensboro.** No red brick, but the white walls could be painted brick or render, and the tool needs a colour; left unset.
- **sherwood-jayne-farm-east-setauket, creekwood-creekstand.** Wooden houses; a chimney top too small to judge, and a red brick front walk; not settled as "none".
- **lime-rock-kilns.** The picture shows one outer stone wall of one kiln only.
- **boonton-ironworks-ruins.** The brick round the drainage pipe is blackened and wet; its own colour not settled (as on December 2).
- **monastere-des-ursulines-quebec, basilica-immaculate-conception-natchitoches, lockville-dam-canal-powerhouse, pompion-hill-chapel, historic-locust-grove-louisville, smith-appleby-house.** Black-and-white or old photographs: brick may show, its colour does not.
- **capitol-theatre-rome.** Night photograph under the marquee lights; colour not reliable.
- **hotel-monteleone-new-orleans.** The picture shows only the pale lower storeys at the entrance.
- **three-squares-glens-falls.** The picture is the buff City Hall only, and the place is a whole district.
- **newmarket-stone-mills, charter-street-cemetery-salem, heritage-hall-cincinnatus, sioux-city-railroad-museum, furnace-grove-bennington, glen-haven-village-sleeping-bear, vale-cemetery-schenectady, st-charles-hall-carroll-college, fort-walla-walla-historic-district, island-pond-station, zion-episcopal-church-charles-town.** The article's picture shows another building, a locomotive, a path, a far view, a landscape or an old postcard, not this place as it stands.
- **lumberville-raven-rock-bridge, whitney-mansion-loudonville, eagle-bluff-lighthouse, hotel-hadley-siler-city.** The article names no picture.
- **presentation-of-our-lord-chapel-nikolai, swan-falls-dam-powerhouse** (refused twice, 429), **corn-palace-mitchell** (404). Not fetched.
- Carnegie libraries whose first link is a state list (Mount Ayr, Waveland, Osgood, Milford and others): the list has no picture of them. They need a picture from their own pages.

## Tips for the next session

- Filtering `brick.py list` to rows whose first link is a place's own Wikipedia article (not a "List of …") saves many fruitless fetches.
- Run `brick.py look` without piping into `head`: a cut pipe stops it before the picture is saved.
