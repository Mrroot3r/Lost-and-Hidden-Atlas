# il_qxfb: Illinois: Kankakee County
state: Illinois
region: il
date: 2026-12-27
places: 25
file: data_il_qxfb.py

## What this batch is

Kankakee County, Illinois: 25 places in Kankakee, Bourbonnais, Momence, St. Anne, Grant Park and Kankakee River State Park. Sources: the National Register forms (Illinois's own copies are scans, read by text recognition; the two forms of 2016 and later are text), the county planning department's landmark forms and preservation newsletters, the Kankakee County Museum, Shaw Local's history columns, the City of Momence, the Momence library's history, the Viatorians, the Bourbonnais Township Park District and the Illinois DNR. Every pin was looked at on Esri satellite pictures. Not checked: the present condition of most buildings (no street picture was opened); hours of the Paramount, the depot museum, the Chipman library, the two Catholic churches, the Letourneau Home and the Graham House, which no page of their own gave; wall color of the Swannell House today; whether Point School's museum still opens; the exact roof of the Hunter-Hattenburg House, which is under oaks. The railway piers stand just inside Will County by the census map and are in this batch because the state park is shared. Milestone 179 is a lead: a 1976 town history is the newest source, the stone was not located, and its point marks the stretch of road. The 1893 fire at the St. Anne church is told two ways. The waiting lead at Manteno (Morgan Cottage and the administration building) was closed as on the map: the hospital's entry already gives both versions, and no newer source was found. Windrose Site is a restricted address and was left out.

## Leads

| Place | Where | What is known | What is missing |
|---|---|---|---|
| Rock Creek canyon, footbridge and Smith Cemetery, Kankakee River State Park | 41.20554, -87.98500 (bridge); 41.20392, -87.98283 (cemetery) | Suspension footbridge on the DNR trail; settlers' graves of 1847 to 1892 inside a wooden fence, which DNR says died of yellow fever around 1900 (the dates do not fit) | A date for the bridge; a better source on the graves |
| Altorf Mill and Yost Mill ruins | Kankakee River and Davis Creek near Altorf, 41.1903, -87.9623 | An NIU article says remains of an 1850s mill show by the river and of an 1880s mill on Davis Creek | Exact spots; try LiDAR |
| Mapes School | Illinois 113 near Riverside Medical Center, about 41.1600, -87.9431 | Limestone school of 1842, now a private house (county preservation newsletter, ADID 156) | The house on the aerial |
| Limestone (Hawkins) Cemetery | 41.15559, -87.93005 | County landmark; first burial October 1835; rustic stone fence (county newsletter, ADID 163) | Ready to write; left out only for room |
| Asbury United Methodist Church, Kankakee | 41.11894, -87.85948 | Begun 1866, limestone from Davis Woodward's quarry; named in the downtown entry | Ready to write as its own place |
| Old shoe factory, Kankakee | 403 South Fourth Avenue at Water Street, about 41.1171, -87.8712 | Two-story stone factory of 1885, later a knitting mill and an overall factory; stood in February 2018 (Shaw Local) | Whether it stands; the aerial there is dark |
| Riverview Historic District, Kankakee | 41.1103, -87.8583 | Register listing of 1986, 1887 resort ground turned house lots; its best four houses are entries of their own | An entry for the district if one is wanted |
| Mount Airy School (Little Red Schoolhouse) and Depot Museum, Momence | 125 West Fifth Street, 41.1674, -87.6632; 691 North Dixie Highway, 41.1699, -87.6630 | Brick one-room school of 1853, moved and dedicated 1984; depot used 1890 to the 1950s; open at festivals and some weekends (city page) | Pins on the roofs |
| Manteno Historical Society | 192 West Third Street, 41.2529, -87.8364 | Skinner House museum and the moved Bloom one-room school; first Saturday 1 to 3 pm (society's page) | Dates of the two buildings; pins |
| St. George Catholic Church | St. George, northeast of Bourbonnais | Stone church of 1858, struck by a storm in 1869 and finished again in 1872 | Position, present state, a second source |
| Burke Administration Building and Chapman Hall, Olivet Nazarene University | 41.15573, -87.87736; 41.15509, -87.87577 | Stone halls put up after the St. Viator College fire of February 21, 1906; a tornado hit in 1963 | Finish dates disagree (1906 or by 1920) |
| William Nichols house, Upper Crossing | Vincennes Trail east of Momence | Brick house of one of the first settlers (came 1837), across the road from Milestone 179 | Its date and position |
| Pilot Hill Farmstead | Pilot Township, near Herscher | Limestone house of the late 1850s, found eligible for the Register (county survey, View 394) | Position |
| Smith Barn | Section 30 near Warner Bridge Road | Bank barn raised June 16, 1877 (county newsletter, ADID 165) | Position; whether it stands |
| Pope Brace Company Building, Kankakee | No position on the list | Register listing 100006866 | The record would not open |
| Mirror Lake, Momence | South side of the river by the railroad | Railroad stone quarry of 1899 to 1904, now a private lake | No lawful view known |

## Tips

- Illinois's own copies of the older Kankakee Register forms are scans with no text. `rapidocr-onnxruntime` in a private Python environment read them well enough to use, at about 20 to 30 seconds a page; put only one or two forms in a run.
- The Register list's points are off here: Downtown Momence falls south of the river and the Hunter-Hattenburg House a block off. The census geocoder (geocoding.geo.census.gov) answers from the shell and gives street numbers.
- The county planning department's site, k3county.net, holds landmark forms (DocumentCenter View 364, 365, 394, 396) and preservation newsletters (Archive ADID 156 to 166); the shell cannot reach it but the web fetch tool can. Its preservation plan (View 395) would not open.
- "Memories of Momence" (1976) is in full text at the Internet Archive and opened with the web fetch tool.
- The Illinois DNR page puts the unfinished railway's piers in Kankakee River State Park; the census map puts them in Will County.
