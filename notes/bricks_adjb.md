# Brick run, November 30, 2026 (bricks_adjb)

Scheduled brick job (job 6). Places came from `brick.py list` (two draws); about 48 were tried one at a time with `brick.py look`, and every answer comes from a photograph opened and looked at. No source was used for what a place is built of. Wikimedia refused five times (HTTP 429), never three in a row; the session waited a minute after each. Stopped at about 40 minutes.

- Recorded: 25 places.
  - yes: 9. some: 8. no: 8.
  - Colour: red 15, none 7, mixed 2, buff 1.
- Left unset: 23 places whose pictures were looked at or tried (below), plus places on the lists whose only Wikipedia link is a list of Carnegie libraries (not looked at).

## Where I hesitated

- **madison-carnegie-library-ne** (some, mixed). Tan brick walls; the brick round the arch and window heads is darker red-brown. Could be read as "no, buff" by a stricter eye.
- **lille-ab** (some, mixed). The coke-oven bricks are mostly pale buff with some red among them. Whether any is fire brick is not said by a source, so nothing was recorded for that.
- **st-marys-church-burlington** (some, red). The picture shows the new brownstone church and a red brick churchyard wall; the old church is not in it and might add more brick.
- **north-dakota-mill-grand-forks** (some, red). The mill tower is painted white and the elevators metal-clad; only the red-brown brick office in front shows brick.
- **dc-booth-fish-hatchery** (some, red). Only the Von Bayer Museum is in the picture; its only red brick is a chimney.
- **cathedral-immaculate-conception-mobile** (yes, red). The front view looked as if the brick might be painted; a close picture of the south tower (`--pic 3`) shows bare, weathered red brick, so yes.
- **powerhouse-route-66-museum-kingman** (no, none). Tan blocks far larger than brick, stone or concrete; not brick as far as the picture shows.
- **north-pumping-station-south-bend.** Brick that reads brown in the picture; red-brown or "dark" could not be told. Left unset.
- **mountain-shoals-plantation-enoree.** Frame house; the chimneys look pink, perhaps painted or stuccoed. Left unset.
- **bethel-presbyterian-church-alcorn.** Painted white all over; brick or stucco cannot be told, and the tool wants a colour. Left unset.
- **us-post-office-courthouse-shreveport.** Cream walls, brick or terracotta or stone cannot be told. Left unset.
- **frey-house-palatine-bridge, rosemount-forkland, dungeness-ruins-cumberland, montauk-clermont.** Black-and-white photographs only (Montauk plainly brick, colour unknown). Left unset.
- **moonville-tunnel.** The portal is cut stone; the lining inside cannot be seen. Left unset.
- **lakeport-carnegie-library-ca.** Night photograph, pale rendered walls; left unset.
- **thomas-moran-house-east-hampton.** Shingle house; the chimney is under ivy. Left unset.
- **brushy-mountain-state-penitentiary.** Taken from far off; stone or brick cannot be told. Left unset.
- **yuma-territorial-prison, five-lock-combine-boonville, fort-montgomery-highlands, busch-heringlake-building-sierra-city, chittenango-landing-dry-docks.** The picture shows a gate only, a marker sign, cannons on a boardwalk, a street where the building cannot be picked out, or part of the site. Left unset.

## Not finished

- **court-avenue-bridge-des-moines, mcconnell-mansion-moscow, first-national-bank-monette** were refused (429) and not tried again.
- **camp-naco-az**: the first picture answered 404; `--pic 2` (ruins of Fort Naco) not tried.
- **whitney-mansion-loudonville**: its article names no picture.
- **avondale-branch-cincinnati-carnegie** and the other Carnegie libraries whose only Wikipedia link is a state list: the list's first picture is another town's library. The right picture is in the list under the town's name (`--pic N`), as for eufaula-carnegie-library-al (`--pic 2`).

## Tips for the next session

- `brick.py look` can take more than two minutes when Wikimedia makes it wait; run it in the background with its output in a file and read the file.
- For a place whose article is a list, read the numbered picture names and pick the one named for the town.
