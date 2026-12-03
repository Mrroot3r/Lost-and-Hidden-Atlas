# brick-evzg: red brick for 24 places already on the map

A brick session (PROMPTS.md, job 6), started by a schedule. Each answer is from a photograph named by the place's Wikipedia article, fetched from Wikimedia Commons and looked at; the article's address is in each row of `source/tools/bricks_evzg.py`. No new places, no pins.

## Counts

- yes: 10 (all red)
- some: 3 (all red: a wooden or stone building with red brick chimneys)
- no: 11 (none 7, buff 3, dark 1)
- Colours over all: red 13, buff 3, dark 1, none 7.

## Hesitations

- `cobb-building-seattle`: recorded no / dark. The brick reads chocolate brown in the 2015 picture; an earlier session (brick-zrma) left it unset, unable to tell red from brown. A close picture would settle it.
- `carnegie-art-center-north-tonawanda`: tan-brown brick, recorded no / buff; it could be called dark.
- `fairfield-county-courthouse-bridgeport`: the article's first picture is a 1941 postcard; answered from its second, a photograph of the red brick building.
- `edwards-franklin-house-surry`, `navy-hall-niagara`, `mission-house-stockbridge`: only the chimneys are red brick; recorded some / red as job 6 says.
- `western-state-hospital-staunton-va`: the picture shows red walls from far off across the grounds; recorded and then taken out again, as brick-zrma also judged it too distant to tell bare brick from paint.

## Looked at and left unset

- `anaheim-carnegie-library-ca`: salmon to orange-tan brick; could not tell red from buff.
- `victoria-city-hall`: even, smooth red walls that may be painted.
- `greene-mansion-amsterdam`: walls look painted red; the chimney looks like bare red brick (some / mixed or no / painted).
- `old-main-wayne-state-detroit`: buff brick walls with red-brown bands that may be terra cotta.
- `hopsewee-plantation`, `basilica-immaculate-conception-natchitoches`, `dickinson-house-alloway`: black-and-white pictures only.
- `land-title-building-philadelphia`, `old-city-hall-mobile`, `bullion-plaza-school-miami`, `brooks-mansion-dc`, `perseverance-hall-new-orleans`: not red, but pale facing, stucco or paint whose material could not be told, and the tool needs a colour.
- `nasby-building-toledo`: the front is behind a rusted metal screen.
- `farview-state-hospital-pa`: distant view of the prison that took over the site.
- Not settled by the article (no picture, a list article, a picture of something else, or Commons refused it, 429): tiffin-carnegie-library-courts, friend-humphrey-house-colonie, judge-louis-gates-house-kck (404), million-dollar-courthouse-nv, compton-house-kansas-city-mo, ebenezer-hills-farmhouse-colonie, irving-house-new-westminster, beebe-house-ipswich, red-hill-bullock, barnum-museum-bridgeport, stissing-house-pine-plains, livestock-exchange-building-fort-worth, greenport-station-railroad-museum, mellenville-station (walls look painted maroon), soldiers-sailors-coliseum-evansville, sumner-high-school-kck, frye-hotel-seattle.

## Tips for the next session

- Filtering `brick.py list --n 300` for rows whose own Wikipedia article is not a "List of" page, and leaving out districts, towns and cemeteries, gives far more places a picture can settle.
- Commons answered 429 three times in about 50 fetches with a 25-second pause between them.
