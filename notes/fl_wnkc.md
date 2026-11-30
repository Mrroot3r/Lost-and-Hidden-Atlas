# fl_wnkc: Florida: Hillsborough County
state: Florida
region: fl
date: 2026-11-30
places: 13
file: data_fl_wnkc.py

## What this batch is
Thirteen National Register listings in Hillsborough County, drawn with `choose.py --thinnest` (Florida, 86 places before): Plant City (depot museum, bank, high school, Bing Rooming House, Standard Oil station), Fort Foster, Ruskin (Miller and Dickman houses), and Tampa (Centro Asturiano, Old Children's Home, Palmerin Hotel, St. James House of Prayer, Leiman House). Read with `form.py` (Park Service record and form), `wiki_raw.py`, and web-search results that quote managing bodies' pages for hours. Not checked: any interior, owners, parking (street parking assumed), present use of the Children's Home, Standard Oil station, Dickman and Miller houses. Hours for the depot museum, Bing museum, Fort Foster, Centro Asturiano and the church come from search-result quotes, and pages disagree for Bing and Fort Foster. Pins: the Register points for the bank (about 1 km off), Miller House (address lookup 1 km off), Bing and Fort Foster could not be matched on the aerial; those are `area` or `site` pins. Brick: bank is buff (Commons picture), school red (form); most others `?`.

## Leads
| Place | Where | What is known | What is missing |
|---|---|---|---|
| Tampa Heights, Hyde Park, West Tampa, Seminole Heights and Plant City historic districts; Davis Islands houses | Tampa and Plant City, FL | 72 Register listings in Hillsborough County were left, including a dozen Davis Islands houses and many Tampa schools | Choose single buildings with a source; Perry Harvey, Michigan Avenue Bridge, SS American Victory not done |
| Ruskin: Lamb House (07001049) | Ruskin, FL | Queen Anne house of 1910, Register listed | Form read only for its record; not written up |
| Plant City: Turkey Creek School, Glover School | Plant City, FL | Commons has pictures of the 1927 Turkey Creek School | Register forms not read |

## Tips
- The Register's coordinates for Plant City and Ruskin listings can be a kilometre off (bank, Miller House): check against an address lookup before trusting `exact`.
- After `publish.sh` stopped once for a moved main, `resync.sh` left stale tools in the workspace (data_b.py without `arch`); re-running `setup.sh` and copying my data and pics files back fixed it.
- `tools/nom.py` finds house numbers well in Plant City but returns only a street for some Allen Street addresses.
