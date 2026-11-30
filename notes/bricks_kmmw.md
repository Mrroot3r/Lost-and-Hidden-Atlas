# Brick run, November 30, 2026 (bricks_kmmw)

Scheduled brick job (job 6). Places came from `brick.py list` (one draw of 40, then a draw of 80 narrowed to places with a Wikipedia article of their own); about 40 were looked at one at a time with `brick.py look`, and every answer comes from a photograph opened and looked at. No source was used for what a place is built of. Wikimedia refused five times (HTTP 429), never three in a row; the session waited a minute after each. The run stopped at about 40 minutes.

- Recorded: 18 places.
  - yes: 9. some: 5. no: 4.
  - Colour: red 13, mixed 1, none 4.
- Left unset: about 22 places whose pictures were looked at or tried (below), plus the places on the lists sourced only from a "List of Carnegie libraries" article (not looked at).

## Where I hesitated

- **fernald, central-orphanage-oxford** (yes, red). The picture shows one building of a campus (an ivy-covered building; an auxiliary building), not every building.
- **st-johnsville-community-house** (yes, red). Deep, even red; the brick texture and light mortar show, so recorded as red brick, but a closer look could find it painted.
- **whitefish-point-light** (some, mixed). Iron tower and frame house; red brick in the house's foundation and chimneys, and the signal building is buff brick.
- **fort-atkinson-fort-calhoun** (some, red). A reconstructed fort: red brick only around the powder magazine's door and windows and in the barracks' chimneys.
- **noah-webster-house, brentmoor-warrenton, tankersley-rosenwald-school-hope-hull** (some, red). Clapboard or stucco houses whose only red brick is the chimneys (and piers and steps at Tankersley).
- **cheyney-carnegie-hall** (no, none). The picture is captioned "1909 Cheyney Library" in the university's article, taken as this building; fieldstone.
- **watertown-masonic-temple** (no, none). Front and one side are grey stone; the back was not seen.
- **old-logan-county-jail-paris.** Red walls so even that they may be painted; left unset.
- **community-of-christ-auditorium-independence-mo, diamond-head-lighthouse, california-state-capitol, fulton-opera-house-lancaster, bethel-presbyterian-church-alcorn, louisville-palace-theatre, daniels-fisher-tower-denver, witherspoon-building-philadelphia.** No red brick to be seen, but pale walls (stucco, paint, terracotta or stone) whose material cannot be told, and the tool wants a colour; left unset.
- **nasby-building-toledo.** A dark weathered metal-looking front; cannot tell what it is; left unset.
- **pine-mountain-settlement-school, atlanta-federal-penitentiary.** Black-and-white photographs only; left unset.
- **camp-nelson-national-monument, vischer-ferry-hamlet, dayton-historic-district, lansing-manor-blenheim, brotherhood-winery.** The picture shows a landscape, one house of a hamlet, a street, the barn, or a sign; left unset.
- **carbide-willson-ruins.** The article is about the man; no picture of the ruins.
- **tolovana-roadhouse-nenana, st-nicholas-zanesville.** Refused by Wikimedia twice; not looked at.

## Tips for the next session

- Many places on the list are sourced only from a "List of Carnegie libraries in …" article; `look` then shows the list's pictures, usually of other towns. Skip them, or give `look` a picture found on the place's own links.
