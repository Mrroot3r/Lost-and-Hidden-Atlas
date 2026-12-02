# az_xugl: Arizona: Coconino County
state: Arizona
region: az
date: 2026-11-30
places: 11
file: data_az_xugl.py

## What this batch is
Eleven places in Coconino County, Arizona, drawn as the state with the fewest places (86 before, 97 after): on the South Rim El Tovar, the Grand Canyon Depot, Hopi House, the Buckey O'Neill Cabin, Hermits Rest and Desert View Watchtower; in Flagstaff the Weatherford Hotel and Lowell Observatory; the Tuba Trading Post at Tuba City; Lees Ferry and Lonely Dell Ranch; and the Williams Historic Business District. Facts come from Wikipedia articles read as raw text, the Register records (tools/form.py) and Lowell Observatory's own visit page for hours. Not checked: the hours of every Grand Canyon building (the park's page gives only the South Rim's year-round opening), Hermit Road's private-car rules, whether the Tuba trading post is still a shop, which Lonely Dell buildings can be entered, interiors, and all brick answers marked '?'. The NHL forms for El Tovar, the Depot and the Colter buildings are photo sheets or belong to other listings, so only Wikipedia and the Register records were used for them. Pins were checked on the aerial; the Desert View pin was moved 34 m onto the tower. The finder found a Wikipedia picture for all eleven.

## Leads
| Place | Where | What is known | What is missing |
|---|---|---|---|
| Ash Fork Steel Dam | Ash Fork, AZ (35.22533, -112.41575) | Register 76000373, built 1897 to 1900 by the Santa Fe railroad; the form is photographs only | A source describing it and whether the public can see it |
| Krenz-Kerley Trading Post | Tuba City, AZ (36.13145, -111.23975) | Register 98001040: Colonial Revival, 1915 and 1926, stone; the form says it is now Navajo Nation offices | Present use and whether the outside can be seen from the street |
| Fray Marcos Hotel and the Williams buildings | Williams, AZ (35.2505, -112.18839) | Wikipedia lists the Cabinet Saloon, Pollock Building, Tetzlaff Building; only the district is on the map | Sources and pins for each building |
| Lookout cabins and towers (Moqui, Mormon Lake, Kendrick, Volunteer, Woody Mountain) | Coconino National Forest, AZ | Register 1987 listings 87002457 to 87002482 | Not read; Forest Service pages for access |
| Flagstaff downtown houses and Railroad Addition | Flagstaff, AZ | About 30 Register listings near the Weatherford (Bank Hotel 77000232, Ashurst, Milligan, Prochnow houses) | Only the Riordan Mansion and Weatherford are on the map |

## Tips
- tools/form.py on Grand Canyon listings (74000334, 74000337) returned photo sheets and another listing's text: use Wikipedia and the NPS records there.
- The Grand Canyon NPS hours page lists only links to each facility; the Hopi House and Hermits Rest hours are on Xanterra's or the Grand Canyon Conservancy's pages, not tried.
- tools/choose.py --thinnest worked and gave the whole state; start.py "Flagstaff, Arizona" then gave a good briefing for the county.
