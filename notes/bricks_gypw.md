# Brick run, December 2, 2026 (bricks_gypw)

Scheduled brick job (job 6). Places came from one draw of 40 from `brick.py list`; 26 were looked at one at a time with `brick.py look`, and every answer comes from a photograph opened and looked at. For places whose only Wikipedia link is a list of Carnegie libraries, the picture was taken from that list's row for the town and given to `look` by its Commons address. Wikimedia refused pictures (HTTP 429) once early on, then three times in a row on the Davis Building (Dallas), so the session stopped there, at about 30 minutes.

- Recorded: 17 places.
  - yes: 5. some: 3. no: 9.
  - Colour: red 7, mixed 1, buff 1, none 8.
- Left unset: the places below, and the rest of the draw (not looked at).

## Where I hesitated

- **morris-carnegie-library-mn** (no, buff). Tan-brown brick over a darker brown brick basement; "buff" or "dark" was a close call, red it is not.
- **vincennes-carnegie-library** (yes, red). The walls are a mottled red-brown tapestry brick, darker than the plain red street wall in front.
- **akron-carnegie-library-in** (some, mixed). Buff brick walls; only the basement storey is red-brown brick.
- **rowe-farm-south-bethlehem, conrad-mansion-kalispell** (some, red). A clapboard house and a shingled house; the red brick is the chimneys (and the Rowe house's front steps), counted as "some" as the guide says.
- **tuxedo-station** (no, none). Smooth orange-red painted walls read as wood panels; no brick coursing seen.
- **hearthstone-castle** (no, none). Fieldstone throughout; a sliver at the bottom edge of the picture may be a later brick patch, not settled.
- **indian-mound-cemetery-romney** (no, none). Entrance arch and gravestones; nothing of brick seen.

## Looked at and left unset

- **cheyenne-depot.** The only picture is a train at the platform in 1976; the depot is barely in it.
- **horton-grove-stagville.** The article's picture is the Bennehan House, not the Horton Grove quarters.
- **brownington-congregational-church.** The district's picture is the Athenian Hall, not the church.
- **glen-haven-village-sleeping-bear.** A road view of the village; one picture cannot settle every building.
- **tonopah-mining-park-nv.** The park seen from far off across town.
- **federal-dam-troy-lock.** Concrete lock; the control house is painted grey and whether it is brick could not be seen.
- **fly-creek-cider-mill.** The article names no picture.
- **pendleton-carnegie-library.** The Indiana list has no picture in Pendleton's row.
- **davis-building-dallas.** Its picture was refused three times (HTTP 429).

## Tips for the next session

- `brick.py look` on a "List of Carnegie libraries in …" link always fetches the list's first picture (another town's library). Find the town's row in `research/wikiraw/List_of_Carnegie_libraries_in_<State>.txt` and give `look` the `Special:FilePath/<file>?width=960` address instead.
