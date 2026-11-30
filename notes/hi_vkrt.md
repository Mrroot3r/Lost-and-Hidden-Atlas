# hi_vkrt: Kauaʻi
state: Hawaii
region: hi
date: 2026-11-30
places: 10
file: data_hi_vkrt.py

## What this batch is
Ten places on Kauaʻi, drawn from the National Register listings the Atlas lacked (`tools/gaps.py hi "Kauai"`): Kong Lung Store and Kīlauea School (Kīlauea), the Haraguchi Rice Mill and Hanalei Pier (Hanalei), Coco Palms Resort and the ʻŌpaekaʻa Road Bridge (Wailua/Kapaʻa), the Seto Building (Kapaʻa), and the Yamase Building, the First Hawaiian Bank (Bishop National Bank) and the Gulick-Rowell House (Waimea). Region `hi` was the thinnest ground, taken with `choose.py --thinnest`. Facts come from the Park Service records and forms (`form.py`), Wikipedia (`wiki_raw.py`), the Haraguchi Rice Mill's own page (`page.py`) and web search results (Kong Lung hours, Coco Palms status). Not checked: interiors; current tenants and hours of the Kong Lung shops, the Yamase Building, the bank and the Seto Building; whether the ʻŌpaekaʻa bridge has been replaced; whether the Gulick-Rowell House is a home or open. Several pins sit under cloud or trees on the aerial (Yamase, bank, bridge); they rest on address points or OpenStreetMap. The Haraguchi mill shed could not be picked out, so its pin is marked "area".

## Leads
| Place | Where | What is known | What is missing |
|---|---|---|---|
| Līhuʻe Hongwanji Mission | Līhuʻe (21.99256, -159.36603) | Register 78001025: oldest surviving Japanese Buddhist mission on Kauaʻi, begun 1901 (Wikipedia); form holds only photographs | A page from the temple for description and hours |
| Kīlauea plantation houses (Manager's, Head Luna's, Head Bookkeeper's) | Kīlauea (22.2051, -159.4099) | Register 93000774, -75, -77 | Whether they are private homes; no description read |
| Charles Gay House | Waimea (21.9707, -159.6599) | Register 84000203, 1895 frame house with three linked structures; point not given by Wikipedia | Access and a public view |
| Grove Farm Company Locomotives | Puhi (21.9651, -159.3943) | Register 79000761, Hohenzollern and Baldwin locomotives | Where they can be seen today |
| Wailua Complex of Heiaus, Kukui Heiau | Wailua (22.0437, -159.3360) | LEADS.md row; Wailua River State Park | Which heiau to pin; park page and hurricane-closure notices |

## Tips
- `choose.py --thinnest` took Hawaii (90 places) though other states have fewer per region; it ranks whole states.
- konglungstore.com and the First Hawaiian Bank location page would not open from the shell; a web search gave only a 2017 newspaper line for Kong Lung hours.
- A Register point for the Haraguchi Rice Mill is in fields with no building showing; the family's page says its programmes are paused, so a visit needs a booked tour.
