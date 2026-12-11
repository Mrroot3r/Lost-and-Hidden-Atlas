# furn_south_akue: Iron furnaces, the South and the Ozarks
state: Georgia, Missouri, North Carolina, South Carolina, Texas
region: ga, mo, nc, sc, tx
date: 2026-12-11
places: 12
file: data_furn_south_akue.py

## What this batch is
Twelve charcoal-era iron furnaces, furnace ruins and furnace markers in Missouri, North Carolina, South Carolina, Georgia and Texas (Alabama, Tennessee, Kentucky and Virginia were done in an earlier pass). Missouri: the Scotia stack (Huzzah Conservation Area), the Ozark (Knotwell) stack near Newburg, whose keystone names its builder, and the Battle of Pilot Knob iron furnace marker. North Carolina: Moratock (Stokes County park), Endor (state nature preserve, seen from the Deep River), Madison-Derr (Lincoln County) and Joseph Graham's Vesuvius Furnace house and ruin. South Carolina: the 1919 marker for Hill's Iron Works, which cast cannon in the Revolution and was burned in 1780. Georgia: Union (Diamond) Furnace on Stamp Creek in the former Pine Log WMA, closed until the state reopens the land (expected spring 2027). Texas: the New Birmingham furnace ruins south of Rusk and the markers for the Nash Iron Works (the first iron furnace in Texas) and the Texas Civil War Iron Works. Sources read: the Park Service's Register records; Missouri's copies of the Scotia and Ozark nominations (read with the web fetch tool); the 2018 Madison-Derr nomination on the Lincoln County site; the NC highway marker essays (Moratock, Endor); the Missouri Department of Conservation's Huzzah page; the Texas Historical Commission's marker atlas; HMdb marker pages (read with the web fetch tool); the Georgia Trust; be-roberts.com (a Georgia furnace researcher); Waymarking; Lee County; Atlas Obscura; Only In Your State; The East Texas Weekend; Vesuvius Vineyards; Wikipedia. NOT checked: any of the furnaces on the ground; whether the Pilot Knob furnace has standing remains (the marker calls it the most visible remains, but no source describes it); park hours at Moratock; who owns the New Birmingham ruins; the exact spots of Scotia, Ozark, Madison-Derr, Union and the Vesuvius furnace ruin, none of which showed on the aerial (all are prec area except where said); the Register forms for the North Carolina and South Carolina listings other than Madison-Derr (only the Park Service records, which say "not yet digitized"). No furnace with anything to visit was found in Mississippi or Arkansas.

## Leads
| Place | Where | What is known | What is missing |
|---|---|---|---|
| Moselle Iron Furnace Stack | about 1 mile SE of Moselle, Franklin County, Missouri | Register 69000100; cut stone, 31 ft high, built 1848-49, closed June 1875 (Wikipedia) | A position: the Wikipedia point falls on a house in the hamlet; owner and access |
| Nova Scotia Ironworks Historic District | Mark Twain National Forest, Dent County, Missouri | Register 03000793 (2003); built 1880 with the Scotia furnace's machinery (Scotia nomination); a 1994 archaeological report exists (citation only on tDAR) | Any description of what is left, a position, Forest Service access page |
| Lewis (Oak Grove) Furnace and Bear Mountain "New Stack" Furnace | Stamp Creek and Guthrie Creek, Bartow County, Georgia (former Pine Log WMA) | Lewis built 1847, stone stack about 30 ft with casting and tuyere arches, stone giving way to brick at the bosh; New Stack 1863 (be-roberts.com) | Positions; the land is closed until the state reopens it (expected spring 2027) |
| Allatoona Furnace | where Bethany Bridge enters Red Top Mountain State Park, Georgia | Jacob Stroup's last furnace (Etowah Valley Historical Society) | Whether anything is left |
| Cowpens, Ellen, King's Creek, Susan furnaces and Coopersville Ironworks | Cherokee County, South Carolina | Register archaeological sites, address restricted; Cowpens furnace partly stands over 20 ft (SC archives record) | A source that says the public may visit |
| Jackson's Furnace Site | York County, South Carolina | Register 87000706, address restricted | Same |
| Palmer Iron Furnace | west of Belgrade, Washington County, Missouri (Waymarking 37 50.296 N, 91 00.993 W) | Pre-Civil War furnace ruin, many stones taken; Mark Twain National Forest signs (Waymarking only) | A second source, owner and access |
| Sligo Furnace | Sligo, Dent County, Missouri | Worked 1881 to 1921; town almost entirely demolished (a blog) | Whether anything of the furnace is left |
| George Cresswell Furnace | near Potosi, Washington County, Missouri | Register 88000613; a lead (not iron) furnace of about 1840, limestone, 25 ft (Wikipedia) | Out of scope for an iron pass; a lead-smelting pass could take it |
| Cartersville Steel and Furnace Company "Furnace Tract" | west of Cartersville, Georgia | Formed 1888, dissolved 1889; site not found (Etowah Valley Historical Society) | Nothing known to be left |

## Tips
- From this session's shell, mostateparks.com, livingplaces.com, evhsonline.org and archive.org were refused by the network (proxy "connect_rejected"); the web fetch tool read the Missouri nomination PDFs at mostateparks.com/sites/mostateparks/files/<Listing name>.pdf when a web search had listed them, and read evhsonline.org.
- North Carolina's own Register PDFs were not tried; the Lincoln County government site carries its nominations (Madison-Derr) under DocumentCenter.
- Texas Historical Commission marker pages (atlas.thc.texas.gov/Details/<number>) give the marker text and a UTM point; there is no UTM converter in tools/, so a short script was used (no pyproj installed).
- The South Carolina archives site schpr.sc.gov has a page for each Register listing with a summary of the nomination, useful for the address-restricted furnace sites.
- A widely shared "secret Missouri iron furnaces" travel page (touristsecrets.com) is unsourced and wrong in places (it puts the Ozark furnace in Dent County); do not use it.
