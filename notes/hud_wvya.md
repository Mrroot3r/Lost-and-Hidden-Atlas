# hud_wvya: Around Albany and the Catskills, New York (wide pass)
state: New York
region: alb, cat, hud, midh, mohw, sar
date: 2026-12-23
places: 14
file: data_hud_wvya.py

## What this batch is
Fourteen places outward from Albany, New York, nearest first: three in the city (the Moses fountain, the Burns statue and the Graceland receiving vault), the Boot Monument at Saratoga, the Red Rock in Columbia County, Beardslee Castle, seven in the Catskills and at Rhinebeck, and the Kimlin Cider Mill at Poughkeepsie. It is one of three lists made by one "wide" pass that the owner asked for (whole categories, one look per place, a day's drive round Albany); the others are `berk_smwz` and `vt_zjfb`. Sources: Wikipedia, the Albany Institute, the Society for Commercial Archeology, an Associated Press story of April 30, 2026, Waymarking, the Governor's lists of Register nominations, the National Park Service, Hudson Valley One, Chronogram, NYS Music and the places' own pages, all read with `page.py` and `wiki_raw.py`. Every pin was looked at on the state's bare-tree aerial; three moved by more than 100 m (Hillig's Castle, the Woodstock church, the Vosburg mill). Not checked: anything on the ground; the visiting hours of Graceland Cemetery; who owns the Red Rock; service times at the Woodstock church; whether the Maverick grounds are open between concerts; what the Vosburg and Kimlin buildings are like today. Red brick was settled from pictures or a source for all but Hillig's Castle; two have a picture from Commons chosen by looking (the Moses fountain, the Woodstock church), and Commons has none for Hillig's Castle, the Vosburg mill, the Graceland vault or the Red Rock.

**How they rank for the owner (S is best), from the owner's own list of tastes. The place pages say nothing of this.**

| Rank | Place | Why |
|---|---|---|
| S | Boot Monument, Saratoga | A monument to a traitor's leg that will not say whose it is |
| S | Brunel Sculpture Garden, Boiceville | 30-foot concrete giants beside Route 28; the artist's ashes are in one |
| A | The Red Rock | A painted boulder with a marble column on it, and the town that was called Pilfershire |
| A | King Memorial Fountain, Albany | Rocks from Storm King, four carved ages of life; passed every day |
| A | Hillig's Castle, Liberty | A flying photographer's castle on its own hilltop; private, so only from a road |
| A | Holy Transfiguration, Woodstock | One-room mountain chapel and the hippie priest |
| A | Beardslee Castle | Irish castle, burned twice, open for dinner |
| A | Graceland receiving vault, Albany | Rare building, graveyard, first Black RPI graduate |
| B | Maverick Concert Hall | Hall nailed up in the woods in 1916 |
| B | Robert Burns statue, Albany | Four reliefs to zoom in on; Masons laid the stone |
| B | Pilgrim's Progress Road Bridge | Three small stone arches nobody notices |
| C | Salisbury Turnpike Bridge, Vosburg Turning Mill, Kimlin Cider Mill | Thin stories, or can't tell what is left to see |

## Leads
| Place | Where | What is known | What is missing |
|---|---|---|---|
| Church of St. John the Evangelist: what is left | Stockport, NY (Register 72000827) | The wooden church was sold in 2017, taken down in 2018 and 2019. Wikipedia: about 2,200 burials since 1821 and one of the county's two original lychgates | Whether the lychgate still stands |
| Platte Clove Post Office | Platte Clove, NY (Register 05000637) | 1885, tiny | A source that describes it |
| Coloured tiles in a road, Washington Park | Albany, NY; no position yet | Reported by the owner from the ground, December 2026: old tiles of several colours, laid like a puzzle cube, showing under the asphalt in the middle of a park road; thought to be early 1900s. The brick path under the grass reported with it is on the Atlas as `washington-park-buried-brick-walk` | The spot (a pin or a photograph), and a source on how the park's roads were paved |
| Clarksville Cave | Clarksville, NY | Cave open to the public | Its manager's page on access, and a history to it |

The owner looked at a picture of every place on December 23, 2026 and took out two of the pass's 58: Nipper, the RCA dog on the warehouse at 991 Broadway in Albany, and the Mammoth Cheese monument in Cheshire, Massachusetts. Do not add them again. The rule given with it: old buildings and old odd things are wanted, an old monument too; a newer monument to something old, or a big statue, is not.

Not leads, because they are gone or the Atlas has them: Victory Mills, Victory, NY (burned May 31, 2025, then demolished); St. Mary's of the Mountain, Hunter, NY (razed April 12, 2017); the Zoller-Frasier and Lunn-Musser barns (see `barn_ny_rbny`); Amsterdam City Hall (already on the Atlas).

## Tips
- `choose.py` can only draw a region at random; it has no way to claim one the owner names. The claim for `berk` and `vt` was written with the tool's own functions from a small script. A `choose.py --claim <clone> <region>` would help.
- The Governor's press releases (`governor.ny.gov`, "nominations to the State and National Registers") give a paragraph on every recent New York listing, and `page.py` reads them. The nomination PDFs under `parks.ny.gov/documents/shpo/national-register/` answered 404 for the two tried.
- `sah-archipedia.org`, `loc.gov` and `hmdb.org` opened from this session's shell. The Internet Archive's saved pages and the Overpass server did not.
- Before starting on Register listings, look at the open pull requests: a list pass on barns had already found two of these gone.
- Wikimedia answered 429 again and again when `brick.py look` and `photo_find.py` ran side by side. One at a time is quicker in the end. A wrong "article" picture is worth checking: the pages for the Estey factory, the Retreat Tower and the Greylock tower would have shown an advertisement, the hospital and a mountain.
