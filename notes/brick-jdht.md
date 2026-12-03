# brick-jdht: red brick for 23 places already on the map

A brick session (PROMPTS.md, job 6), run by a schedule. Each answer is from a photograph on Wikimedia Commons named by the place's Wikipedia article, opened and looked at; the file address is in each row of `source/tools/bricks_jdht.py`. No new places, no pins.

## Counts

- yes: 10 (all red)
- some: 5 (all red)
- no: 8 (buff 3, dark 2, painted 1, none 2)
- Colours over all: red 15, buff 3, dark 2, painted 1, none 2.

## Hesitations

- `gmo-terminal-mobile`: pale coursed walls read as buff brick at this size; could be cast stone. Recorded no / buff.
- `ilium-building-troy`, `springville-carnegie-library-ut`: brown and purple-brown brick, recorded no / dark. Ilium's brick is a warm brown that a closer picture might call red-brown.
- `indiana-theatre-terre-haute`: foggy picture; the brick reads red-brown, recorded yes / red.
- `pierre-menard-house`: frame house; chimneys and foundation white-painted masonry. Recorded no / painted.
- `missouri-theater-stjo-mo`, `stanley-theatre-utica`: terra cotta street fronts, red brick on the side walls behind; recorded some / red.
- `jacksonville-terminal-complex-fl`: the 1919 terminal is stone, the surviving 1895 depot segment has red brick arches and bands (picture 2); recorded some / red.
- `abraham-glen-house`: frame house with red brick chimneys; some / red as job 6 says.
- `bath-soldiers-home-national-cemetery`: the picture shows the main building of the old home (now the VA medical center), not the cemetery.

## Looked at and left unset

- White or cream rendered or painted walls, material cannot be seen: old-state-house-little-rock, cape-florida-light, flatiron-building-atlanta, perseverance-hall-new-orleans, hollywood-theatre-portland-or, allegheny-observatory (buff walls, brick or stone unclear), fidelity-trust-building-portland (buff, brick or terra cotta unclear).
- bates-round-barn: lower storey reddish but could be painted wood or brick.
- thirty-mile-point-light: black-and-white picture; stone tower, chimneys' colour unseen.
- pierre-wibaux-house: frame house, chimney hidden by a tree.
- Not settled by the article's picture (a district or town view, an old or interior view, a list article, no picture, or 404): bentonsport-iowa, lily-dale, dundee-village-historic-district, mount-hope-cemetery-rochester, osceola-carnegie-library-ia, franklin-hough-house-lowville (1962), mount-vernon-arsenal (1935), metropolitan-opera-house-grand-forks (1891), island-pond-station (1907), orpheum-theatre-vancouver and shreveport-water-works-museum (interiors), nuttallburg, red-hill-bullock, martin-dunsbach-house-colonie, colliersville-dam (no picture), judge-louis-gates-house-kck (picture 404).
- Commons refused the picture (429): larson-mill-old-mill-state-park (its picture was of a pioneer home anyway), lewis-mill-telluride, ruth-mansion-house-leipsic.

## Tips for the next session

- Commons refused about one fetch in six this run; a one-minute wait was always enough.
- Places whose only Wikipedia link is a "List of Carnegie libraries" article fetch the list's first picture, which is another town's library: skip them or find a picture on the place's own links.
