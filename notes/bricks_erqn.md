# Brick run, December 3, 2026 (bricks_erqn)

Scheduled brick job (job 6). Places came from `brick.py list` (one draw of 40, then two larger draws filtered to places with their own Wikipedia article); about 60 were looked up one at a time with `brick.py look`, about 20 seconds apart, and every answer comes from a photograph opened and looked at. Wikimedia refused a picture (HTTP 429) three times, never twice in a row. The session stopped at about 45 minutes.

- Recorded: 23 places.
  - yes: 8. some: 7. no: 8.
  - Colour: red 14, mixed 1, buff 3, painted 1, none 4.
- Left unset: the places below, and the rest of the lists (not looked at).

## Where I hesitated

- **lakeside-inn-mount-dora, hope-lutheran-westcliffe, hunters-home-park-hill, crescent-hotel-eureka-springs** (some, red). The only red brick is the chimneys; recorded as "some" because the guide counts a chimney. At Hunter's Home the chimneys are red-brown.
- **grafton-lime-kilns** (some, red). Stone kilns; red brick lines the arched openings at the base.
- **tumacacori-mission** (some, red). The church front is plastered adobe; the bell tower above it is bare red brick.
- **steamboat-house-new-iberia** (some, mixed). The walls are painted white; a stretch of bare red brick shows at the ground storey on one side and the front steps are red brick.
- **boone-county-courthouse-columbia-mo** (no, none). Limestone; the drum under the dome is brown and may be a different material: if it is brick the colour should be looked at again.
- **matewan-historic-district** (yes, red). A row of red brick blocks with one buff block among them.
- **trinity-chapel-morley** (no, none). The red trim is red stone, not brick.

## Looked at and left unset

- **richard-sparrow-house, billings-county-courthouse-museum-medora, nenana-depot.** Frame buildings; a chimney shows but too small or far to settle its colour.
- **old-presque-isle-light-presque-isle, detroit-observatory-ann-arbor, colton-carnegie-library-ca, germania-wine-cellars-hammondsport.** Whitewashed, stuccoed or plastered: no red brick shows, but what is under it (brick or stone) is not settled, so no colour.
- **fidelity-trust-building-portland.** Cream terracotta or stone, not settled which; no brick seen.
- **suzzallo-library-seattle.** Brick panels between stone buttresses, pinkish-brown at the picture's size: not settled red or buff.
- **potomac-mills-cement-mill-shepherdstown.** The picture shows one stone kiln, not the whole mill ruin.
- **pon-pon-chapel-ruins, montauk-clermont, ywca-building-akron, smith-appleby-house.** Black-and-white pictures: brick, or likely brick, but its colour cannot be seen.
- **upland-carnegie-library-ca, boutwell-auditorium-birmingham, island-pond-station, st-marks-light.** Only an old photograph or postcard.
- **york-redoubt, linlithgo-reformed-church-livingston.** The picture does not plainly show the place (Linlithgo's shows a frame building with a town-hall plaque).
- **washington-park-buried-brick-walk, carbide-willson-ruins, wasioja-seminary-ruins, sidney-pioneer-cemetery, dexter-asylum-wall.** The article's pictures show the park, a person, another building or a monument, not this place.
- **methodist-church-sandy-creek, fort-fred-steele, windfall-dutch-barn, reformed-dutch-church-latham, batchellerville-presbyterian-church.** The article names no picture.
- **mcconnell-mansion-moscow.** Refused by Wikimedia (429) twice.

## Tips for the next session

- Filtering `brick.py list --n 80` to rows whose first link is the place's own Wikipedia article (not a list, a town or a district) roughly doubles the hit rate.
