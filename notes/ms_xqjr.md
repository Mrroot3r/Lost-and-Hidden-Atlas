# ms_xqjr: Mississippi: Port Gibson, Alcorn and Greenwood
state: Mississippi
region: ms
date: 2026-11-29
places: 7
file: data_ms_xqjr.py

## What this batch is
Seven places in Mississippi (74 before, 81 after), claimed with `choose.py --thinnest`: Canemount, the Port Gibson Oil Works mill, the Old Depot, the Chamberlain-Hunt Academy campus and Valley of the Moon Bridge in Claiborne County, and the Keesler Bridge and Wesley Memorial Methodist Church in Greenwood (Leflore County). Sources: National Register records and forms (`form.py`), Wikipedia raw text, the Greenwood Commonwealth, Delta Daily News and Visit Greenwood pages, and web-search result text for a few current-condition facts (marked in the entries). Not checked: any owner or current use (the forms are from 1971 to 2005), whether the Old Depot is still a restaurant, whether the Oil Works machinery is gone, interiors, service times and hours. Pins were looked at on the aerial; Canemount and Valley of the Moon Bridge are `site` because the structure is 40 to 45 m from the Register point. Three more places were researched and left out because their pins could not be put on the structure (see Leads). The batch is short because most Register listings in Claiborne and Leflore are private houses or districts with a form of a few lines.

## Leads
| Place | Where | What is known | What is missing |
|---|---|---|---|
| Van Dorn House | Van Dorn Drive, Port Gibson, MS (Wikipedia gives 31.94,-91.0375, which is woods on the aerial) | Brick house of about 1830 for Peter Van Dorn; given to the state archives in 1972 (Wikipedia, Register form 1971 and its 40,000-character text) | Where the house stands (the street geocodes near 31.948,-90.978 but no hilltop house showed there), and whether it opens to visitors |
| Widow's Creek Bridge | County road southwest of Port Gibson, MS (Register UTM gives about 31.9401,-91.0508; the first point tried, 31.9419,-91.0509, and this one are both woods) | 1917 Pratt half-hip pony truss, 60 ft, kept in 1983 by agreement with the county (Register form) | The road and a coordinate on the bridge |
| Wildwood Plantation Commissary and Shop | County Road 626, west of Money, MS (form gives 33.625833,-90.238333, which is open field beside a canal) | Brick store of about 1945 and a shed of about 1930 on a 5,000-acre farm (Register form, 2013) | A coordinate on the buildings |
| Old Brickyard Place | Anthony Street, Port Gibson, MS | Brickyard office of about 1880 (Register form, 1979: private, fair condition) | Whether it still stands and a coordinate |
| Greyhound Lines Station | Greenwood, MS | Streamlined Moderne bus station (Register 2010) | Left out as modern style |

## Tips
- The Wikipedia and Register coordinates for small Mississippi bridges and country houses were wrong (woods or fields) for three of ten pins; the Register's UTM for bridges is rough to 200 m. A county road map or a street-level source is needed before these can be pinned.
- Register forms for the 1979 Port Gibson listings are a few lines of photo captions; they give no description. Wikipedia has only stubs for most. SAH Archipedia and HMdb returned 403 to `page.py` here.
- `tools/geo.py` on a street name returns the middle of the street, not the house.
