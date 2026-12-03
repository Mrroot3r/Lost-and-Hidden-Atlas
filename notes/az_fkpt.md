# az_fkpt: Arizona: Safford, Bonita, Miami and the Coolidge Dam
state: Arizona
region: az
date: 2026-12-03
places: 10
file: data_az_fkpt.py

## What this batch is
Ten places in Graham and Gila counties, Arizona: in Safford the Graham County Courthouse (1916), the Oddfellows Home (1921), the Arizona Bank and Trust (1920), the Woman's Club (1930) and the Southern Pacific depot (1928); near Bonita the Sierra Bonita Ranch and the Bonita Store (1882); in Miami the Bullion Plaza School (1923); the US 60 Salt River Canyon Bridge (1933-34) and the Coolidge Dam. Facts come from the National Register records and forms (tools/form.py, mostly 1987 survey forms), Wikipedia articles read with wiki_raw.py, the NPS places page for the ranch, and web search results. Not checked: present use and interiors (the 1987 forms are 39 years old; the depot's present state rests on a 2022 Waymarking listing), hours for the Oddfellows Home library and the Bullion Plaza Museum (a search result for the museum), whether Coolidge Dam needs a tribal permit to look at, brick colour of three buildings. The Buena Vista Hotel in Safford was left out: Wikipedia says it was demolished in 1994. The Register point for the Salt River Canyon Bridge fell in woods 1.4 km off; the pin is OpenStreetMap's bridge. Pictures: five picked from Commons by the finder.

## Leads
| Place | Where | What is known | What is missing |
|---|---|---|---|
| Safford High School (1915, H. O. Jaastad) | Safford, AZ (32.8282, -109.7138 Register) | 1987 form: Mission Revival school, continuous school use since 1915; Wikipedia says the original building served until 1979-80 | Whether the 1915 building still stands |
| Other Safford Register houses (Welker, Talley, Ridgway, Packer, Bingham and about 12 more) | Safford, AZ | Safford Multiple Resource Area, 1987 forms exist | Pins and a decision which are worth a visit; most are private houses |
| Webb Peak, West Peak and Heliograph lookout towers | Graham County (32.71, -109.92) | National Register structures | Not read; access on Coronado National Forest |
| Gila County: Globe Elks Building, Gila Valley Bank, Reppy Avenue and other Miami Luten bridges, Pine and Strawberry buildings | Gila County, AZ | Register listings | Not read |

## Tips
- tools/pincheck.py reads the built data: rebuild with all.sh after moving a pin before checking it again.
- photo_find.py set <id> none needs a reason; a bare word fails silently when its output is cut off.
- Register points for bridges can be over a kilometre off: osmnear.py with the highways layer found the bridge.
