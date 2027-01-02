# sc_qmvf: South Carolina: Charleston County
state: South Carolina
region: sc
date: 2027-01-02
places: 22
file: data_sc_qmvf.py

## What this batch is
22 places in Charleston County: 17 in Charleston (Fort Sumter, the Old City Jail, the Custom House, the Old Citadel,
Magnolia Cemetery and others), McLeod Plantation on James Island, three churches on Edisto Island and one in McClellanville.
All have a picture from Wikimedia Commons. National Register forms were read for all but the Old City Jail (Park Service
page and a news story). Not checked: nothing on the ground; insides; church service times; hours for the Old Slave Mart,
McLeod, Magnolia Cemetery and Dock Street Theatre (no operator page that could be read gave them).

## Leads
| Place | Where | What is known | What is missing |
|---|---|---|---|
| Bleak Hall outbuildings (NR 73001698) | Edisto Island, Botany Bay WMA (Register point 32.55307, -80.23454) | Gothic icehouse, tabby gardener's shed and tabby barn; SC DNR driving tour stops 3 and 4; closed Tuesdays | A pin: the Register point is by storage buildings and the icehouse is hidden under trees or elsewhere |
| Magnolia Plantation and Gardens (NR 72001198) | Charleston, SC 61 | 1870s house with tower, 19th century gardens | The operator's site answered 429; hours and present use |
| Castle Pinckney (NR 70000574) | Charleston Harbor (32.77366, -79.91128) | Ruined harbor fort, boat only | Who owns it and whether one may land |
| The Wedge, Harrietta, Old Georgetown Road | McClellanville | Register listings | Not looked at; likely private, from the road only |
| Marine Hospital, Navy Yard officers' quarters, Lowndes Grove, Mikell House, St. Mark's, Bethel Methodist, Old Bethel, SC National Bank, U.S. Coast Guard district, Sullivan's Island batteries | Charleston and around | Register listings with forms likely online | A second batch; about 110 listings in the county are still not on the map |

## Tips
- tools/form.py reads South Carolina well: nearly every listing has a Park Service form with a text layer.
- Register points can be far off here (the Edisto Presbyterian church by 1.2 km, the Old City Jail by 120 m). Check each on the aerial; Nominatim by street address settles most.
- The state survey layer (state-surveys.md, South Carolina) gives points for cemeteries and schools but has no record for many listed churches.
- Wikipedia's API answered 429 from this machine all session; Commons (logged in) did not refuse.
