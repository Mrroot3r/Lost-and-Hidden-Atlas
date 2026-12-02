# Brick run, December 1, 2026 (bricks_gpyr)

Scheduled brick job (job 6). Places came from `brick.py list` (two draws); about 35 were tried one at a time with `brick.py look`, and every answer comes from a photograph opened and looked at. No source was used for what a place is built of. Wikimedia refused (HTTP 429) six times; the last three came in a row (Horton Point Light twice, then Old Exchange after a three-minute wait), so the session stopped looking and published, after about 20 minutes.

- Recorded: 23 places.
  - yes: 6. some: 4. no: 13.
  - Colour: red 10, none 11, buff 2.
- Left unset: the places below whose pictures were looked at or tried, plus places on the lists whose only Wikipedia link is a list of Carnegie libraries or a town (not looked at).

## Where I hesitated

- **ogden-union-station** (yes, red). The brick is a light orange-red; a stricter eye might call it tan. Recorded as red.
- **hotel-utah-slc** (no, buff). White terracotta front; the upper walls are pale cream units in courses, taken as cream brick. Red brick is plainly absent either way; the colour could be glazed rather than buff.
- **police-station-no-4-kansas-city-mo** (some, red). Walls rendered or painted pale yellow; only a red brick chimney top shows.
- **cfi-steelworks-office-pueblo, lincoln-heights-carnegie-library-ca** (no, none). Stucco or plaster outside; brick under it cannot be seen, so "none" means none to be seen.
- **pine-grove-schoolhouse-avon** (no, none). Only the front is in the picture; a chimney at the back would not show.
- **fort-adams** (some, red). The first picture (granite walls) did not settle it; the 2016 west-front picture (`--pic 3`) shows brick-lined loopholes and a red brick fire control station.
- **st-francis-street-methodist-mobile.** Dark red walls with no mortar to be seen: probably painted brick, but could not be told. Left unset.
- **lafayette-county-courthouse-lexington-mo.** Painted white all over; brick or stucco cannot be told, and the tool wants a colour. Left unset.
- **nenana-depot.** Wood-shingled depot; one small chimney might be red brick but is too small to tell. Left unset.
- **christ-church-mission-anvik.** Only a 1921 photograph (the article says it has been altered since). Left unset.
- **cairo-historic-district.** The article's picture is of buildings since torn down. Left unset.
- **mackerman-building-downieville.** Only a picture of the town's main street. Left unset.
- **litchfield-carnegie-library-mn.** The article is a list; the first picture is another town's library. Left unset.
- **menand-park-louis-menand-house, homan-gerard-house-mills-yaphank.** The article names no picture. Left unset.
- **moorefields-hillsborough, horton-point-light-southold, old-exchange-charleston.** Refused by Wikimedia (429). Not looked at.

## Not finished

- Old Exchange (Charleston) and Horton Point Light were next when Wikimedia refused three times in a row.

## Tips for the next session

- Pipe `brick.py look` output to a file, not to `head`: `head` closes the pipe and the tool dies before it saves the picture.
- Wikimedia began refusing after about 25 fetches in 15 minutes; waiting 20 to 30 seconds between looks from the start may go further.
