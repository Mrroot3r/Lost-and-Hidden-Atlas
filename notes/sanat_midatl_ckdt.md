# sanat_midatl_ckdt: Tuberculosis sanatoriums, New Jersey, Maryland, Virginia and West Virginia
state: Maryland, New Jersey, Virginia, West Virginia
region: md, njc, va, wv
date: 2026-12-08
places: 10
file: data_sanat_midatl_ckdt.py

## What this batch is

Ten tuberculosis sanatorium places in four of the five states, none on the Atlas before: the New Jersey State Sanatorium at Glen Gardner (Hagedorn, empty since 2012); in Maryland the Old Administration Building and the Power House of the Maryland Tuberculosis Sanatorium at Sabillasville (now the Victor Cullen Center, two Register listings, two entries with `apart=`) and Pine Bluff Sanatorium at Salisbury (now retirement apartments); in Virginia Catawba Sanatorium (Brauer Chapel and the Roanoke Red Sulphur Springs gazebo), Blue Ridge Sanatorium at Charlottesville (mothballed by the UVA Foundation) and Pine Camp Tuberculosis Hospital in Richmond (a city arts center); in West Virginia Hopemont (Terra Alta), Denmar (the sanitarium for Black patients, now a prison) and Pinecrest (Beckley, now Jackie Withrow Hospital). Sources: Wikipedia read as raw text; the Maryland Historical Trust's Register pages for the Victor Cullen buildings; the Park Service record for Pine Camp (form not digitised); SAH Archipedia and Virginia DBHDS on Catawba; the UVA Foundation and cvillepedia on Blue Ridge; the Hunterdon County Historical Society and the NJ Natural Lands Trust on Glen Gardner; e-WV, the West Virginia health facilities office and Clio on Hopemont, Denmar and Pinecrest; Asylum Projects as a second voice. Every pin was looked at on the aerial (New Jersey's 2020 leaf-off flight, Esri elsewhere). Not checked: red brick nearly everywhere (sources rarely give the material); which old buildings survive at Glen Gardner, Pine Bluff, Hopemont, Denmar and Pinecrest; the style of Pinecrest's and Denmar's 1930s buildings; where Denmar's cemetery (more than 300 burials) is and whether it can be visited; Pine Camp's opening hours; whether visitors may walk to Catawba's chapel and spring gazebo. Delaware has no place: the Emily P. Bissell Hospital building could not be dated or described from any source read.

## Leads

| Place | Where | What is known | What is missing |
|---|---|---|---|
| Brandywine Sanatorium (Emily P. Bissell Hospital) | Newport Gap Pike, near Marshallton, Delaware | Built 1910 at Hope Farm with Christmas Seal money (Asylum Projects; a Mill Creek Hundred history blog); renamed for Emily Bissell 1955/1957; state nursing home, closed 2015 after a boiler failure (WHYY/AP) | Age and style of the building that stands, whether it still stands, owner, a pin |
| Edgewood Sanatorium | Across the road from the Brandywine Sanatorium, Delaware | 20 beds for Black patients by 1919; Asylum Projects gives 1919 to 1941 | Whether anything is left; a source beyond Asylum Projects |
| Henryton State Hospital | Marriottsville, Maryland, in Patapsco Valley State Park | Maryland's TB sanatorium for Black patients, built 1921–23; demolished, finished September 2013; Wikipedia says a site wall with a small plaque is all that remains | Where the wall and plaque are and whether the public may walk there (park land?); a pin |
| Piedmont Sanatorium | Burkeville, Virginia | Opened April 22, 1918 for Black patients; nursing school 1919–1960; Piedmont Geriatric Hospital since 1967/1977; a state marker was approved in 2022 (Cardinal News); the 1940s–50s main hospital and nurses' dormitory are modernist (Hanbury survey) | Whether the marker was put up and where (HMdb 310232 not read); which early buildings survive |
| Essex Mountain Sanatorium | Verona and Cedar Grove, New Jersey, now Hilltop Reservation (Essex County park) | Opened November 1907; 20 buildings; last patients 1970; razing began 1993 (MyVeronaNJ) | Whether foundations or other traces can be seen in the reservation (Hilltop Conservancy pages not read) |
| Bergen Pines (Bergen County Isolation Hospital) | Paramus, New Jersey | Opened 1916 for tuberculosis and other contagious diseases; now New Bridge Medical Center (Wikipedia) | Whether any old building survives |
| Mount Wilson State Hospital | Mount Wilson, Baltimore County, Maryland | State TB hospital established 1925, 500 patients (Maryland Manual via mdhistoryonline) | What stands now |
| Eudowood Sanatorium | Towson, Maryland | Only the name, from the brief's leads | Everything |
| Allenwood Sanatorium | Monmouth County, New Jersey | A New Jersey State Library history item is titled "History of Allenwood Sanatorium: the tuberculosis hospital of Monmouth County" | Not read |
| Tuberculosis Preventorium for Children | Farmingdale, New Jersey | First preventorium in the United States (Lakewood 1909, Farmingdale from 1910), closed 1970 (Wikipedia) | What is left and where |

## Tips

- The Maryland Historical Trust's Register pages (`apps.mht.maryland.gov/nr/NRDetail.aspx?NRID=<n>`) read through the web fetch tool and give a full description, architect and date; better than Wikipedia's stubs for the Victor Cullen buildings.
- `page.py` could not connect to rva.gov, hmdb.org (403) or archivesfiles.delaware.gov; the web fetch tool read the Delaware PDF but its marker scan was garbled.
- West Virginia's state hospitals (Hopemont, Pinecrest/Jackie Withrow and two others) were announced for sale in August 2025 (e-WV); check for demolition before trusting what stands.
- Hagedorn's address point falls in woods 1 km west of the campus; the star-shaped building west of the old hospital is Veterans Haven North (OpenStreetMap).
