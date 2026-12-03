# Brick run, December 3, 2026 (bricks_eham)

Scheduled brick job (job 6). Places came from one `brick.py list --n 40` draw and were tried one at a time with `brick.py look`; the one answer comes from a photograph opened and looked at. No source was used for what a place is built of, and no fire brick was recorded. The run was cut short almost at once: Wikimedia refused three fetches in a row (HTTP 429), even after waits of a minute and a minute and a half, so the session stopped looking and published what it had. About 15 minutes of work.

- Recorded: 1 place.
  - yes: 1. some: 0. no: 0.
  - Colour: red 1.
- Left unset: every other place on the draw.

## Where I hesitated

- **orford-ridge-houses.** The article's picture is a road view along Orford Street with the brick Masonic Hall in the distance; the Ridge houses themselves are not shown. Left unset.
- **ames-carnegie-library-ia, hawarden-carnegie-library-ia.** Their only Wikipedia link is the list of Carnegie libraries in Iowa, which has no picture for either town. Left unset.
- **marengo-carnegie-library-ia** (yes, red). Taken from the list article's own picture of Marengo Public Library: red-brown brick walls over a rock-faced stone base and porch.
- **connecticut-river-museum-essex.** Refused by Wikimedia (429) three times. Not looked at.

## Not finished

The rest of the draw (about 35 places) was not reached.

## Tips for the next session

For a place whose only article is a list (Carnegie libraries), the list's wikitext is cached under research/wikiraw/; its row often names the town's own picture, which can be given to `look` as a Special:FilePath address. Wikimedia was refusing quickly this morning; another scheduled session was likely using it at the same time.
