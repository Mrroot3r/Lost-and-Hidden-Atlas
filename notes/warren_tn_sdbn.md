# warren_tn_sdbn: Tennessee: Warren County
state: Tennessee
region: tn
date: 2027-01-01
places: 21
file: data_warren_tn_sdbn.py

## What this batch is
Twenty-one places in Warren County: McMinnville, Rock Island, Vervilla and the country around them. Eighteen are
National Register listings, read through tools/form.py (the Webb Hotel has no form, so its facts come from a state
marker on hmdb.org and the Wikipedia county list). The other three are the courthouse, Great Falls Dam and the
roofless Poplar Tavern, from the state's historic building survey, Register forms, Wikipedia and aerial pictures.
Eighteen places have a Commons picture. Pins were checked on the state's leaf-off aerial, flown in 2022. Nothing was
seen on the ground. Opening hours were read only for Falcon Rest. Ownership, parking and what private houses look
like from the road were not checked. The Poplar Tavern rests on the survey's point and on aerial pictures only.

## Leads

| Place | Where | What is known | What is missing |
|---|---|---|---|
| Rock Island Depot | Rock Island, TN (35.79319, -85.61451) | State survey WR-144: frame depot of about 1915 | A picture or a second source that the building at the point is the depot |
| Spring Castle spring house | Rock Island, TN (35.80325, -85.62775) | State Parks marker on hmdb.org (m=184515): an elaborate stone spring house of the cotton mill | Nothing shows through the trees on the aerial; a ground position |
| Collins River railroad bridge | near McMinnville, TN (35.70833, -85.73707) | State survey WR-59: steel bridge on coursed stone piers, about 1890 | A second source or picture |
| "Halfway House" (Hanlan place) | near Vervilla, TN (35.5749, -85.87966) | State survey WR-158: Flemish-bond brick stagecoach inn built before 1812 | Which building at the point it is; the aerial shows a large altered house |
| Old Hannah School | near Vervilla, TN (35.59459, -85.8694) | State survey WR-161: brick schoolhouse of about 1850 | A picture or a newer source that the red-roofed building is it |
| Old Ramsey Place | Viola, TN (35.53019, -85.87596) | State survey WR-110: two-story brick house of about 1820 with columned porches | A picture or second source |
| Viola Church of Christ and Methodist Church | Viola, TN (35.53788, -85.8597; 35.54111, -85.86116) | State survey WR-116 (1890, lancet windows, bellcast steeple) and WR-119 (1897); both standing on the aerial | Pictures and a second source |
| Morrison churches and store row | Morrison, TN (35.60063, -85.9225; 35.60189, -85.91919; 35.60242, -85.91994) | State survey WR-588 (1908, two towers), WR-652 (1914, brick), WR-579 | Pictures and a second source |
| Lawson's Mill ruins and swinging bridge | Hickory Creek, TN (35.62876, -85.82137) | State survey WR-99, WR-98: concrete head race, dam rubble, cable footbridge | Whether anything is left; woods on private land |
| Shells Ford mill ruins | near McMinnville, TN (35.67489, -85.70795) | State survey WR-172: limestone walls and head race | Nothing shows on the aerial; a position |
| McBride log house | near Viola, TN (35.56443, -85.81123) | State survey WR-87: fine two-story log house of about 1840 | Only woods at the point on the aerial |

## Tips
- The state survey layer (tnmap.tn.gov HISTORICAL_COMMISSION/MapServer/0) has 731 Warren County records with construction type and comments; name the fields, never OWNER or INFORMANT.
- The state's leaf-off export (BASEMAPS/IMAGERY_WEB_MERCATOR) is far sharper here than Esri (2020-21); its flight year for a spot comes from an identify call on the same service (Warren: 2022).
- Brian Stansberry's "-tn1" Commons photographs cover most Warren County listings; photo_find look finds them by name.
- The Register point for the Martin-Miller Farm is in woods about 600 m from the house at 1597 Old Rock Island Road.
- falconrest.com reads with page.py and gives hours; tennesseeencyclopedia.net answers 403 and ctas.tennessee.edu reset the connection (left alone).
