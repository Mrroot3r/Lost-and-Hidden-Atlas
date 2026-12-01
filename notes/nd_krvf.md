# nd_krvf: North Dakota: a mansion, a land-office round house, three barns, brick and wooden churches, a hotel and a bonanza farm
state: North Dakota
region: nd
date: 2026-12-01
places: 11
file: data_nd_krvf.py

## What this batch is
Eleven National Register listings the Atlas lacked, spread over Wells, Eddy, Walsh, Richland, McLean, McHenry and Divide counties: Beiseker Mansion, Hurd Round House, the Marriage octagonal barn, St. Stanislaus at Warsaw, Elmwood (Grafton), Adams-Fairview Bonanza Farm, Holy Trinity Ukrainian church (Wilton), Hotel Berry (Velva), Norway Lutheran (Denbigh), Liberty Baptist (Kief) and the Nielsen fourteen-side barn. Claimed with `choose.py --thinnest` (North Dakota had 99 places). Each Register record and form was read with `form.py` (the Hotel Berry form is only photographs, so its text rests on the record and Wikipedia). Present use and access came from web search results only, never a managing body's page; hours and interiors were not checked. Pins are the Register's points except St. Stanislaus and the Nielsen barn (moved onto buildings seen on the aerial); the Marriage barn, Norway church and Kief church could not be found on the aerial and are marked as areas. No LiDAR pass. Pictures: five found on Commons (Elmwood, Adams-Fairview, Holy Trinity, Liberty Baptist, and a Norway Lutheran picture that is probably the Denbigh church: its caption was a name match only).

## Leads
| Place | Where | What is known | What is missing |
|---|---|---|---|
| St. Joseph's Chapel | Minto, Walsh County (48.30962) | Register 94000556, 1907, built by Joseph Kosmatka, Gothic and Colonial Revival, Polish congregation | The form's narrative was not read in detail |
| Brown Stone House | Montpelier, Stutsman County | Register 03001545, built 1889 | Form not read |
| Carroll House Hotel | Fullerton, Dickey County | Register 94000221, 1889 | Form not read |
| Travelers Hotel | Noonan, Divide County | Register 10000423, 1910 | Form not read |

## Tips
- `form.py` text for Park Service forms has the checkbox block ahead of the narrative; searching the saved text for "STATEMENT OF SIGNIFICANCE" or the description heading and reading about 2,000 characters from there was quickest.
- `photo_find.py new` took about three minutes before it printed; run it in the background from the start.
