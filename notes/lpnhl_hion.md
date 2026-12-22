# lpnhl_hion: National Historic Landmarks, Hawaii, Oregon and Nevada
state: Hawaii, Nevada, Oregon
region: hi, nv, or
date: 2026-12-22
places: 18
file: data_lpnhl_hion.py

## What this batch is

Eighteen National Historic Landmarks that the Atlas lacked: Hawaii 11, Oregon 5, Nevada 2, from Wikipedia's lists of landmarks in the three states (23 rows). Facts come from the National Register and landmark forms (npgallery.nps.gov), Wikipedia's articles, the National Park Service, and the pages of those who run the places: Hawaiian Mission Houses, Pearl Harbor Aviation Museum, Oregon State Parks, Nevada State Railroad Museum. Lahaina is written as it is after the fire of August 2023, from Maui Now's reports of October 8, 2025 and July 18, 2026 (the first quotes the Lahaina Restoration Foundation) and the foundation's banyan page. Every pin was looked at on an aerial. NOT checked: the McKeen car's landmark form (05000968 is only a picture there) and the text of the Skidmore form beyond its opening pages; which hall the McKeen car stands in; CINCPAC's building by any sign (position and shape only); the fee at Poliʻahu Heiau's pull-off; whether University and Villard halls can be entered; visiting hours at Kawaiahaʻo Church other than the service; brick, for most places. Sources disagree on the cost of the Hickam barracks (the form $6 million, Wikipedia $1,039,000), so no cost is given. Two rows were already on the map (Piʻilanihale and Puʻukoholā heiau). Two were left out: Opana Radar Site (closed, no old building) and the Fort Astoria site (a small park with a 1956 reconstruction).

## Leads

| Name | Town, State | What is known | What is missing |
|---|---|---|---|
| ʻIliʻiliʻōpae Heiau (Hōkūkano-ʻUalapuʻe Complex) | ʻUalapuʻe, Molokaʻi, Hawaii | National Historic Landmark 66000304: six heiau and two fishponds; the form says access is restricted, and the great heiau is on private land about half a mile north of Highway 450 | A page of the owner or manager that invites visitors |
| Loʻaloʻa Heiau | Kaupō, Maui, Hawaii | National Historic Landmark 66000301, a large intact luakini heiau; private land | A page of the owner or manager that invites visitors |

## Tips

- When npgallery's pdfhost address answers 504, `https://npgallery.nps.gov/NRHP/GetAsset/NHLS/<ref>_text` opened with `tools/page.py` often gives the form.
- UTM positions in Hawaiian forms are on the Old Hawaiian datum: they fall some 300 to 400 m from the true spot, so look for the site southeast of the converted point.
- The Lahaina Historic District's point on the Register list is north of the old town; the courthouse square is the better pin.
