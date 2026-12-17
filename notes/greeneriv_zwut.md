# greeneriv_zwut: Greene County river towns, New York
state: New York
region: hud
date: 2026-12-17
places: 16
file: data_greeneriv_zwut.py

## What this batch is
Sixteen places on the Hudson River side of Greene County, New York (east of longitude -74.00): in Catskill, Thomas Cole's Cedar Grove (a full entry that replaces the thin landmark pin lm-thomas-cole-house), the standing tower of the demolished Hop-o'-Nose Knitting Mill, the Wiley Hose Company firehouse and the Van Gelder octagon house; in Leeds, the four-arch stone bridge of 1792 over the Catskill Creek, the stone Dutch Reformed church of about 1818 and Salisbury Manor; in Athens, Zion Lutheran Church, the 1724 Albertus Van Loon House, the Lower Village district and Brick Row; in Coxsackie, Reed Street with Reed's Landing and the Bronk–Silvester House; the Houghtaling farm and lime kiln in West Coxsackie; and the New Baltimore hamlet district and the Croswell–Parsons paper mill ruin in the Hannacroix Creek Preserve. Sources read: Wikipedia (most articles here are stubs), the National Park Service records (every form for these listings is only a "not yet digitized" placeholder), the Thomas Cole site's Plan Your Visit page, Brownstoner (Brick Row 2024, Mansion Street 2015), the Upstate Weekly News local-history column and Open Valley on the Leeds bridge, Great Northern Catskills and a 2013 hiker's blog on the Hannacroix preserve, and the Reed's Landing marker on HMdb. Not checked: service times of the Leeds and Athens churches, which building is the Wiley hose house and which is the Leeds church (pins are 'site'), where on the Houghtaling farm the kiln stands, when the Hop-o'-Nose mill came down, the present state of the Leeds bridge, and the colour of most brick (left '?').

## Leads
| Place | Where | What is known | What is missing |
|---|---|---|---|
| US Post Office, Catskill | 270 Main Street, Catskill | Register record 88002471: Colonial Revival, 1935–36, architect E. P. Valkenburgh, US Treasury Department | A description; post office hours (USPS pages unreadable) |
| DuBois Stone House and Benjamin DuBois Stone House–Captain Martin Stone House | 347 West Main Street, Catskill | Two listings at one address (95001336: 1774, Huybartus and Cornelius DuBois; 95001333: 1740 and 1850) | Which building is which; any description |
| Commercial Building at 32 West Bridge Street | Catskill, next to the Wiley hose house | Register listing 95000961 | Record not read; no description |
| District School No. 11, Joseph Hallock House, William Lampman House, Captain Joseph Allen House | Catskill | Register listings 95000964, 95000958, 95000960, 100007952 | No description read |
| East Side Historic District | Catskill, Catskill Creek to the Hudson | 530 buildings, 200 acres (Wikipedia stub, 82004779) | Something worth a district entry beyond the stub |
| Newkirk Homestead, John Van Vechten House | Leeds | Register listings 79001584, 95000212 | No description read |
| Haxton–Griffin Farm, William Brandow House, Stranahan–DelVecchio House, Rushmore Farm | Athens | Register listings 11000999, 09000908, 80002618, 10000364 | No description read |
| Van Bergen House | New Baltimore | Register listing 91000444 | No description read |
| Stanton Hill Cemetery | Hannacroix | Quaker burying ground of the 1820s, later open to all (Register list note, 16000201) | A source beyond the list note; access |
| Village of Coxsackie Cemetery | Coxsackie | Register listing 100006511 | No description read |
| Eleanor (sloop) | Catskill Marina | 1903 gaff-rigged racing sloop, restored 2010–2020 by the Hudson River Historic Boat Restoration and Sailing Society (Wikipedia) | A boat, not a place: left out |

## Tips
- Every Register form for these Greene County listings came back from tools/form.py as the "not yet digitized" placeholder; the shell here cannot reach livingplaces.com, parks.ny.gov, historypointer.com or blogspot, so each form.py call spends about a minute on refused retries. Start form.py in the background.
- historypointer.com reads with the web fetch tool but gives only the record's counts of contributing resources.
- The Vedder Research Library (Greene County Historical Society) church-records blog has pages for Greene churches, but the Leeds Reformed Church page's history sections said "To be added" in December 2026.
- The Register points for Salisbury Manor, the Houghtaling farm and the Athens Lower Village district fall in woods or trees: look at a wide tile and pin the building or street.
- lm-thomas-cole-house has rows in tools/hours_dgks.py and tools/pics_zaaj.py keyed to the old id; the publisher should rename them to thomas-cole-house-catskill (or leave them to the alias) when this batch goes in.
