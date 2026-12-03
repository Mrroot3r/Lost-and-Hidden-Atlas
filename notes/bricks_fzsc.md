# Brick run, December 3, 2026 (bricks_fzsc)

Scheduled brick job (job 6). Places came from `brick.py list` (three draws); about 55 were tried one at a time with `brick.py look`, and every answer comes from a photograph opened and looked at. No source was used for what a place is built of, and no fire brick was recorded. Wikimedia refused three times (HTTP 429), at most twice in a row; the session waited a minute after each. About 40 minutes of work.

- Recorded: 32 places.
  - yes: 11. some: 6. no: 15.
  - Colour: red 17, none 12, buff 1, dark 1, painted 1.
- Left unset: the places listed under "Where I hesitated", plus places whose article names no picture, whole districts, campuses and cemeteries, and places whose only Wikipedia link is a list of Carnegie libraries.

## Where I hesitated

- **eureka-opera-house-nv** (some, red). The street front is brick painted red, which is not red brick; the side wall shows bare red brick over rough stone, so "some".
- **suzzallo-library-seattle** (some, red). Pale stone-coloured buttresses and tracery, with red-brown panels between the windows that read as brick at this size; a closer picture would settle it.
- **w-l-hill-store-sharon** (yes, red). Deep red-brown brick under an overcast sky; read as red-brown, not "dark".
- **argyle-building-kc** (no, dark). Grey-brown brick; "buff" would also be a fair reading.
- **first-national-bank-port-jefferson** (yes, red). The walls read as red brick; red sandstone cannot be ruled out entirely from the picture.
- **fairfield-carnegie-library-ia** (yes, red). The building is carved "Jefferson County Library", which fits Fairfield (Jefferson County seat); taken as the Carnegie building the article shows.
- **bethany-congregational-church-thomasville** (no, none). A wooden church; the only brick seen is a small sign stand and low step base, not part of the building.
- **municipal-auditorium-kansas-city-mo** (no, none). Night picture of the stone street fronts; the back walls are not seen.
- **thomas-county-courthouse-thomasville, bass-perry-house-seale, spadina-museum-toronto, vandalia-state-house.** Painted or rendered white or cream walls; what is under the paint cannot be seen. Left unset.
- **bakers-island-light.** Whitewashed tower; the material cannot be seen. Left unset.
- **capitol-theatre-port-hope.** Cream rendered front with small red accents over the windows that cannot be told from tile; the buff brick in the picture is the next building. Left unset.
- **roman-bath-house-berkeley-springs.** The picture shows two park buildings and does not say which is the bath house. Left unset.
- **old-state-capitol-milledgeville, point-ellice-house, princes-bay-light-mount-loretto, jackson-sanatorium-dansville.** Only black-and-white or old postcard pictures. Left unset.
- **northfield-knife-company, old-indian-cemetery-west-brookfield, halekii-pihana-heiau, palace-majestic-theaters-bridgeport, mary-of-the-angels-chapel-la-crosse, lowell-cemetery, danebod-tyler, waterford-historical-museum.** The picture is a dam marker, one gravestone, a distant hillside, interiors, a gate, or a district street, not the place. Left unset.
- **schnitzer-concert-hall-portland-or, western-branch-soldiers-home-leavenworth-ks.** The picture was refused by Wikimedia (429); not tried again.
- **calvary-cathedral-sioux-falls.** The article's picture answers 404 on Commons.
- **upperville-horse-show-grounds, strong-vincent-school-erie, whippany-water-tank, lac-la-biche-mission, west-troy-weighlock, gorham-house-loudonville.** The article names no picture. Left unset.

## Not finished

Nothing started and left half done.

## Tips for the next session

- Piping `brick.py look` into `head` can stop it before it saves the picture; send its output to a file and read that.
- Many old houses here are painted white; unless brick coursing shows through the paint, leave them unset rather than guess painted brick.
