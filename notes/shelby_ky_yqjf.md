# shelby_ky_yqjf: Kentucky: Shelby County
state: Kentucky
region: ky
date: 2027-01-02
places: 23
file: data_shelby_ky_yqjf.py

## What this batch is
First full batch for Shelby County: churches, an inn, a school founded under the Day Law, two banks, a depot, a bottling plant, a stone bridge and houses, 23 in all, 11 with Wikimedia Commons pictures. Facts come from the National Register records and the forms filed with them (read with form.py), plus ExploreKYHistory for the Old Stone Inn and Wikipedia for the Lincoln Institute. The state survey layer was used only to find places. Pins were checked on the Kentucky 3-inch leaf-off imagery. Not checked: anything on the ground, hours, service times, parking, interiors, and whether the Old Stone Inn is serving now. Many facts date from the 1970s and 1980s forms.

## Leads
Places you read about and could not finish. One row each; delete the example row. Leave the table header.

| Place | Where | What is known | What is missing |
|---|---|---|---|
| Caldwell House (88002939) | Shelbyville, KY (38.21044, -85.20256) | Queen Anne, 1892, with an old barn (Register form) | The Commons picture under its name does not look like the form's description |
| Bird Octagonal Mule Barn (88002858) | Cropper, KY (38.28787, -85.12678) | Mule barn of about 1880, the only octagonal barn the survey recorded | The aerial shows an empty field at the survey point; probably gone, not confirmed |
| Cross Keys Tavern Kitchen and Quarters (87000205) | Clay Village, KY (38.19757, -85.12550) | Dry-stone kitchen of the early 1800s; the tavern burned in the 1930s | Which building on the aerial is the kitchen |
| Thomas Threlkeld House (84002021) | Shelbyville, KY (38.21082, -85.13282) | Early frame house with a stone wing, long empty even when listed | The aerial shows only woods with something small; may be a ruin |
| Stone House on Clear Creek (87000141) | Shelbyville, KY (38.25678, -85.18705) | Dry-stone side-passage house of about 1824 | Only a grove of trees on the aerial; needs a LiDAR or ground look |
| Dr. Nash House (88002903) | Clay Village, KY (38.19275, -85.11032) | 1870s frame house with a round stone cellar; a 2014 Commons picture | Which building it is |
| Thomas House (88002857) | Mulberry, KY (38.28620, -85.13972) | Brick-nogged frame house of the 1830s; 2022 Commons pictures | No house seen at the survey point |
| Shelby Academy (75000830), Grasslands (77000645), Sturgeon-Gregg House (84000418) | Shelby County | Forms read or listed; standing on the aerial for the first three | Not written up: plainer than those taken |
| Buck Creek Rosenwald School (13000113), Salem Baptist Church (88002953), Rockbridge Church (88002951), Scott's Station Interurban Power House (100012244) | Shelby County | Salem's walls are of 1857; the power house has no Park Service form online | Not written up |
| About 100 more Register listings, most from the 1988 county survey | Shelby County | See gaps.py ky "Shelby" | A second batch |

## Tips
- The Register points here are often hundreds of metres off; the state survey layer (SiteNo LIKE 'SH%') lands on the building.
- Commons has Nyttend and other photos of many Shelby listings; photo_find look --words with the house's name finds them.
- The Kentucky 3-inch leaf-off service (kyraster.ky.gov, Ky_KYAPED_Phase3_3IN_WGS84WM) answers from the cloud and is far sharper than Esri; it resets the odd request.
