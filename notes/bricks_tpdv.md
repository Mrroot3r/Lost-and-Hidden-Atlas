# Brick run, December 2, 2026 (bricks_tpdv)

Scheduled brick job (job 6). Places came from `brick.py list` (a draw of 40, then draws of 120 and 150 filtered to places with their own Wikipedia article), looked at one at a time with `brick.py look`; every answer comes from a photograph opened and looked at. Wikimedia refused pictures (HTTP 429) twice and one fetch hung, never three in a row; fetches were spaced and the session stopped at about 45 minutes.

- Recorded: 38 places.
  - yes: 10. some: 6. no: 22.
  - Colour: red 15, mixed 1, buff 5, dark 3, painted 1, none 13.
- Left unset: the places below, and the rest of the lists (not looked at).

## Where I hesitated

- **redcliffe-plantation** (some, red). White clapboard house; the ground storey under the porch is red brick, seen in shade.
- **arlington-hills-carnegie-library-mn** (yes, red). Red-brown brick walls framed by a lot of pale stone; taken as the main thing seen.
- **paramount-theatre-middletown** (some, mixed). Buff brick front; the red brick is the side wall and chimney behind it.
- **spirit-lake-carnegie-library-ia** (no, dark). Dark purplish-brown brick in a hazy picture; not red.
- **kansas-city-southern-railway-building-mo** (no, dark). Dark brown brick; the red brick tower behind it is another building.
- **hurt-building-atlanta, dallas-union-station** (no, buff). The brick is pale grey-white; buff is the nearest colour on the list.
- **yreka-carnegie-library-ca, st-mary-cathedral-basilica-galveston, playmakers-theatre-chapel-hill** (no, none). Smooth stucco or painted walls with no brick to be seen; there may be brick under the finish.
- **lakewood-cemetery-memorial-chapel, old-new-england-building-kc** (no, none). Reddish stone, not brick.
- **birch-bayh-federal-building-indianapolis** (no, none). Old photograph, but every wall seen is dressed stone.
- **point-retreat-light-station** (no, none). Seen from the water at a distance: white-painted buildings.
- **defreest-homestead-north-greenbush** (yes, red). The house is red brick; the Dutch barn is not in the picture.

## Looked at and left unset

- **tampa-theatre, akron-ymca-building.** Tan-orange or light brown brick that is neither plainly red nor plainly buff.
- **vail-leavitt-music-hall-riverhead.** Even salmon-red walls that may be painted brick.
- **horton-point-light-southold, jacobs-hall-danville, fleming-building-des-moines, bellevue-stratford-hotel-philadelphia.** Black-and-white photographs; the brick's colour cannot be seen.
- **st-john-the-baptist-church-plattsburgh.** The church is grey stone; the rectory in the same entry is not in the picture.
- **fort-frederica.** Only the tabby magazine is seen; the town ruins in the same entry are not.
- **paddock-arcade.** The arcade's pale front could be stone or painted brick.
- **community-of-christ-auditorium-independence-mo.** Picture too small.
- **zumbrota-carnegie-library-mn.** The article's picture is the newer library, not the Carnegie building.
- **william-miller-house-miller-place, agnes-scott-hall-decatur, manzanar-auditorium, island-pond-station, old-morrison-transylvania-lexington, van-slyke-castle.** The article's pictures show another building, a sign, an old postcard or the park; one Commons file answered 404.
- **whitney-mansion-loudonville, bnai-sholom-temple-quincy, blackburn-house-athens, marshall-house-schuylerville, horace-mann-school-schenectady, menands-manor, ladew-topiary-gardens, compton-house-kansas-city-mo.** The article names no picture.

## Tips for the next session

- Places linked to a "List of Carnegie libraries" article get that list's first picture, which is another town's library; give a picture address instead or skip them.
- `brick.py look ... | head` cuts the fetch off before the picture is saved; filter the output with grep instead.
