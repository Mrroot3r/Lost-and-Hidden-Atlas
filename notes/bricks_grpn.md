# Brick run, December 1, 2026 (bricks_grpn)

Scheduled brick job (job 6). Places came from `brick.py list` (one draw of 40, then a second draw of 40 from which only places with their own Wikipedia article were taken); about 50 were looked at one at a time with `brick.py look`, and every answer comes from a photograph opened and looked at. Wikimedia refused pictures (HTTP 429) once early on, then three times in a row on grinter-place-kck after a refusal on bryant-building-kansas-city-mo, so the session stopped there at about 25 minutes, as the job says.

- Recorded: 29 places.
  - yes: 13. some: 5. no: 11.
  - Colour: red 18, none 7, buff 3, painted 1.
- Left unset: the places below, and the rest of the two lists (not looked at).

## Where I hesitated

- **buck-creek-school-perry-ks, thomas-moran-house-east-hampton, bacon-stickney-house-loudonville, frederick-douglass-cedar-hill** (some, red). Stone, shingled, clapboard and white-painted houses or schools; the only red brick is a chimney, recorded as "some" because the guide counts a chimney. At Cedar Hill the walls are painted white and what they are made of was not read in a source.
- **st-boniface-church-louisville** (some, red). Rock-faced stone front and tower; the nave's side wall is red brick.
- **bloomfield-carnegie-library-ia** (yes, red). Photograph taken at dusk; the brick reads red-brown, though "dark" was a passing thought.
- **rugby-great-northern-depot** (yes, red). The depot is seen at a distance along the platform; red-brown brick.
- **prince-of-wales-tower-halifax** (no, none). Rubble stone tower; a few reddish patches look like stone or patching, not brick.
- **first-national-bank-rochester, loews-state-theatre-providence** (no, none). Only the street fronts are seen (marble; cream terra cotta). The red brick buildings beside them in the pictures are neighbours. Side and back walls not seen.
- **santa-fe-union-station-galveston** (no, buff). Pale cream coursed facing that looks like cream brick; could be tile or terra cotta. Red it is not.
- **unity-chapel-spring-green** (no, buff). Shingled chapel; the chimney is buff or yellow brick.

## Looked at and left unset

- **blackhand-gorge-canal-lock.** The picture is the sandstone cliff of the gorge, not the lock.
- **milford-mine-memorial-park.** The picture is the trailhead sign board.
- **whiteface-memorial-highway-castle.** The picture is the road at Santa's Workshop, not the Castle.
- **fort-frederica.** The photograph shows only the tabby magazine; the town house ruins elsewhere on the site are not seen, so no answer for the whole place.
- **schoellkopf-power-station.** Distant view of the gorge wall; the ruins at its foot too far to judge.
- **lark-hall-lancaster-seminary.** A red brick Richardsonian building with a tower, captioned only "Lancaster Theological Seminary". It fits the place's description (round-headed entrance, half-round chapel) but the caption does not name Lark Hall; a next session could settle it from the SAH Archipedia page, which did not read here.
- **hunting-tavern-andes, rosewood-training-school-md, walter-williams-hall-columbia-mo, st-louis-carondelet-carnegie-library-mo, bucyrus-public-library-carnegie.** Their pictures come from a historic-district, campus or list article and do not plainly show this building.
- **cherokee-state-hospital-ia.** Only a 1915 postcard.
- **san-xavier-del-bac-mission.** White lime plaster all over; no red brick shows, but what is under the plaster was not read in a source, so no colour could be given and the tool needs one.
- **first-presbyterian-church-kamiah-id.** Wooden church; the outside chimney's material cannot be told in the blue-tinted slide.
- **basilica-st-john-baptist-canton, carnegie-building-rpi.** The article's picture answered 404 (a file name the tool could not fetch).
- **jedediah-strong-house-colonie.** The article names no picture.
- **bryant-building-kansas-city-mo, grinter-place-kck.** Refused by Wikimedia (429).

## Tips for the next session

- Places whose only Wikipedia link is a "List of …" or a historic-district article waste a fetch: the first picture is of some other building. Skip them, or find a picture on the place's own page first.
- `brick.py look` can run past two minutes while it waits on a refusal; give it a long time limit.
