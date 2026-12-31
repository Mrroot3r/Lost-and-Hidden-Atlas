# il_jwdw: Illinois: Jefferson and Hamilton Counties
state: Illinois
region: il
date: 2026-12-31
places: 19
file: data_il_jwdw.py

## What this batch is
19 places in Jefferson and Hamilton Counties (McLeansboro, Dahlgren, Belle Rive, Mount Vernon, Bonnie). Read from the
state survey (HARGIS, records, forms and photos), state Register copies (scans, read with OCR), Wikipedia, and pages
of the people who run the places. Pins and "still standing" were checked on the state's 2025 leaf-off aerial and on
Esri. Not checked: nothing on the ground; for most 1970s survey buildings the front could not be seen, only the roof
from the air; service times for St. James and hours for the Granada are not given by any page read. Five pictures
(Nyttend, public domain); src/photos.json is not part of this pull request.

## Leads
Places you read about and could not finish. Gone on the 2025 aerial (not leads): Ina Grade School, Nason Coal Mine,
Mount Vernon High School, the Mount Vernon depots, Stelle Mansion, Broughton Depot, McLeansboro depot and West Side
School, Hopewell Church, Mt. Pleasant Church.

| Place | Where | What is known | What is missing |
|---|---|---|---|
| St. John the Baptist church and rectory | Piopolis, IL | Survey record; both show on the 2025 aerial | A build date and a picture |
| St. Mary of the Immaculate Conception church | Mount Vernon, IL | A Commons picture exists | Picture not examined, no date read |
| Trinity Episcopal church | Mount Vernon, IL | Survey says it was moved | A date and the present spot |
| Riddle Inn (Burns Inn), 1840 | Jefferson or Hamilton County, IL | Ruinous in the 1970s survey | Location and whether anything is left |
| Mercedes Green double log cabin, 1844 and 1869 | rural, Jefferson or Hamilton County, IL | Survey record | Not visible from the air; a ground photo |
| Iron bridge over Puncheon Creek, 1911 | rural Hamilton County, IL | Survey record | Whether it still stands |
| Dahlgren Baptist Church | Dahlgren, IL | Survey record | The tower seems gone; a ground photo |

## Tips
- IL_Blk4_East_2025 (data.isgs.illinois.edu ImageServer) covers both counties.
- HARGIS points often sit on street corners; tools/geo.py plus the aerial lands on the building.
- The Register point for the C. H. Judd House is about 600 m off, in woods; the survey point has the house.
- State Register copies are scans: tesseract is needed.
