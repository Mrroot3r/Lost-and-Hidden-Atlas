# hi_dhgt: Honolulu, Waipahu, Maui and Kauaʻi
state: Hawaii
region: hi
date: 2026-12-03
places: 9
file: data_hi_dhgt.py

## What this batch is
Nine places from National Register listings the Atlas lacked (`tools/gaps.py hi`): St. Andrew's Cathedral, the Honolulu Museum of Art and Palama Fire Station (Oʻahu), the site of the Marigold Building (Waipahu, now gone), the Maui Jinsha Mission, Hana courthouse, Kahului Railroad Administration Building and Kaupo School (Maui), and the Kilauea Plantation Manager's House (Kauaʻi). Facts come from the Park Service records and forms (`tools/form.py`), Wikipedia (`wiki_raw.py`) and the museum's and Hana Cultural Center's own pages. Not checked: interiors, present owners and use, parking, hours for St. Andrew's (its own page would not open; search results disagree), and the Hana Cultural Center's page carries 2019 dates. Pins: the aerial cannot show small old buildings in Honolulu and Wailuku; Palama, Maui Jinsha, Kaupo (under cloud) and the Marigold site are `site` or `area`. Places were chosen across three islands, not one county. No dates or colours were recorded with `built.py`; the Maui Jinsha form gives construction beginning October 1915.

## Leads
Places you read about and could not finish. One row each; delete the example row. Leave the table header.

| Place | Where | What is known | What is missing |
|---|---|---|---|
| Puʻuʻopae Bridge | Kapaʻa, Kauaʻi (22.06648, -159.37026, Register list) | Built March to July 1915 by J. H. Moragne; form 05000536 | The list point falls in pasture 360 m from Puʻuʻopae Road; the crossing is not found |
| Waialua Agricultural Co. Engine No. 6 | Lualualei, Oʻahu (21.42529, -158.13670) | Locomotive built in Hawaii 1916; form 74000719 | Where it is kept and shown today |
| Kawailoa Ryusenji Temple | Haleiwa, Oʻahu (21.60722, -158.08114) | Register 78001019, 1914-1918, builder Kumazo Miyasaki | Form is photographs only; no source read |
| Lihue Hongwanji Mission, Maʻalaea General Store, Bond District, Hanalei School | Kauaʻi, Maui, Hawaiʻi | Register listings with readable forms | Not reached |

## Tips
- Commons descriptions can say a listed building is gone: a photo caption showed the Marigold Building had been demolished, which neither the Register record nor Wikipedia says. Run `photo_find.py look` before writing a standing place up.
- Honolulu and Wailuku aerials at pincheck scale are too crowded to pick out a small old building; the address geocoder (`geo.py`) was the better check.
