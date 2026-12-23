# light_mi1: Lighthouses, Michigan (first part)

## What this batch is

53 Michigan lighthouses the Atlas did not have, from the first half of the state's list (Alpena to Manitou Island) and a few names from A to H the list leaves out. Each was read on Lighthousefriends.com and the Lighthouse Directory's Michigan pages, most on Wikipedia and in the National Register record too, and hours on the page of whoever runs the light.

What was not checked, or stands on weak ground:

- Detroit River, Gravelly Shoal, Grays Reef and Lansing Shoals stand in open water that no aerial covers, so their pins are the published positions, not looked at. Escanaba's pin comes from the government topographic map, which marks a lighthouse there.
- The Grand Haven keeper's house and the Manistee keeper's house are pinned to the right bluff and the right street end only; which house it is was not worked out.
- The Au Sable Pierhead Light at Oscoda is pinned to the right block on US 23; the aerial does not show it plainly. Lighthousefriends.com prints that spot as the light's former site, but the street crossings put it where its words say the light stands now.
- Eagle River: the Directory says stone and Lighthousefriends.com says brick for the present house, so brick is left open. The Grand Haven keeper's house is brick in one source and rubblestone in another.
- Holland Harbor and Harbor Beach have brick under a metal skin by one source each, so they are marked as covered walls that may be brick.
- Hours given for 2026 will need new dates in 2027 (Little Sable Point, Ludington, Manistee, Harbor Beach, Cheboygan, Grand Haven).
- Who owns the Detroit River Light, the Lower Entrance Light and Charity Island's tower now is not settled.

## Leads

| Name | Town, State | What is known | What is missing |
|---|---|---|---|
| Lake St. Clair Light | St. Clair Shores, Michigan | Built 1938 to 1941 with Public Works money; replaced the first radio-controlled lightship in the country; white with a green band, about 40 ft; Coast Guard. Lighthousefriends.com puts it at 42.46539, -82.75452, read here as on the American side of the lake, not confirmed against a chart | check.py reads that spot as Ontario (the outline in the lake is more than 3 km off), so it was left out. An entry is written (in the working folder, not here) and only needs the state-line check to let it by |
| St. Marys River Upper Range Rear keeper's house, Birch Point | Brimley area, Michigan | The old keeper's house survives beside a modern light; private, seen from the water | A position and a date |
| Grand Island Harbor range keeper's house of 1868 | Munising, Michigan | Moved to Oak and Superior Streets without its tower; a private home | Which house it is |
| Detroit Waterworks intake crib | Detroit River, Michigan | A round stone crib in the river with a light on it | A date and a source |
| Grand Haven North Pierhead tower | Ferrysburg, Michigan | A steel frame light moved to the entrance of the Coast Guard's park on North Shore Drive | When it was built |
| Kalamazoo River Light (Saugatuck) | Saugatuck, Michigan | Gone: wrecked by a tornado on April 3, 1956. Beams and the 1859 date stone were built into a private house on the old foundation; a copy of 2002 stands elsewhere | Nothing more to find; not an entry |
| Belle Isle Light | Detroit, Michigan | Gone: pulled down in 1941. The Livingstone light on the island is in this batch | Not an entry |
| Mama Juda lights | Detroit River, Michigan | Gone: washed away about 1950, and the island with them by 1960 | Not an entry |
| Clinton River, Ecorse (two), Gibraltar, Harwood Point front, Grassy Island South and Frankfort South lights | Michigan | Gone; at Frankfort a modern tube stands in its place | Not entries |
| DeTour Point keeper's house | DeTour Village, Michigan | Gone: burned in April 2021 | Not an entry |

Left out as modern, with nothing old beside them: Au Sable North Pierhead (its tower of 1912 is in the batch at Oscoda), Caseville, Grosse Ile South Channel, Manning Memorial, Mariners Memorial, Marquette Breakwater Outer (its old tower was pulled down in 1986), Calcite breakwater, Gull Island, the Fort Gratiot ranges and Brush Point.

## Tips

- Lighthousefriends.com and the Lighthouse Directory open only with the web fetch tool, not from the shell. Ask about one claim at a time, true, false or not stated: a second reading corrected about thirty details a first summary had blurred.
- `tools/osmnear.py <lat> <lon> 700 tourism buildings -g light` finds the mapped lighthouse building for about half of these and fixes the pin at once.
- Where the satellite picture is blank over water, the scanned government topographic map (USA_Topo_Maps tiles) marks some lights near shore, as at Escanaba.
- One keeper's story runs through two entries: William Wheatley kept Granite Island, drowned off Marquette in 1898, and his widow Mary was given the Eagle Harbor range lights that year.
