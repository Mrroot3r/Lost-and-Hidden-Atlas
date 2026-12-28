# ar_jcyf: Arkansas: Faulkner County
state: Arkansas
region: ar
date: 2026-12-28
places: 19
file: data_ar_jcyf.py

## What this batch is
Nineteen Faulkner County places, all National Register listings: Conway (the moved 1874 Springfield bridge, a church, four college
buildings, a bank, two houses), the stone buildings of the mason Silas Owens, Sr., and buildings at Guy, Wooster, Hamlet and
Barney. Read with tools/form.py, the state survey layer (positions), the Encyclopedia of Arkansas, the city's and a church's pages
and Wikipedia. Every pin was looked at on Esri satellite pictures of 2023 or 2025 and every place has a Commons picture. Not
checked on the ground: who uses the buildings now, whether the Blessing house can be seen from the road, park hours, parking
anywhere but at the bridge. The pictures are mostly from 2012 to 2018.

## Leads
Places you read about and could not finish. One row each; delete the example row. Leave the table header.

| Place | Where | What is known | What is missing |
|---|---|---|---|
| Sellers House | 89 Acklin Gap Road, Conway, AR (35.13439, -92.38543) | Silas Owens stone house c.1940 (Register 05000042); a small house shows at the point | Not written for length |
| Quattlebaum-Pelletier House | 43 Ozark, near Twin Groves, AR (35.30358, -92.39893) | Owens, c.1942, long thin stones (05000494) | Trees; no building seen at the Register point |
| E. E. Hooten House | 400 Highway 25 N, Guy, AR (35.32036, -92.33817) | Early 1930s, stone added 1951 (05000039) | Trees hid it |
| S. D. Merritt House | 45 Highway 25 N, near Greenbrier, AR (35.27315, -92.38320) | Owens, c.1950, after the year line | Empty field at both Register points in 2025: may be gone |
| Owens houses after 1945 | Conway, Greenbrier, Republican, Enola | Silas Owens house (c.1948), Spears (1946), Merritt (1948), Tyler-Southerland (1948), Hall-Hogan store (1948), Ward (1949), Castleberry district (1946-50), Garrison (1951), Mt. Zion church (1952), Washburn (1953) | Later than the year line; near-miss candidates if wanted |
| Frauenthal & Schwarz Building | 824 Front Street, Conway, AR (35.09027, -92.44034) | 1879 store rebuilt c.1925 by Sanders & Ginocchio (92000956) | Not written; glassy front in the 2014 picture |
| Conway houses | Robinson Ave. to Donaghey, Conway, AR | Brown (1904, Charles Thompson), Halter (1905), D.O. Harton (1913), Little (1919), Hiegel (1911), Greeson-Cone (1921), Frank Robins (1922), Dunaway (1923), S.G. Smith (1924), Reuben Robins (1928), all listed | Not written; a second Conway batch |
| Oak Grove Cemetery, historic section | Bruce Street, Conway, AR (35.07985, -92.42855) | Listed 09000341, form with text | Not read closely |
| Cadron Settlement and Military Road | Cadron Settlement Park, Conway, AR (35.10877, -92.54468) | City park: a town of 1818, Trail of Tears route (Encyclopedia of Arkansas, city page) | The blockhouse is a replica; no source says what old work can be seen |
| Main Hall, Central College; First Baptist Church; Centerville United Methodist Church | Conway and Greenbrier, AR | Listed (75000385, 82000813, 100010313) | No form online |

## Tips
- The state survey layer's points (NR_Eligibi LIKE '3%') sat on the buildings for every Faulkner listing tried; Wikipedia's and the forms' 1927-datum points were up to 200 m off for several.
- photo_find.py look <id> --words "<old name>" found the moved bridge's pictures, which the plain search missed.
