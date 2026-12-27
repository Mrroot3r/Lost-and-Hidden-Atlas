# nc_yhbu: North Carolina: Rowan County
state: North Carolina
region: nc
date: 2026-12-27
places: 32
file: data_nc_yhbu.py

## What this batch is
Rowan County, North Carolina: 25 places in the county, and seven elsewhere in the state that settle waiting leads (Boone twice, Franklin, Rocky Mount, Wilkesboro, Wentworth, Columbia). The county had nine places before. The new ones are the German stone churches near Rockwell, the Presbyterian and Episcopal country churches in the west and north, the depot, houses, bell tower and graveyards of Salisbury, the prison burials and the prison's one surviving building, the Kerr and China Grove mills, the Wil-Cox Bridge, the quarry on Dunn's Mountain and the dam at the Bullhole. Sources: National Register forms (the state's own copies), state marker pages, the City of Salisbury, Rowan County, the Rowan Museum, the Historic Salisbury Foundation, the Salisbury Post, the Department of Veterans Affairs, NC Architects and Builders, Courthouses.co and Wikipedia. All ten leads were settled: six added, three gone, one dropped. The Wilkes lead named two buildings: the jail was added, the Robert Cleveland log house was already on the map. Every pin was looked at on Esri satellite pictures. Not checked: when most of the churches are unlocked, when the inside of Kerr Mill can be seen, whether the Utzman-Chambers House is still shown, the present use of the garrison house and the Wentworth jail, brick color on twelve places. The garrison house pin is at the marker, not on the house. The Boone annex is placed by its street corner alone. The Tyrrell and Rockingham jails are placed by where the sources put them beside or opposite the courthouse. The Wil-Cox parking point comes from OpenStreetMap; the satellite picture is older than the park.

## Leads
| Place | Where | What is known | What is missing |
|---|---|---|---|
| Soldiers Memorial AME Zion Church | Salisbury, 306 North Church Street, 35.67048, -80.46859 | Red pressed brick, 1910 to 1913 by the National Register form, 1906 by the walking tour (RW0052) | Nothing much: ready to write |
| Neely School | China Grove, 215 Neelytown Road, about 35.5998, -80.5569 | One room oak school of 1908 with a bell tower, 14 by 29 feet, built by Rev. Julius Neely; moved about 100 yards in 2014; open at open houses (county landmark report; Salisbury Post) | Which roof it is |
| Setzer School | Salisbury, 1636 Parkview Circle, about 35.6847, -80.4791 | Dovetailed oak log school in use by 1840, closed 1892, moved 11 miles in 1961; shown by appointment (Rowan Museum; state marker page) | Which roof it is |
| Livingstone College buildings | Salisbury | Early brick college buildings and the Price tomb of 1923 (National Register form RW0013) | A pin for each; what stands now |
| John Steele House | Salisbury, 1010 Richard Street, 35.67417, -80.45861 | House of 1799 to 1801, private (form RW0654) | Whether it shows from the street |
| Mount Vernon | near Woodleaf, 35.78833, -80.64444 | Frame plantation house of about 1822 on a private farm; its mill fell down on January 27, 1967 (form RW0008; county landmark report) | Whether it shows from the road |
| Knox Farm | near Cleveland, Knox Road | Farm with a log springhouse, private (form RW0044) | Whether it shows from the road |
| Fort York earthworks | Davidson County, above the Wil-Cox Bridge | Confederate earthworks on the bluff over the Yadkin (Trading Ford Historic District Association) | Whether the public may go there; a position |
| Grimes Mill | Salisbury, 35.67278, -80.46556 | Roller mill burned on January 16, 2013 and was cleared (form RW0049) | Nothing left to see |
| Kesler Mill | Salisbury, 35.67639, -80.46222 | Cotton mill pulled down, smokestack included (city page; Salisbury Post) | Whether anything is left on the site |
| McCanless-Spangler-Lanier house | Salisbury, 630 South Main Street | Demolished in February 2022 | Nothing left to see |

## Tips
- North Carolina keeps its own copies of Register forms at files.nc.gov/ncdcr/nr/RW0012.pdf and the like. The web fetch tool reads them well; the shell cannot reach that site.
- The Register's point for Kerr Mill, copied by Wikipedia, is beside Lower Stone Church, many miles away. The mill is at 35.64778, -80.64802. The points for Organ Church and St. Andrew's at Woodleaf are 190 and 100 meters off.
- House numbers on Salisbury streets land in the wrong part of the block on the map search. Use the building's description and the aerial.
- The Atlas already had the Robert Cleveland log house at Wilkesboro; start.py for the county does not show leads that are already on the map elsewhere.
