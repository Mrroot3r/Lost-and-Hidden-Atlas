# lpman_geor: Historic mansions, Georgia, Alabama, Mississippi and Florida
state: Alabama, Georgia, Mississippi
region: al, ga, ms
date: 2026-12-22
places: 17
file: data_lpman_geor.py

## What this batch is
Seventeen mansions in Georgia (7), Alabama (6) and Mississippi (4) from Wikipedia's "List of historic mansions in the United States" that the Atlas did not have; Florida's one row, El Mirasol, is gone, so Florida has none. Read for them: the National Register records and nominations (Plum Orchard's nomination has not been scanned, so the Park Service's own pages were used), Wikipedia, SAH Archipedia, Clio, Exploring Montgomery, Mobile Bay Magazine, Atlanta Magazine, DeKalb County's preservation papers, and the pages of whoever runs the houses that are open. Every pin was looked at on the aerial; thirteen were moved, most by a few yards and Ravennaside by half a mile. Not checked: how well the private houses show from the road (Bishop Manor, Bell House, Avant House and Ravennaside are "look from the street" by their position on the aerial only); whether Hugh White Mansion still gives tours by appointment, which only Wikipedia says; what state Briarcliff is in now, since the newest paper read is from August 2025; the brick colour of the Tyson-Maner House, the Tacon House and the others marked "not checked"; and the inside of any private house since its nomination was written. The Tacon House rests on a list of Barber's works, a magazine and a photographer's page, with no Register form of its own. No source named mutules, guttae or triglyphs.

## Leads
| Name | Town, State | What is known | What is missing |
|---|---|---|---|
| El Mirasol | Palm Beach, Florida | gone, 1959 by its Wikipedia article (the list says 1958). Built 1919-20 for Edward T. Stotesbury, architect Addison Mizner | Whether any piece of it still stands was not checked |
| John H. James residence (the first Georgia Governor's Mansion) | Atlanta, Georgia | gone, 1923 by Wikipedia's list. Built 1869, architect William H. Parkins | Nothing: demolished |

## Tips
- The Register's scanned nominations for Georgia, Alabama and Mississippi (`npgallery.nps.gov/NRHP/GetAsset/NRHP/<number>_text`) answered 504 at first and opened on a second try. `form.py` had then kept only the photograph sheets for eight of them; `page.py -n 200000 --all` on the same address reads the whole form.
- The coordinate in a Wikipedia article or a Register record for these states is often 20 to 60 yards off, and Ravennaside's is half a mile off. The street address in `tools/geo.py` and the UTM point in the form agreed with each other and with the house.
- In Wikipedia's list the "article" column is sometimes only a mention: the Tacon House and the Covington House have no article of their own.
- `facts.py set <id> material` takes only the words on its own list (wood, brick, stucco, granite and so on), several with "; ".
