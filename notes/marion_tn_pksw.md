# marion_tn_pksw: Tennessee: Marion County
state: Tennessee
region: tn
date: 2027-01-01
places: 20
file: data_marion_tn_pksw.py

## What this batch is
Twenty places in Marion County, Tennessee: South Pittsburg and Richard City, Jasper, Whitwell, Haletown, Monteagle and two country churches. Read through tools/form.py (Register records and nominations), the state survey layer (query COUNTY='Marion'), the South Pittsburg Historic Preservation Society's pages and Ketner's Mill's own site. Every pin was looked at on the state's leaf-off aerial or the Esri picture. Eleven places have a Commons picture. Not checked: nothing on the ground; present use of several churches and the depot; parking; whether the South Pittsburg district churches have changed since the 1990 nomination; stars for places with no picture are cautious.

## Leads
Places read about and not finished.

| Place | Where | What is known | What is missing |
|---|---|---|---|
| Sam Houston Academy | Jasper, TN (35.07606, -85.62379) | State survey: brick school of 1856 | The aerial shows a long metal-roofed building there; a source that says the school still stands |
| Graham House (log) | Highway 156, Shellmound side (34.99815, -85.57880) | State survey: log house of 1889, unoccupied | No building seen at the survey point |
| Byrd House | Jasper (35.0655, -85.63664) | State survey: frame house of 1840 | Only a small structure under trees; a picture or description |
| Bettis House and barns | east of Jasper (35.05811, -85.56289) | State survey: house, barn and smokehouse of 1840 | Which roofs are the old ones |
| Oak Grove Church | East Valley Road (35.12666, -85.51589) | State survey: frame church of 1889 | Whether the church there now is that building |
| Victoria Depot | Victoria (35.15426, -85.55351) | State survey: depot of 1880 | The roof at the point does not look like a depot; a picture |
| Martin Springs church | Martin Springs (35.16215, -85.78841) | State survey: frame church of 1915; red roof on the aerial | A description or picture |
| Cook-Headrick House | South Pittsburg (35.01359, -85.71176) | District nomination: Italianate house at Oak and 4th; survey dates it 1879 | A picture; private house |
| Holly Avenue Methodist Church | 417 Holly, South Pittsburg | District nomination: brick Gothic Revival of about 1930 | Roof not picked out on the aerial |
| Orme company houses | Orme (35.0117, -85.8066) | State survey: company houses of about 1910; Times Free Press wrote on Orme in 2017 | The article was not read; which houses remain |
| Prentice Cooper fire tower | 35.13026, -85.42759 | Standing by the Register form for Big Hill | A source that tells more than a photo caption |

## Tips
- TDOT leaf-off export (tnmap.tn.gov/arcgis/rest/services/BASEMAPS/IMAGERY_WEB_MERCATOR/MapServer/export) drawn with ortho.export settles Marion County pins; the Esri pictures over South Pittsburg and Jasper are from 2020.
- The listing point for Hales Bar powerhouse is on land east of it; the powerhouse is the long roof with round caps in the river (35.0466, -85.5381).
- Marion Memorial Bridge was demolished 2012-2015; Sequatchie River bridge and the Penn-Dixie office of the survey are gone too.
- The historicsouthpittsburgtn.org pages read well with page.py; en.wikipedia answered 429 and was left alone.
- `new_batch.py tn Marion` names the file data_marion_tn_....py, so picking the "newest data_tn_ file" to edit hits an older county's.
