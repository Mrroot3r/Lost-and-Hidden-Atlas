# brick-xkhb: red brick for 4 places already on the map

A brick session (PROMPTS.md, job 6), started by a schedule. Each answer is from a photograph named by the place's Wikipedia article, fetched from Wikimedia Commons and looked at; the picture's address is in each row of `source/tools/bricks_xkhb.py`. No new places, no pins. The session stopped early: Wikimedia Commons refused three fetches in a row (HTTP 429) even with pauses of 80 to 200 seconds, as the job says to.

## Counts

- yes: 1 (red)
- some: 3 (red 2, mixed 1)
- no: 0
- Colours over all: red 3, mixed 1.

## Hesitations

- `old-irontown`: stone ruins; the only brick is one red chimney standing behind them, recorded some / red.
- `old-post-office-hot-springs`: red (slightly pink) brick upper storey over a stone ground storey, recorded some / red.
- `copake-iron-works`: stone furnace with a brick arch whose bricks are red and pale buff together, recorded some / mixed.

## Looked at and left unset

- `st-thomas-church-bath`, `oakland-memorial-chapel`: black-and-white pictures only; the article says brick but not its colour.
- `thirty-mile-point-light`: black-and-white; the walls are rock-faced stone, but the chimneys could be brick of a colour that cannot be seen.
- `joseph-wheeler-plantation-pond-spring`: black-and-white picture of the frame Wheeler house only; the plantation has three houses.
- `old-main-bottineau` (a c. 1911 picture), `zion-episcopal-church-charles-town` (a c. 1900 photograph), `memorial-union-columbia-mo`: Commons refused the fetch (429).
- `tiffin-carnegie-library-courts`: a list article; no picture of this library was fetched.

## Tips for the next session

- Commons refused often this morning (another session was using it at the same time); start with longer pauses.
- Many first pictures are black-and-white survey photographs (HABS), which cannot settle red brick.
