# towns_qvkd: Maine: five old town centres
state: Maine
region: mec, men, mes
date: 2026-12-23
places: 5
file: data_towns_qvkd.py

## What this batch is
Five town centres, each one place of the kind town, drawn from the 12 National Register districts that `gaps.py me --districts 12` showed (all 12 were marked TOWN CENTRE): Thomaston (74000176), Alfred (83000479), Waterford (80000247), Winterport (75000112) and Limington (98001601). Each was read from the Park Service's record and its nomination form (`form.py`) and a second source, the Wikipedia article for the district read as raw text (`wiki_raw.py`); Thomaston also from the Knox Museum's front page (`page.py`). Not checked: anything on the ground, whether the buildings are used as the nominations say (most forms are from 1974 to 1999), hours of any museum, library or church, owners and parking (no `th=` given: the mapped lots had no owner I could confirm). Where the nomination and Wikipedia differ both are in the text: Thomaston's Montpelier razed 1871 or in the 1860s; Alfred's jail 1872 or 1871 and John Holmes's arrival 1799 or 1794; Limington's Libby-MacArthur House c. 1790 (inventory) or c. 1794 (history section, Wikipedia). Brick is `'some'` for four (the nominations or Wikipedia name brick buildings) and `'?'` for Waterford (nothing said). Pins were looked at on the aerial; Thomaston, Alfred and Winterport were moved off the form's coordinate onto the village streets (notes in the file). The pin check says the pins are not on mapped public land: the access note names the public streets. Other districts in the list were not looked at and none was set aside.

## Leads
| Place | Where | What is known | What is missing |
|---|---|---|---|
| Old York County Jail | Alfred, ME | Brick Italianate jail by Gridley J. F. Bryant, 1872 (nomination) or 1871 (Wikipedia), in the Alfred district | Its own entry: a museum page for hours |
| Winterport Congregational Church | Winterport, ME | Gothic Revival, 1833, by Calvin Ryder, listed on its own in 1973 | A source beyond the Winterport nomination |
| Limington Academy | Limington, ME | Listed on its own, just outside the district boundary (Limington nomination) | Its own nomination |
| Richmond Historic District (73000146) | Richmond, ME | On the Park Service list; the scanned form is 680,000 characters, which looks like several documents | Reading the right part of the form |

## Tips
- Waterford's scanned nomination lost the inventory after building 8 (the text jumps to the statement of significance): Wikipedia's article carries the rest.
- `page.py` could not reach thomastonhistorical.org or alfredmaine.gov (connection failed); `knoxmuseum.org` read fine.
- `nom.py` finds named buildings and a town office but not street crossings; `look.py` with a 350 m half-width, together with a street point from `nom.py`, was the quickest way to place a town pin.
