# dillon_sc_nshn: South Carolina: Dillon County
state: South Carolina
region: sc
date: 2027-01-02
places: 18
file: data_dillon_sc_nshn.py

## What this batch is
Eighteen places in Dillon County (Dillon, Latta, Little Rock, Hamer, Oak Grove). Sources: National Register forms (tools/form.py), HMDB marker pages, the state tourism site's Dillon article, and the state survey layer to find points. Pins checked on the aerials; the cotton press also on the April 2023 and May 2025 USDA pictures. NOT checked: on the ground, interiors, most service and opening times, and current use of several downtown buildings. Catfish Creek's aerial is from 2020, and so are the Latta ones. The theatre pin is the street address point (prec site).

## Leads
| Place | Where | What is known | What is missing |
|---|---|---|---|
| McMillan House | 206 Marion St, Latta, SC (34.33707, -79.43466) | Register 84002042, Second Empire house of about 1890 | The April 2025 USDA picture shows the back of the house partly down with rubble; whether it still stands is not known |
| Smith Barn | near Floydale, SC (34.34214, -79.25289) | Register 84000568, hewn-timber tobacco barn of 1942 by J. L. King | The map point is an open field on the 2023 picture |
| Meekins Barn | west side of road 17-22 near SC 9, Floydale, SC (34.37355, -79.26730) | Register 84003815, five-room log tobacco barn, before 1935 | Could not tell it from the farm sheds on the aerial |
| Joel Allen House | 1/4 mile east of the marker at Centerville Rd and Skillet Rd (34.41160, -79.49270) | Register 74001848, farmhouse of 1857 by Solomon Sanderson; HMDB marker 17839 | No house seen at the Register point or a quarter mile east |
| Selkirk Farm | Cashua Ferry Rd, Little Rock, SC (34.46770, -79.50260) | Register 74001847, cottage of 1858 built by Case Cousar, enslaved, for the Rev. James Cousar; marker 17841 | Probably the only house there, but the aerial cannot confirm it is the old cottage |
| Manning House | 119 Church St, Latta, SC | Latta district form: 1902 brick house with a two-story semicircular Ionic portico | Position; trees hide the block |
| Latta Methodist Church | Marion and Church Sts, Latta, SC | Latta district form: about 1908, blonde brick, Ionic portico, stained glass | Could not tell which building it is |
| Dothan Methodist Church | SR 23, Dothan (34.40143, -79.43347) | State survey: 1853, eligible | A second source |
| Reedy Creek Presbyterian Church | 4106 SC Hwy 9 (34.49354, -79.47774) | State survey: 1841, eligible | A second source |
| Page's Mill Pond building | North Main St, Lake View, SC (34.34915, -79.16582) | Marker 27945: grist mill here from 1792; survey site 0665 | What the building on the pond is |
| Gaddy's Millpond General Store | Gaddy's Mill Rd (34.39296, -79.24047) | State survey: two-story store of about 1890, standing on the 2023 picture | A second source |
| Latimer High and Elementary School | Latta, SC | Register 100010400 | No nomination form to read |
| Alpheus Victor and Martha Cooper Bethea Farmstead | near Dillon, SC (34.42264, -79.44665) | Register 100010894 | No nomination form to read |

## Tips
- The county's historical markers (HMDB, Dillon County) give a second source and a position for the country churches.
- For a thing too thin to see on Esri (the cotton press), /mnt/project-files/dated-satellite/naip.py shows it on the USDA pictures.
- The Register point for the James W. Dillon House is its old spot: the house was moved to 1108 West Main Street.
- tools/resync.sh printed "setup.sh: line 28: /usr/bin/cp: Argument list too long" (2027-01-02); it finished anyway. Somebody should look at setup.sh.
