# ab_pcxe: Alberta: fur-trade posts, a mission, the Leduc oil well, a Jasper chalet and city landmarks
state: Alberta
region: ab
date: 2026-12-04
places: 9
file: data_ab_pcxe.py

## What this batch is
Nine places in Alberta (116 before, 125 after; the thinnest region when the session began): Fort Whoop-Up (Lethbridge replica and original site), Rundle's Mission (Pigeon Lake), Fort Augustus and Fort Edmonton's first sites (Lamoureux), Fort Fork (Peace River), the Maligne Lake Chalet (Jasper), the Leduc No. 1 well site, Old Stephen Avenue and the Fairmont Palliser (Calgary), and the Princess Theatre (Edmonton). Register statements on historicplaces.ca and Parks Canada's Maligne pages were read with page.py; Wikipedia raw text gave coordinates and some facts. Hours for Fort Whoop-Up came from web-search results quoting the Galt Museum's pages (its own site would not open from the shell), so they are marked seasonal and to be checked. Not checked: hours for the Canadian Energy Museum, the Palliser's public rooms, who owns the land at the three archaeological sites (Rundle's Mission, Fort Augustus, Fort Fork), the 2024 Jasper fire's effect on the Maligne chalet (the aerial showed a cleared patch with stacked material at the pin and no clear roof), and the Princess Theatre's builder and Provincial Historic Resource status (taken from a search summary and Wikipedia, not the provincial Register). The Rundle's Mission pin follows one of two coordinates 9 km apart. Pictures: Palliser and Princess found on Commons; none fit the Maligne chalet.

## Leads
| Place | Where | What is known | What is missing |
|---|---|---|---|
| Fort Assiniboine (1824 post, 1980 replica) | Woodlands County, AB (54.3342, -114.7747) | National Historic Site; a replica and museum stand at the site (Wikipedia) | The domain fortassiniboine.ca now carries loan advertising, so no manager page was read: find the museum's real page for hours |
| Medicine Hat Clay Industries (I-XL, Hycroft, Alberta Clay Products sites) | Medicine Hat, AB | National Historic Site, 1.2 km spur of clay works (Register, id 12133); Medalta is already on the map | Which factory remnants stand and how to see them |
| Abbot Pass Refuge Cabin | Banff National Park, AB (51.364, -116.290) | 1922 alpine hut; Wikipedia says repair was abandoned as it was deemed irreparable | What stands now; a Parks Canada or Alpine Club page |
| Earthlodge Village; Old Women's Buffalo Jump; Head-Smashed-In Buffalo Jump; Writing-on-Stone | Gleichen, Cayley, Fort Macleod, Milk River | National Historic Sites (federal list) | Nothing read about what can be seen or about access |
| Reader Rock Garden | Calgary, AB (51.0299, -114.055) | National Historic Site, begun 1913 | No Wikipedia article; Register page not read |

## Tips
- tools/choose.py --thinnest works; gaps.py cannot count for a Canadian province, as the output says.
- historicplaces.ca pages read well with page.py --all; a small shell function that prints only the text from "Share |" to "Location of Supporting" keeps the output short.
- The Wikipedia coordinates for Fort Whoop-Up fall on the 1967 replica, not the original site.
- An OpenStreetMap building query (osmnear.py, buildings) found the Maligne boathouse and confirmed the Princess Theatre's address.
- The check refuses a street entry whose name contains the name of a shop on it (Stephen Avenue and the Bay): add apart=.
