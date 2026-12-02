# Brick run, December 2, 2026 (bricks_mbjw)

Scheduled brick job (job 6). Places came from one draw of `brick.py list --n 40`, looked at one at a time with `brick.py look`; every answer comes from a photograph opened and looked at. A short run: Wikimedia refused pictures (HTTP 429) from the tenth or so look onward, with waits of one to two minutes between tries, and after three refusals in a row the session stopped looking, as the job says.

- Recorded: 7 places.
  - yes: 3. some: 1. no: 3.
  - Colour: red 4, buff 1, none 2.
- Left unset: the places below, and the rest of the draw (not looked at).

## Where I hesitated

- **st-mary-church-new-haven** (no, none). The photograph shows only the stone front and tower; the sides and back are not seen.
- **pennsylvania-academy-fine-arts-furness-building** (some, red). The front is mostly pale sandstone and brownstone with red brick panels and patterned brick between: "some" rather than "yes".
- **university-of-minnesota-armory** (no, buff). Cream or buff brick; with the light it could be read as pale stone, but the coursing looks like brick.

## Looked at and left unset

- **fort-anne-ns.** The first picture shows only the grass earthworks and a cannon.
- **old-naval-observatory-dc.** The article's picture is a white domed building in blossom that may be the newer observatory on Massachusetts Avenue rather than this one.
- **tolomato-cemetery.** Plastered tombs and a white chapel; no brick colour to be seen.
- **winchester-carnegie-library-in.** Its only link is the Indiana list, whose first picture is another town's library.
- **hunters-home-park-hill, blackstone-hotel-fort-worth.** Pictures refused (429) every time.

## Tips for the next session

- Places whose only Wikipedia link is a "List of Carnegie libraries in ..." page fetch the list's first picture, which is another town's: skip them or give `look` the right file's address.
- Piping `brick.py look` into `head` can end it before the picture is saved; send its output to a file instead.
