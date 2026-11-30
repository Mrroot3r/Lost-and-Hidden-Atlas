# ab_mxqe: Alberta: a Ukrainian cathedral, a log blacksmith shop, a Carnegie library, a flatiron bank and a cobblestone manor
state: Alberta
region: ab
date: 2026-11-30
places: 13
file: data_ab_mxqe.py

## What this batch is
Thirteen standing buildings in Alberta (92 places before, 105 after; Alberta was the thinnest region when the session began), spread over Edmonton (St. Josaphat Cathedral, McKay Avenue School, Goodridge Block), Calgary (Hunt House, Memorial Park Library, Heritage Hall at SAIT), Medicine Hat (Cypress Club), Lethbridge (Chinese Free Masons Building), Cardston (Cobblestone Manor), Lacombe (Flat Iron Building), Camrose (Bailey Theatre), Fort Saskatchewan (the 1909 courthouse museum) and Sexsmith (a 1916 log blacksmith shop). Every place was read from its statement on historicplaces.ca, one page at a time. Hours came from the library's and the city's own pages (Memorial Park Library, Fort Heritage Precinct), the school board's contact page (McKay Avenue School) and web-search results that quote a page (parish, Fort Calgary, Cobblestone Manor, Sexsmith society); where none could be read the hours are "?". Not checked: any interior, whether Heritage Hall, the Cypress Club, the Goodridge Block or the Chinese Free Masons Building can be visited, who owns the Lacombe Flat Iron Building today (a 2019 report said for sale; a listing says the museum has moved in), and the cathedral's tour times. The Hunt House pin is only the neighbourhood (a Commons photograph of the cabin is tagged about 190 m north of the geocoder's named-place match); Heritage Hall's pin is a geocoder named-place match 100 m east of the Register's coordinate; both are marked as approximate. Built dates were not recorded with built.py (the sources give years, not days).

## Leads
| Place | Where | What is known | What is missing |
|---|---|---|---|
| Medicine Hat Clay Industries (national historic site) | Medicine Hat, AB (50.0314, -110.648) | Register id 12133: the kiln and factory landscape along the North Flats rail spur; Medalta is already on the map | Which separate factory remains (Hycroft, Alberta Clay Products, I-XL) stand and can be seen; a pin that does not clash with Medalta |
| Delph Ukrainian Catholic Church (Presentation of the Blessed Virgin Mary) | near Lamont, AB (54.0148, -112.677) | Register id 7921: 1917 cruciform wooden church, interior painted by Peter Lipinski in 1925, 1939 fieldstone bell tower | Left out because Lamont County already has two churches on the map; a good addition for a later pass |
| Melsness Mercantile Building | Valhalla Centre, AB | Register id 5185: 1923 false-front store and post office | Left out because the Ronning Homestead is nearby; pin not looked up |
| St. Augustine's Roman Catholic Mission | near Peace River, AB (56.155, -117.445) | Register id 11611 | The Register page would not load (2.8 KB, empty) |
| Fort Whoop-Up, Rundle's Mission, Leduc No. 1 well, Maligne Lake Chalet, Central Memorial Park | Lethbridge, Pigeon Lake, Devon, Jasper, Calgary | Named on the National Historic Sites list or the Register | Not read |

## Tips
- `choose.py --thinnest` worked and gave Alberta; its "what is left" count says no National Register list exists for a Canadian province, as the guide warns.
- historicplaces.ca pages for 17 ids read at 4-second pauses with no reset, using a small shell loop that retries a page under 3,000 bytes; the SOS statement sits between "Share |" and "Character-Defining".
- The Register's street address for the Hunt House (806 9 Avenue SE) geocodes onto the roadway; the ArcGIS geocoder's named-place match "Hunt House" is nearer but a Commons photo is tagged 190 m from it. A visit would settle it.
- The Goodridge Block has two addresses in two sources (9648 and 9696 Jasper Avenue); 9696 is the corner of 97 Street and the one used for the pin.
- `photo_find.py look` on five Alberta places ran about four minutes; start it in the background.
- Web search results quote hours well for municipal and library pages; the Fort Calgary, Bailey Theatre and parish listings gave no official hours, so those entries say "check before going".
