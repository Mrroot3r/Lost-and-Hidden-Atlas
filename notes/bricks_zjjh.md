# Brick run, December 1, 2026 (bricks_zjjh)

Scheduled brick job (job 6). Places came from one `brick.py list --n 40` draw and were tried one at a time with `brick.py look`; every answer comes from a photograph opened and looked at. No source was used for what a place is built of, and no fire brick was recorded. Where the only Wikipedia link was a list article, the place's own picture was found by its row in the list's wikitext and given to `look` by address. Wikimedia refused (HTTP 429) six times; the session waited a minute or more after each, and stopped after three refusals in a row on one picture (Centralia), as the job says. About 25 minutes of work.

- Recorded: 11 places.
  - yes: 4. some: 2. no: 5.
  - Colour: red 6, mixed 1, buff 2, painted 1, none 2.
- Left unset: 9 places looked at (listed below), and the rest of the draw, not reached.

## Where I hesitated

- **croton-north-station** (some, mixed). The walls read tan-brown, not red; only the chimney is plainly red brick.
- **alma-carnegie-library-ne** (no, buff). Walls tan or light brown; the basement is a dark purple-brown brick that one could call red-brown.
- **attucks-school-kc** (yes, red). Very even dark red; mortar joints and slight variation show at close crop, so read as brick's own colour, but paint cannot be ruled out entirely.
- **eureka-carnegie-library-ut** (some, red). Red-brown brick sides; the front is pale tile or terra cotta.
- **melrose-plantation-la** (no, painted). Rear view of the main house; the ground storey and piers are whitewashed or painted brick.
- **mansfield-training-school-ct** (yes, red). Answer from the Knight Hospital, one building of the campus.
- **city-hall-district-rochester.** Old City Hall and St. Luke's are stone; the Free Academy, the third building, is not plainly shown. Left unset.
- **sayre-female-institute-lexington.** Only an old black-and-white photograph. Left unset.
- **lockport-locks-raceway.** The picture shows the modern locks, not the raceway ruins. Left unset.
- **rufus-putnam-house-marietta.** Only a 1903 photograph. Left unset.
- **peebles-island-bleachery, ken-lockwood-gorge-bridge.** River view; trail sign. Left unset.
- **centralia-carnegie-library-il.** Its picture (Centralia Public Library.jpg, from the Illinois list) was refused three times in a row. Left unset.
- **derby-neck-library-carnegie.** No Wikipedia link; not tried.

## Not finished

The rest of the draw: denver-decker-carnegie-library-co, rockefeller-chapel-chicago, lucas-county-courthouse-toledo, fairhaven-carnegie-library, scotia-post-office, lejeunes-bakery-jeanerette, forks-in-the-road-schoolhouse, hawaii-theatre-honolulu, chester-inn-jonesborough, and the others after them on that list.

## Tips for the next session

- `look` lists only the first eight pictures of an article. For a list of Carnegie libraries or Register listings, grep the cached text under `research/wikiraw/` for the place's name to find its own picture, then give the Commons address to `look`.
- Commons refused often this run (another session was on it at the same time); a long wait after a refusal did not always help.
