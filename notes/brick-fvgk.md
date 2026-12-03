# brick-fvgk: red brick for 9 places already on the map

A brick session (PROMPTS.md, job 6), run by a schedule. Each answer is from a photograph on Wikimedia Commons named by the place's Wikipedia article, opened and looked at; the article's address is in each row of `source/tools/bricks_fvgk.py`. No new places, no pins. The session stopped early: Wikimedia Commons refused three picture fetches in a row (HTTP 429), with waits of one and two minutes between, so it published what it had.

## Counts

- yes: 1 (red)
- some: 1 (red)
- no: 7 (buff 1, none 6)
- Colours over all: red 2, buff 1, none 6.

## Hesitations

- `powers-building-rochester`: the fronts are pale stone and cast iron; red-brick chimneys on the roof. Recorded some / red. The Powers Hotel, named in the entry too, is not plainly in the picture.
- `duquesne-incline`: picture from the foot of the track; the upper station reads as stone below and painted siding above, small in the frame. A red-brick building beside it is a neighbour. Recorded no / none.
- `val-jalbert`: the picture is inside the pulp mill ruin (rubble stone); the village's other buildings are not in it. Recorded no / none.
- `glens-falls-cemetery`, `mount-moriah-cemetery-deadwood`: pictures show the chapel and graves (stone); recorded no / none.

## Looked at and left unset

- `trenton-state-hospital-nj`: stone buildings, but the gatehouse may have some red brick low down; could not tell.
- `masonic-temple-spokane`: the colonnade is pale terra cotta or stone, far off in a district picture; a bit of red brick behind may or may not be the temple's.
- `burlington-county-prison-museum`: only a 1937 black-and-white picture.
- `western-state-hospital-wa`: only an 1892 picture.
- `weeks-estate-lancaster`: the picture is the view from the tower; the other is a postcard.
- `questing-leffingwell`: the picture is the trail and its sign.
- `carnegie-schuyler-library-pana`, `phare-pointe-des-monts`: the article is a list; its first picture is another place.
- `cedar-rapids-carnegie-library-museum-ia`: the article has no picture.
- `tomhannock-methodist-church`: three fetches refused (429); not seen.

## Tips for the next session

- Places whose only Wikipedia link is a "List of ..." article (many Carnegie libraries) give a picture of another place; skip them or find a picture on the place's own links.
