# ut_hvrz: Utah: Sanpete County, from Fountain Green to Gunnison
state: Utah
region: ut
date: 2026-12-01
places: 12
file: data_ut_hvrz.py

## What this batch is
Twelve standing buildings in Sanpete County, Utah (Utah had 102 places, the thinnest state): Manti City Hall, Moroni Opera House, Fountain Green Power Plant, Fairview Tithing Office and Amusement Hall, the Casino Star Theatre in Gunnison, the Wales co-op store, Centerfield School and Meetinghouse, Manti Presbyterian Church, the Pectol-Works House, the Snow Academy (Noyes) Building and the Great Basin Research Station in Ephraim Canyon. Facts come from the National Register records and forms read as text (form.py), Wikipedia, the Casino Star's own site and web searches. Not checked: interiors, who owns each building now, hours (only the Casino Star lists events; the Moroni Opera House has a phone number, no public hours), the Great Basin Station's current access. The Great Basin pin is the Register's point in dense forest and is approximate. Pictures were chosen for eight places by name or distance from the sheet text; The other four (Moroni Opera House, the Casino, the Manti church, the station) were not given a picture by the tool in this run; the picture check on the pull request will show whether Wikipedia supplies one. No Register form text was readable for the Faux House and Barn (Moroni), so it was left out. The 1930s Moderne courthouse and the two Mechanical Arts buildings were skipped on style.

## Leads
| Place | Where | What is known | What is missing |
|---|---|---|---|
| Faux, Jabez, House and Barn | Moroni (39.53288, -111.59098) | Register 76001835, 1976; the form's text layer holds only photo captions | Description and date |
| Crawforth Farmstead | Pigeon Hollow Road, Spring City (39.45445, -111.51262) | Register 80003956: stone house, granary/root cellar, stone carriage house, log barn; private, unoccupied and deteriorated in 1978 | Current condition and whether it can be seen from a public road |
| Wasatch Academy | Mount Pleasant (39.54416, -111.45782) | Register 78002690: founded 1875, oldest continuously operating high school in Utah; campus buildings 1890s to 1930s | Which building to write up; a private school |

## Tips
- gaps.py gave Manti City Hall a Register point 12 km east of Manti; OpenStreetMap (nom.py on the street address) found the building. Check a Register point on the aerial and against Commons photo distances.
- The Register text layer is empty of description for some 1970s forms (only photo captions): form.py still says "read".
- 'power' is not a series tag.
