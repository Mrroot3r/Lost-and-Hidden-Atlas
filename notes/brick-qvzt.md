# brick-qvzt: red brick for 15 places already on the map

A brick session (PROMPTS.md, job 6), started by a schedule. Each answer is from a photograph named by the place's Wikipedia article, fetched from Wikimedia Commons and looked at; the picture's address is in each row of `source/tools/bricks_qvzt.py`. No new places, no pins. The session stopped early: Commons refused three fetches in a row (HTTP 429), with a minute or more between them.

## Counts

- yes: 4 (all red)
- some: 6 (all red: wooden, plastered or granite buildings with red brick chimneys, and two district or site views)
- no: 5 (all none: stone, wood, a cemetery of slate and marble)
- Colours over all: red 10, none 5.
- Left unset after a look: 15 (below).

## Hesitations

- `ge-realty-plot`: some / red from one picture of two clapboard houses with red brick chimneys; the district has many more houses not seen.
- `boggsville-co`: some / red from the Boggs House only (plastered walls, red brick chimneys); the Prowers House was not seen.
- `orleans-county-grammar-school`: some / red from Athenian Hall, the school's granite dormitory, whose chimneys are red brick.
- `forest-park`: some / red from the old dining hall, now a private house, with a red brick chimney.
- `old-north-cemetery-portsmouth` and `fort-miles`: no / none from one general view (headstones; painted frame barracks); a brick tomb or building out of the picture would change it.
- `granada-theater-kck` and `bethel-presbyterian-church-alcorn`: recorded no / painted (stucco or paint over walls whose material cannot be seen), then taken out again, as earlier sessions left such places unset.

## Looked at and left unset

- `hopewell-furnace-elverson`: the article's picture is the stone anthracite furnace ruin only, not the whole site.
- `arkansas-tuberculosis-sanatorium-booneville`: black-and-white picture only.
- `oakwood-cemetery-troy`: monuments and a stone chapel in view; the lodge and crematorium not seen.
- `brick-kingdom-barton`: the picture is of the Crystal Lake Falls mills; could not tell it shows the Brick Kingdom ruins.
- `first-congregational-church-sioux-city`: interior picture only.
- `ken-lockwood-gorge-bridge`, `historic-forestville`: pictures of a trail sign and a bridge, not the place.
- `van-slyke-castle`: the Ryecliff picture answered 404.
- `boght-road-dutch-houses-colonie`: the article names no picture.
- `barron-carnegie-library`, `pomeroy-carnegie-library`, `maywood-carnegie-library`, `stoughton-carnegie-library`: their article is a list of Carnegie libraries; the place's own picture is not among the first shown.
- `kc-live-stock-exchange`: Commons refused it three times (429); the session stopped there.

## Tips for the next session

- Commons answered 429 about once in five fetches today even with a 60-second pause between them; another scheduled session was likely using it at the same time.
