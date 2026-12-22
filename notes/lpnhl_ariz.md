# lpnhl_ariz: National Historic Landmarks, Arizona
state: Arizona
region: az
date: 2026-12-22
places: 16
file: data_lpnhl_ariz.py

## What this batch is

Sixteen National Historic Landmarks in Arizona (all region `az`) from Wikipedia's list of the state's Landmarks: Grand Canyon Village, its Power House and its Park Operations Building; Hoover Dam; the mission ruins of Guevavi and Calabazas and the Tumacácori Museum; Fort Huachuca's Old Post; Fort Apache; the Navajo Nation Council Chamber; Old Oraibi; Casa Malpaís; S'edav Va'aki (Pueblo Grande); the Desert Laboratory; the Painted Desert Inn; and Poston. Read: Wikipedia for each, the Landmark nomination forms that opened (Casa Malpaís, Desert Laboratory, Fort Huachuca, Park Operations Building, Power House, Hoover Dam, Painted Desert Inn, Tumacácori Museum, Council Chamber), and the pages of whoever runs the place for access and hours. Not checked: interiors; the Fort Huachuca museum's hours; the Painted Desert Inn's own hours; whether anyone may enter the Power House; the forms for Fort Apache, Old Oraibi, Pueblo Grande, Guevavi, Grand Canyon Village and Poston, which answered an error. The Casa Malpaís pin is on the museum where tours start, because the form keeps the ruins' position back. The Park Operations Building pin is good to about a building: trees hide the roofs. Places on Native land are in only where a page of the people who manage them, or their own cultural office, says visitors may come. For Old Oraibi those pages speak of the Hopi villages in general, not of Oraibi by name, so a second look at that entry is worth having. For Poston the tribes' page lists the monument only, so the pin is on the monument and the school is described from the road.

## Leads

| Name | Town, State | What is known | What is missing |
|---|---|---|---|
| Grand Canyon Lodge | North Rim, AZ | Landmark 82001721, about 36.19735, -112.05284. Built 1927-28 by the Utah Parks Company to Gilbert Stanley Underwood's design, in Kaibab limestone and ponderosa logs; burned September 1, 1932, rebuilt 1936-37 on its own stonework; destroyed July 13, 2025 by the Dragon Bravo Fire. The Park Service's North Rim status page (December 8, 2026) says demolition was followed by stabilization, that a rebuild is being planned, that the lodge area and Bright Angel Point Trail are closed, and that the North Rim road is closed until about May 15, 2027 | A page saying what stands now (walls, chimneys, terraces, which cabins) and whether people may go near |
| Klagetoh Chapter House | Klagetoh, AZ | Navajo chapter house on the Landmark list; a working local meeting house on Navajo Nation land | A page of the chapter or the Navajo Nation that invites visitors |
| Sage Memorial Hospital School of Nursing | Ganado, AZ | Landmark 09000082, about 35.7110, -109.5434. The first accredited nursing school for Native American women, on a hospital campus still in use on Navajo Nation land | A page of the hospital or the Navajo Nation that says visitors may come |
| Gatlin Site | Gila Bend, AZ | Landmark: a Hohokam platform mound owned by the town; Wikipedia says a park was being developed | Whether the park opened, its hours, and what there is to see besides a bare mound |
| Fort Yuma | Winterhaven, CA | The California side of the Yuma Crossing Landmark, on Quechan land. The Arizona side is on the map as the Territorial Prison and the Quartermaster Depot | What of the fort stands and whether the tribe invites visitors |

## Tips

- The Landmark list's coordinates for buildings in Grand Canyon Village are in the old map datum: the real building is about 200 metres north and 60 metres west of the point.
- `tools/nom.py` finds Poston's monument by name ("Poston Memorial Monument, Arizona").
