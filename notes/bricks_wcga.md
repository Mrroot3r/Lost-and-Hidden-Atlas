# Brick run, December 5, 2026 (bricks_wcga)

Scheduled brick job (job 6). Places came from `brick.py list` (one draw of 40, then two more draws filtered to single buildings, leaving out districts, villages, battlefields and traces); about 45 were looked at one at a time with `brick.py look`, and every answer comes from a photograph opened and looked at. Wikimedia said "busy" often (the tool waited and asked again) and refused one place outright (HTTP 429, first-national-bank-rock-river: nothing recorded); never two in a row. Stopped at about 40 minutes.

- Recorded: 24 places.
  - yes: 6. some: 2. no: 16.
  - Colour: red 8, buff 1, dark 1, none 7, maybe 7.
- Parked (unsure): 14.
- Wall materials that the pictures plainly showed went in `tools/facts_fbfn.py` (same run).
- Left unset: the rest of the lists, including places whose article has no picture (joachim-staats-house, mechanics-building-pueblo, jedediah-strong-house-colonie, horace-mann-school-schenectady, newcastle-carnegie-library-wy, friend-humphrey-house-colonie), and places whose pictures were of something else and were not parked because the place's own links were not tried (underhill-wine-cellars-croton-point, marysville-bridge-piers-dauphin-narrows, blade-building-toledo, starks-knob, cedar-glen-franny-reese, lost-city-museum-nv, roman-bath-house-berkeley-springs, north-side-high-school-fort-wayne (postcard only), cape-meares-lighthouse (lens only)).

## Where I hesitated

- **hotel-president-kc** (no, dark). Mottled tapestry brick that reads brown and dark brown, not red; a person may see it as mixed.
- **state-street-church-portland-me** (no, none). Red-brown sandstone blocks, not brick; a wing at the left is hidden by a tree.
- **st-john-the-baptist-church-plattsburgh** (no, none). The church is all grey stone; the rectory in the entry's name is not in the picture.
- **spokane-carnegie-library** (no, buff). Pale grey-buff walls in fine courses read as brick; could be a smooth stone at a glance.
- **heceta-head-lighthouse, first-methodist-church-excelsior-springs-mo, huddleston-farmhouse-cambridge-city, old-morrison-transylvania-lexington, honolulu-museum-of-art, hurd-house-san-patricio-nm, rip-van-winkle-gardens-jefferson-island** (no, maybe). White paint or render with no courses to be seen; brick may lie under it, no red brick shows.
- **laura-secord-homestead, terry-ketcham-inn-center-moriches** (some, red). Wooden houses; the red brick is the chimneys (and a brick panel on the Secord end wall).

## Parked, and why

- **bethlehem-house-cedar-hill, liberty-building-buffalo, old-exchange-charleston.** Only black-and-white or unhelpful pictures.
- **friends-home-jemima-wilkinson-house.** Only an 1842 engraving.
- **trapps-mountain-hamlet, barkhamsted-lighthouse.** One stone cellar hole of a whole settlement of ruins.
- **eastburn-jeanes-lime-kilns, zincton-lucky-jim-mill-ruins, yale-lock-factory-site-newport.** The picture is of another building at the site, not the place itself.
- **hoosac-tunnel.** The 1877 east portal is dark dressed stone; the tunnel's lining cannot be seen.
- **lomaland-point-loma-nazarene, cold-spring-harbor-main-street.** One building of several.
- **wayside-concord.** Three tall red chimneys, but at the size fetched no courses show: red brick or paint.
- **bisbee-womans-club-clubhouse.** Painted wooden clubhouse; a reddish chimney or pier half hidden by a tree.

## Tips for the next session

- The list repeats places already answered in an unmerged bricks file until the next build (montreal-city-hall and honolulu-museum-of-art came round twice); check the session's own file before looking again.
- For places whose article is someone's biography (Laura Secord), `look --pic 99` prints nothing useful; ask for a real number to see the list of pictures.
