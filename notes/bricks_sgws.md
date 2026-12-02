# Brick run, December 2, 2026 (bricks_sgws)

Scheduled brick job (job 6). Places came from one draw of 40 from `brick.py list`, looked at one at a time with `brick.py look`; every answer comes from a photograph opened and looked at. Wikimedia refused a picture (HTTP 429) once early on, then three times in a row (a minute and then two minutes apart), so the session stopped looking after about 20 places and published what it had.

- Recorded: 11 places.
  - yes: 5. some: 1. no: 5.
  - Colour: red 6, buff 3, dark 1, none 1.
- Left unset: the places below, and the other 20 or so of the draw (not looked at).

## Where I hesitated

- **akron-ymca-building** (no, buff). A tawny tan-orange brick, mottled; taken as buff, not red. A second look in other light could settle it differently.
- **saint-paul-union-depot** (no, dark). The picture shows the train concourse (2011, during renovation), of brown brick; the head house on Fourth Street is not in it.
- **patterson-carnegie-library-ca** (some, red). Cream plastered walls; the red brick is the base and the front steps.
- **portland-carnegie-library-mi** (no, none). Rock-faced blocks in grey and pink read as stone, not brick.
- Pictures for the Carnegie libraries in Patterson, Coleraine, Superior and Portland were found by the town's row in the "List of Carnegie libraries in …" article (`--pic` with the row's picture number); the file names and the addresses in the row match the place.

## Looked at and left unset

- **camp-nelson-national-monument.** The picture is an open field with trees.
- **lake-scranton-dam.** A panorama of the lake with a stone stair; the dam itself is not plainly in it.
- **eldridge-park-carousel-elmira.** The one picture is an old stereo card of a gazebo.
- **liberty-downtown-historic-district.** The one picture shows two frame buildings; one picture cannot settle a district.
- **minuteman-delta-09-silo.** The article's picture is the visitor center, not the silo.
- **nuttallburg, pawling-hall-hagaman, western-clay-archie-bray-helena.** The article names no picture.
- **ravenna-carnegie-library-ne, seward-carnegie-library-ne, mount-vernon-carnegie-library-il, deadwood-carnegie-library-sd, hermiston-carnegie-library-or.** The list article's row for the town has no picture.
- **stanley-theatre-utica.** Refused (429) three times; the session stopped there.

## Tips for the next session

- For a place linked only to a "List of Carnegie libraries in …" article, fetch the article's wikitext from Wikipedia (not Commons) and find the town's row: the picture's number in the order the files appear is the `--pic` number `brick.py look` takes.
- Wikimedia was refusing often at midday UTC; leave a minute or more between fetches after the first refusal.
