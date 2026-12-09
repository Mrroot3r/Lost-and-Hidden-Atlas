# leads_wfyc: Leads settled: Saint Paul City Hall, St. Katherine's in Davenport, Raton and Lander downtowns and two more
state: British Columbia, Iowa, Minnesota, New Mexico, Newfoundland and Labrador, Wyoming
region: bc, ia, mn, nl, nm, wy
date: 2026-12-09
places: 6
file: data_leads_wfyc.py

## What this batch is
A scheduled leads run: 16 leads handed out by `leadq.py next 16`, all 16 settled. Outcomes: 6 added, 1 onmap, 3 gone, 3 dropped, 3 nosource, 0 later, 0 not reached. Added: Saint Paul City Hall and Ramsey County Courthouse (the video's "city hall and courthouse"; the 1932 Art Deco tower is the one standing, so it was taken), St. Katherine's Historic District in Davenport, the Raton Downtown Historic District, the Lander Downtown Historic District (with the Jackson Park Brick Row named in its text, not as its own entry: three private bungalows), Haliburton House in Woody Point (the strongest of the three Woody Point buildings in the lead; the Bond Store and Old Loft were read on the Canadian Register and left out) and the 1903 granite wall of Victoria's Inner Harbour Causeway. Onmap: Lewis Miller Cottage, already in the Chautauqua Institution entry. Gone: the 1907 "Grey Castle" of San Diego High School (demolished 1975), Stanwix Hall in Albany (razed 1933), the 1883 Masonic Temple in Sioux Falls (razed, year not given). Dropped: the 1959-60 federal building in Hot Springs (International Style), the South Dakota TB sanatorium at Sanator (later STAR Academy; main building due for implosion in late 2022, the rest private subdivision land), and the 1876 King bowstring bridge near Lorton, Nebraska (on a vacated road; the aerial shows only fields and woods, no public way). Nosource: Franklin School in Wichita (only a blog; cannot tell which building the video meant), the Newark YWCA (no building identified), and the Ramsey County preventorium at Shoreview (sources disagree whether the 1928 building stands; one says only a wall remains, inside a working care home). Sources were read with `wiki_raw.py`, `form.py`, `page.py` and web search; hours for Saint Paul came from Ramsey County's own page. Not checked: interiors (except Saint Paul's Memorial Hall from Wikipedia), parking beyond street parking, and what still stands in the Raton (1977 form) and Lander (1987 form) districts building by building, so both are `conf='mixed'`. The Victoria pin was moved about 100 m from the geocoded point in the marina onto the wall. Haliburton House is `prec='site'`: the address point falls at the road edge.

Where I hesitated: Saint Paul (the lead could mean the 1889 building, but only the 1932 one stands); Sioux Falls (the form's razed 1883 temple is the likeliest match for "hard to find", but the video may have meant another); Shoreview (could be gone, but no source says so plainly); Lorton (the 1991 form says the bridge was intact, and nothing since says otherwise, so it may still stand out of sight).

## Leads
Places you read about and could not finish. One row each; delete the example row. Leave the table header.

| Place | Where | What is known | What is missing |
|---|---|---|---|
| Old Loft Restaurant / Jersey Room Crafts | 8 Water Street, Woody Point, NL | Canadian Register id 4032: 1936 wooden building put up by Tommy Garcin after fires in 1922 and 1931 | Hours from the restaurant's own page, and a pin |
| Bond Store | 46 Gillam's Lane, Woody Point, NL | Canadian Register id 4048: 1930s one-storey wooden customs building, moved from the fish-plant site | Whether it is worth an entry alone; a pin |

## Tips
- The South Dakota Department of Corrections history pages (`doc.sd.gov`) and `fhwa.dot.gov/nediv/bridges/` answer 403 to `page.py`; the FHWA Nebraska bridge pages now redirect to a general field-office page.
- MNopedia node addresses (`mnopedia.org/node/...`) answered 404; MinnPost republishes the MNopedia articles in full and `page.py` reads them.
- `facts.py set` takes the "how" for each key separately: a triple with no source after it stops the whole command, so write every key-value-source triple out in full.
