# sanat_pa_arut: Tuberculosis sanatoriums, Pennsylvania
state: Pennsylvania
region: pac, pae, paw
date: 2026-12-08
places: 6
file: data_sanat_pa_arut.py

## What this batch is
Six tuberculosis sanatoria and hospitals in Pennsylvania, all standing: the three state sanatoria at Mont Alto (South Mountain Restoration Center, still a state care home; its 1939 PWA main hospital and 1940 children's preventorium remain), Cresson (sanatorium, state hospital and prison, now privately owned and shown on dated tours) and Hamburg (closed 2018, empty state property); the Tuberculosis Hospital of Pittsburgh on Bedford Avenue (National Register district, long empty, held by the city's redevelopment authority); the Western Pennsylvania Tuberculosis Sanatorium at Butler, built 1938–1940 and never opened as a sanatorium, later the Butler VA Hospital (Building 1 empty, the VA seeking a reuse in 2025); and the Rush Hospital for Consumption in Philadelphia, now Drexel's Rush Building. Sources read: Wikipedia (Lawrence Flick State Hospital, Tuberculosis Hospital of Pittsburgh), the National Register record for Pittsburgh and the full nomination for the Butler VA Hospital Historic District, the Pennsylvania SHPO blog, Samantha Brickel's 2024 MTSU thesis on preventoria, Asylum Projects (Hamburg, White Haven, Eagleville, West Mountain), Pennsylvania DHS, Living New Deal, a South Mountain history page, Amy Heiden, Cresson Sanatorium's own site, Clio, HMdb's Cresson marker page (through the web fetch tool), Abandoned Online, Dirt magazine, Western PA Disability History, a 2025 news report on the state's empty centers, the Post-Gazette (2018) and the Hill District consensus group, Drexel's own pages and a then-and-now blog. Not checked: which of Hamburg's buildings date from 1914 and what they are built of; whether the Pittsburgh housing conversion has been carried out; whether Building 1 at Butler has a new owner; which Cresson building is the Administration Building on the aerial (the pin is in the middle of the campus); brick for Cresson, Hamburg, Pittsburgh and Rush; Hamburg's street address (the pin is area only).

## Leads
| Place | Where | What is known | What is missing |
|---|---|---|---|
| White Haven Sanatorium (Free Hospital for Poor Consumptives, later White Haven Center) | Foster Township, Luzerne County | Founded by Lawrence Flick, opened August 1901 in a farmhouse and barn; Jefferson Medical College ran it 1946–1956; state school from 1956, new buildings from 1964; closed February 24, 2023; empty state property (Asylum Projects, WVIA 2024, 2025 news report) | Whether any sanatorium building survives (the centre seems to be 1960s buildings); a pin on the old site |
| Eagleville Sanatorium (Philadelphia Jewish Sanatorium for Consumptives) | Eagleville, Lower Providence Township | Opened September 16, 1909 on a farm bought for $6,500; now Eagleville Hospital, an addiction treatment hospital (Asylum Projects, last edited 2012) | Which buildings are old; a better source |
| Phipps Institute building | 7th and Lombard Streets, Philadelphia | Built 1913 for Penn's Phipps Institute, an outpatient TB centre that served the Black community (Penn history page) | Whether it still stands, architect |
| Devitt's Camp | near Allenwood, Union County | Private TB camp opened April 1912 by Dr. William Devitt, 32 cottages, hospital, nurses' home; sold to the Phoebe Home 1956; now White Deer Run Treatment Center (Susquehanna Valley blog, 2020) | Which camp buildings survive; a pin |
| Erie County Tuberculosis Hospital | Lake Pleasant and Gore Roads, Erie County | WPA-aided, opened January 7, 1938 with 65 beds; merged with the county home (Pleasant Ridge Manor) in 1964, which closed 2015 (Erie Reader) | Whether the building stands and its style |
| Leech Farm (Pittsburgh city TB sanatorium) | Pittsburgh (Highland Drive area) | Only the owner's lead; the VA history page read does not mention it | Everything |
| West Mountain Sanatorium | Scranton | Opened January 26, 1903, enlarged 1932; Asylum Projects says demolished | Whether anything (a marker, a cemetery) is left |

## Tips
- tools/built.py keeps its four letters in tools/.built_key, which is shared by every helper in this workspace: it wrote this batch's dates to tools/built_ywtb.py (a new file holding only these six rows), which was renamed to built_arut.py by hand. Other helpers running built.py at the same time will all write into one built_<key>.py.
- HMdb answered 403 to page.py but the web fetch tool read the marker pages.
- The Butler VA nomination (npgallery GetAsset 96c7e9f4-...) turned up in a search for Pennsylvania TB sanatoria; it is the best single source for the never-opened western state sanatorium. Another GetAsset address in the same search (d3dbac3f-...) is the Coatesville VA hospital, not a sanatorium.
- Wikipedia's Lawrence Flick State Hospital gives Cresson's opening as 1916; the state marker, Clio and others say 1913.
