# baldal_qzrv: Baldwin County, Alabama: the bay shore, Magnolia Springs and the north end
state: Alabama
region: al
date: 2026-12-23
places: 20
file: data_baldal_qzrv.py

## What this batch is
Twenty old places in Baldwin County, Alabama, across the bay from Mobile, most of them from the National Register list for the county. Along the bay shore: Tolstoy Park's round concrete hut, Malbis Plantation and its church, the Old Methodist Church and The Texas in Daphne, Montrose, D'Olive Cemetery with Jackson's Oak, the earth banks of Fort McDermott, downtown Fairhope with the Bell Building, the Old City Hall and Twin Beech A.M.E. Zion, and Point Clear with Confederate Rest and Miss Colleen's House. Further south: Magnolia Springs with St. Paul's chapel, and the Swift-Coles House at Bon Secour. In the north: Montgomery Hill Baptist, Latham Methodist and the old First Baptist (now the library) in Bay Minette.

The Tolstoy Park hut was moved in November 2026 from 22787 Highway 98 to the Flying Creek Nature Preserve, 22430 Main Street. The Register form, Wikipedia and most guides still give the old spot. The pin is the preserve's parking lot, marked "area", until a new aerial or a visitor shows the hut.

Pins: all twenty were looked at on the aerial, most on a satellite picture of March 17, 2026, the two northern churches on one of September 29, 2022. Fort McDermott was set from the bare-ground LiDAR, where its big curved bank is plain. D'Olive Cemetery is OpenStreetMap's point in thick woods; neither the aerial nor the LiDAR shows the graves.

Pictures: 12 of the 20 have a photograph chosen by eye from Wikimedia Commons. Nothing there fits The Texas, D'Olive Cemetery, Fort McDermott, Twin Beech, Point Clear, Confederate Rest, Miss Colleen's House or St. Paul's chapel. Red brick was read from the same photographs and is unsettled at D'Olive Cemetery, Twin Beech, Confederate Rest, Miss Colleen's House and Magnolia Springs.

Not checked: anything on the ground; parking at most places; whether the Tolstoy Park hut is open yet; hours at Malbis church (only a magazine of 2018 gives any), Fort McDermott and Confederate Rest; service times at Twin Beech, Montgomery Hill and Latham; the inside of the country churches since the 1980s; how much old wood is left in the Bell Building after its restoration of 2025 and 2026 (one report says it was taken apart and rebuilt).

## Leads
Places you read about and could not finish. One row each.

| Place | Where | What is known | What is missing |
|---|---|---|---|
| Zurhorst House | 200 Fels Avenue, Fairhope, AL | Register 88001006; ornamental concrete block, 1906 | Anything after 1988 on its state |
| Original Fairhope Library; Greeno Masonic Lodge; Walker Building | Fairhope, AL | 1908, 1911 and 1921; the city's 2015 survey describes each | A write-up each; present state |
| Twin Beech Cemetery | About a mile southwest of Twin Beech A.M.E. Zion Church, Fairhope, AL | A county marker of 2017 gives its founding as 1817 | Exact spot, access, a second source for the date |
| Orrell House | County Road 6, Bon Secour, AL (30.3165, -87.7040) | Register 88002815; cottage of about 1900 | Whether it stands |
| Baldwin Lodge No. 142 | Highway 59 at County Road 21, Stockton, AL | Oldest lodge in the county, 1850; once a school too | The building's date; proof it stands |
| Kennedy Mill site | Rains Creek, Highway 225, AL (marker 30.96620, -87.86300) | Two sawmills of 1811 (hmdb.org/m.asp?m=66379) | Whether any of the dam shows, and whose land it is |
| Our Lady of Bon Secour Cemetery; Orange Beach Community Cemetery | Bon Secour and Orange Beach, AL | Old burial grounds; graves from 1868 and before | Exact spots, access |
| Marlow Ferry landing | Fish River, AL (30.45988, -87.80419) | Troops camped or crossed here in 1814 and 1865 (Wikipedia) | Whether anything old is left |

## Tips
- **How old is the aerial?** Esri's World Imagery "identify" service (`services.arcgisonline.com/arcgis/rest/services/World_Imagery/MapServer/identify`) gives the date of the picture at a point. It turned "seen on the aerial" into "standing on March 17, 2026", which matters here: Hurricane Sally struck in 2020 and Hurricane Isaias on October 9 and 10, 2026. The National Weather Service says most of the damage from Isaias was east of this county, in Escambia and beyond.
- Gone or changed: the Commercial Hotel in Flomaton burned in 1986, and the Stockton Presbyterian church seen today is of 1956.
- Looked at and left out, because they are private houses nobody can see from the road or for which nothing newer than the 1980s says they stand: the Adams, Walker, Starke and Cullum houses (Daphne); the Bayfront and White Avenue districts, golf clubhouse and Axil Johnson House (Fairhope); the Street House (Point Clear); the Governor's Club and Brunell House (Magnolia Springs); the Nicholson, Allen and Hamner houses (Bon Secour); the Killcreas House (Bay Minette).
- Register and Wikipedia points that are wrong: First Baptist, Bay Minette (300 m too far north) and Stockton Methodist (1.3 km off). The older forms use the 1927 datum; read as 1983 they fall about 180 m too far south.
- Several form texts (88001349 to 88001357, 88002814) have the tool's own printout pasted over part of page 1. Run `pdftotext` on the PDF in `research/forms` for the missing lines.
- The City of Fairhope moved its site. Old addresses answer 404; `fairhopeal.gov/332` (museum), `/181` and `/168` (surveys, DocumentCenter 363, 369, 372 and 373) read well and describe every building as it stood in 2015.
- `grand1847.com` has PDFs on the hotel, the boardwalk and the cemetery at Point Clear; `silverhillala.com` says which old Silverhill buildings still stand; `fairhopesingletax.com/historic-plaques` has a page for each plaqued building.
- The state's Register list has a newer edition of June 24, 2026: `ahc.alabama.gov/nationalregisterPDFs/2026/National_Register_Properties_in_Alabama6_24_26.pdf`.
- Would not open: mobilebaymag.com, townofmagnoliasprings.org, southbaldwinchamber.com, northbaldwinchamber.com, thehotelmagnolia.com (403). baldwincountyal.gov has dropped its history pages; `parks.baldwincountyal.gov/bicentennial` still opens.
- Look again in 2027: the Tolstoy Park hut in its new place (pin, hours, whether visitors may go in).
