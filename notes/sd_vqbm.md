# sd_vqbm: Union and Edmunds counties, South Dakota: old churches, a depot, a country school and the Ipswich granite
state: South Dakota
region: sd
date: 2026-12-02
places: 13
file: data_sd_vqbm.py

## What this batch is
Thirteen National Register buildings in two corners of South Dakota, the state with the fewest places on the map when this run started: seven in Union County (Jefferson, Richland, Spink, Beresford, Alcester) and six in Ipswich and Bowdle, Edmunds County. Facts come from the Park Service records and Register forms (`tools/form.py`) and Wikipedia (`tools/wiki_raw.py`). Pictures came from Commons through `photo_find.py` (depot, Star School, Nora Store, Hyden House; the Beebe library, the land office and the Beebe House have none).
Not checked: any interior, any church's service times (web listings disagreed and no parish page was read), any hours, who runs the Beresford depot or Nora Store now, whether the Fireplace Bar still operates. The Ipswich library's own page and its host (mpb.mileupmarketing.com) could not be opened from this session, so its hours are `?`; search listings gave Tuesday to Thursday or Friday, so call before going.
Pins: the Wikipedia/Register coordinates for the Ipswich library, bank and land office and the Bowdle bank fall in fields or a cemetery south of town, and the Nora Store's falls in a field. Those pins were replaced by address lookups or the hamlet, are marked `area` or `site`, and none of the buildings was picked out on the aerial. A Commons photo of the Nora Store is taken 182 m from its pin, so that pin is rough. The Hyden House and Bulow House pins sit on town lots and were not picked out either.
The batch is spread over two counties rather than one state-wide scatter because the tools showed few other counties with enough unlisted Register places.

## Leads
| Place | Where | What is known | What is missing |
|---|---|---|---|
| Edmunds County Courthouse | Ipswich, SD (45.44571, -99.02590) | 1931 Art Deco courthouse, Register 2000 | Left out as modernist style; a person may decide |
| Ipswich Baptist Church | Ipswich, SD | 1924 Gothic Revival by Ursa Louis Freed, Register 1978 (Wikipedia) | Form not read; no photo or pin check |
| J. W. Parmley House, Ipswich Masonic Temple | Ipswich, SD | Register listings 80003720, 100005320 | No source read |
| Bierman Barn; Krueger Barn | Mansfield and Wetonka, Edmunds County | Register listings 96001230, 100009043 | Forms not read; private farms |
| Murtha House and Brick Yard | Elk Point, SD (42.69055, -96.69246) | Register 82003945, 1867 to 1897, brickyard | Form is photographs only; nothing says what survives |
| Reedy House, Larson Home | Beresford, SD | Register 84000605, 85003451 | Forms fetched but not written up; Wikipedia says the Reedy summer kitchen is gone |
| Swanson House (1911 Prairie farmhouse) | Alcester, SD | Register 06000461 | Form read, private farm, left out |
| Hultgren Farm | Big Springs, Union County | Register 03001536 | Private farm, left out |
| Minnehaha County | Sioux Falls area | 48 Register listings the Atlas lacks per `gaps.py` | Not started |

## Tips
- `choose.py --claim ... --thinnest` works and gave South Dakota at 102 places.
- Register-list coordinates for small Dakota towns are often a mile off (Ipswich ones all fell south of town); `geo.py` with the street address was closer. Run it before the pin check.
- `form.py` text for 1970s forms is OCR with the interesting parts after the second "DESCRIPTION"; grep for the building's own name instead of reading from the top.
- `parking.py` takes latitude and longitude as two arguments, not one comma pair.
