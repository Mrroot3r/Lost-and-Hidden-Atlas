# asylum_txok_ayqc: State hospitals and asylums, Texas and Oklahoma
state: Oklahoma, Texas
region: ok, tx
date: 2026-11-29
places: 12
file: data_asylum_txok_ayqc.py

## What this batch is
Twelve places for the state hospital pass in Texas and Oklahoma: Terrell State Hospital (only a fountain and water tower left of the first asylum), Rusk State Hospital (the 1878 sandstone penitentiary that became the hospital for Black patients, pulled down about 2020), the Austin State Hospital Cemetery, Wichita Falls State Hospital, the Abilene State School (the epileptic colony; first buildings gone), Central State Hospital at Norman (Griffin Memorial) and its 1936 chapel, Eastern State Hospital at Vinita, Taft State Hospital (the segregated hospital for Black patients, now Jess Dunn Correctional Center), the Western State Hospital cemetery at Fort Supply, the Enid State School and the Pauls Valley State School. Sources: the Handbook of Texas, the Texas Historical Commission Atlas and HMdb for markers, the Oklahoma Historical Society's "Researching Disabilities in Oklahoma" guide and encyclopedia, Department of Corrections fact sheets, the Enid survey of the State Historic Preservation Office, Preservation Oklahoma, AbandonedOK, okgenweb, okcemeteries.net, CultureMap and news reports. Not checked: which early buildings still stand at Wichita Falls, Norman (apart from Hope Hall and the chapel), Vinita, Taft, Enid and Pauls Valley (all conf='mixed'); brick colour for every place (all '?'); architects except Terrell; how to visit the Fort Supply cemetery.

## Leads
| Place | Where | What is known | What is missing |
|---|---|---|---|
| San Antonio State Hospital (Southwestern Insane Asylum) | San Antonio, TX | Handbook of Texas: opened April 6, 1892; white patients only until 1964; old main building and wards replaced in the 1970s; new hospital opened 2024; Bexar County studying reuse of the old campus | Whether any building before 1940 survives; a pin |
| Big Spring State Hospital | Big Spring, TX | Handbook of Texas: opened June 1939 with eight buildings | Style and survival of the 1939 buildings |
| Austin State School (State Colony for the Feebleminded) | 2203 W. 35th St., Austin, TX | Handbook of Texas: opened 1917; integrated 1963; 93 acres, 65 buildings (Austin Monitor 2016) | Age and survival of early buildings |
| Travis State School (Austin State School Farm Colony) | Decker Lane area, east Austin, TX | Handbook of Texas: created 1933, first residents Oct. 1934; Atlas Obscura: campus reused by charter schools; Architizer: reused buildings are 1970s brick | Whether any 1930s-40s building survives; a second current source |
| Galveston State Psychopathic Hospital (Marvin Graves Building) | 301 University Blvd., UTMB, Galveston, TX | Living New Deal: built 1931, enlarged 1936, damaged by the 1943 hurricane, given to UTMB 1945, said to stand as offices | A second source that it stands; the Handbook entry would not open |
| Cherokee Asylum for the Insane | south of Tahlequah, OK | OHS guide: opened March 1, 1877, to the state 1908 | What is on the site now; a pin |
| Western State Hospital buildings | Fort Supply, OK | OHS: hospital from May 1908 in the old post; new centre 1997 | Which hospital buildings stand (the fort entry covers the post) |

## Tips
- The Handbook of Texas (tshaonline.org) opens with the web fetch tool by guessing the slug handbook/entries/<name>; one slug (galveston-state-psychopathic-hospital) failed.
- The Texas Historical Commission Atlas gives marker positions only as UTM; pyproj is not installed, so convert with the standard formula.
- The Oklahoma Historical Society's "Researching Disabilities in Oklahoma" PDF covers every Oklahoma institution; page.py cannot reach okhistory.org but the web fetch tool can.
