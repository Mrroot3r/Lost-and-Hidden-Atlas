# Brick run, December 1, 2026 (bricks_wvyt)

Scheduled brick job (job 6). Places came from `brick.py list` (two draws of 40); about 35 were tried one at a time with `brick.py look`, and every answer comes from a photograph opened and looked at. No source was used for what a place is built of, and no fire brick was recorded. For four places whose only Wikipedia link is a list of Carnegie libraries, the list's own row for that library was read to find its picture, and that picture was given to `look` by address. Wikimedia refused pictures (HTTP 429) three times in a row at the end, after a minute's wait each time, so the run stopped there as the job asks. About 35 minutes of work.

- Recorded: 18 places.
  - yes: 7. some: 3. no: 8.
  - Colour: red 10, buff 1, none 7.
- Left unset: the places listed under "Where I hesitated", and the rest of the two draws that were not reached.

## Where I hesitated

- **sd-state-penitentiary-old-buildings** (no, none). The walls read as large rock-faced pink stone blocks, not brick; the article does not say what they are built of.
- **homer-village-green** (some, red). The place is the green and the old village district; the picture shows one district building, the Jebediah Barber building, in red brick.
- **central-city-opera-house** (some, red). Stone front and side; red brick shows only at the top of the side wall. The 1982 picture is the only one.
- **emma-willard-school-mount-ida** (some, red). Grey stone buildings; the red brick is the chimneys.
- **mount-pleasant-carnegie-library-ut** (yes, red). Dark red-brown brick; read as red-brown, not "dark".
- **duffield-branch-detroit-carnegie** (no, none). Stone front and the visible side; the back is not seen.
- **racine-uptown-carnegie-branch.** Sunset light makes the brick brown-orange; red or dark cannot be told. Left unset.
- **bascom-hall-madison.** Aerial at sunset; tan walls with no red brick, but stone or buff brick cannot be told, and the tool wants a colour. Left unset.
- **farview-state-hospital-pa.** The picture is from a road, too far off to tell brick. Left unset.
- **sutro-tunnel-nv.** The portal is painted white; what is under the paint cannot be seen. Left unset.
- **gay-city, fort-pickering-salem, broadway-cemeteries-galveston.** The picture shows one stone foundation, one stone bunker, or marble monuments; each place is a whole village, fort and lighthouse, or cemetery. Left unset.
- **old-st-stephens-al, old-cahawba, virginius-island-ruins-harpers-ferry, haskell-institute-campus-lawrence-ks, davis-mine, mount-tom-ski, kokernot-field, erie-lock-52-port-byron.** The picture is of another building, an 1864 view, a logo, mine drainage, an aerial, the field, or the inside of the lock. Left unset.
- **ruby-roadhouse, parsons-state-hospital-ks.** The article names no picture. Left unset.
- **temple-beth-el-hornell, commandants-office-navy-yard-dc.** Wikimedia refused the picture. Left unset.

## Not finished

Nothing started and left half done.

## Tips for the next session

- A "List of Carnegie libraries in <state>" article holds each library's own picture in its row: read the article's wikitext (`action=raw`), find the row by the town's name, and give `brick.py look <id> "https://commons.wikimedia.org/wiki/Special:FilePath/<file>?width=960"`. Found this way: Smiley Branch (Denver), Huntsville MO, Duffield (Detroit), Racine Uptown. No row picture was found by town name for Fayette IA, Darlington SC, Locust Point (Baltimore) or Wayne NE.
- A `look` that runs past a minute is the tool waiting out refusals; count it as one.
