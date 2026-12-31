# champaign_il_gzfx: Champaign County, Illinois (December 31, 2026)

## What this batch is
Twenty standing places: eight University of Illinois and campus-area buildings, the older theatres, bank, library and
bridge of Champaign and Urbana, and small-town churches, an iron bridge and an opera house (Mahomet, Flatville,
Ivesdale, Homer). Sources: National Register records and the state's copies of the nominations (scans read with
tesseract), the Illinois survey (HARGIS), Wikipedia, the county church-site tour on Clio, and the operators' pages.
Pins were checked on the state's 2025 leaf-off aerial (IL_Blk2_East_2025).

Not checked: any interior, anything from the ground, parking lots (none found by tools/parking.py), service times of the
churches, whether the Hazen Bridge deck may be walked. Mahomet Baptist, Flatville, Ivesdale and Homer have no picture.
The Burnham Athenaeum's present use was not checked.

## Leads
| Place | Where | What is missing |
|---|---|---|
| Chanute Field Historic District (06000594) | Rantoul | which of the 1917-1941 buildings still stand |
| Eastern Star Building, 1892 | Homer, northeast corner of Wabash and Main | a current look at the front; survey card only |
| First National Bank building, 1891 | Ivesdale, Third and Chapin | which building it is today; survey card only |
| First Presbyterian Church, stone, 1892 | Tolono, Vine and Vorcey | a picture; Clio has its history (theclio.com/entry/199918) |
| Fraternity and sorority houses (about 20 listings) | Champaign, Urbana | pictures; one shared state file describes them all |
| Lincoln Building, Inman Hotel, Vriner's, Illinois Traction Building, U.S. Post Office | Champaign | read about the forms, not written up |
| Griggs House, Ricker House, Solon House, Royer House, Elm Street Court | Urbana, Champaign | not written up; the Register map point of the Ricker House is wrong |
| Mattis House (10000993) | Champaign | form.py says the state file opens with a removal; check before doing anything |

## Tips
- HARGIS small-town points sit on street intersections; its scanned survey cards are mostly blank forms.
- Clio's county church-site tour (2023-2025) covers rural and village churches with dates and addresses.
- The fraternity listings all point to one 104,000-character multiple-property file.
- Direct fetches of Commons and Wikipedia pictures hit a rate limit fast; use tools/photo_find.py look.
