# hart_ky_mxhm: Kentucky: Hart County
state: Kentucky
region: ky
date: 2027-01-02
places: 14
file: data_hart_ky_mxhm.py

## What this batch is
Fourteen places in Hart County: Munfordville's old houses, school, church, bank, museum building and old jail; the 1862
battlefield (the star fort, Col. Smith's monument and the L&N bridge); a homemade geode monument and the Main Street
district in Horse Cave; the 1810 Gardner House; and the 1943 school at Hardyville. Sources: Park Service forms through
`tools/form.py`, the state's school nominations, HMdb marker texts, the American Battlefield Trust, Wikipedia and Commons.
Pins were checked on the state's leaf-off aerials. Not checked: anything on the ground, most interiors, museum hours
(the society's site refused), and the way in to Col. Smith's monument. The old jail has no dated source. Three places
have no picture (George T. Wood House, Fort Craig, Horse Cave district).

## Leads
| Place | Where | What is known | What is missing |
|---|---|---|---|
| F. A. Smith House | 204 N Washington St, Munfordville, KY | National Register 80001546: brick, about 1835, Bragg's headquarters | Which house it is: Register, survey and geocoder points disagree |
| Pearce-Wheeler Farm | Davis Bend, north of Canmer, KY | National Register 05001317: log house of about 1847, mule barn, ruined slave house | Private farm, location held back; nothing seen |
| Anthony Woodson House | Battle for the Bridge preserve, Woodsonville, KY | The American Battlefield Trust says the house and farm are preserved | Which building it is and when it was built |
| Henry Town Historic District | West Main Street, Horse Cave, KY | Register district of 2025 (state nomination): Black neighbourhood from about 1880 | Which single buildings are worth a pin and still stand |
| First Baptist Church | Church Street, Horse Cave, KY | The Henry Town nomination: the congregation dates from about 1868; its later church still stands | When that building was built |
| Gilead Church, Hopewell Church | South of Canmer and off KY 677, KY | State survey: 1850 to 1874, Greek Revival | A source that can be published |
| Horse Cave Methodist and Christian churches | Horse Cave, KY | State survey: Classical Revival and Victorian Gothic | A source that can be published |

## Tips
- The Battle for the Bridge star fort is plain on LiDAR (`pincheck.py --lidar`); the state survey point is 100 m off.
- The new school nominations (2025) are on heritage.ky.gov under historic-places/national-register/Documents/; form.py has no road to them.
- hartcountymuseum.org answers 403: leave it.
- The Owens Hotel, Gorin store and Towns Hotel in Horse Cave are demolished (state survey), and the Barrett House in Munfordville is an empty lot.
