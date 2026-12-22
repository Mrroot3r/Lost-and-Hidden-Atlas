# leads_mmpq: Leads: the Brooklyn Bridge, two Lotbinière mills, a Greenup County covered bridge, the Flick Cabin in Custer, the Dallas Sears complex
state: Kentucky, New York, Quebec, South Dakota, Texas
region: ky, nyc, qc, sd, tx
date: 2026-12-22
places: 6
file: data_leads_mmpq.py

## What this batch is
A scheduled leads run (job 3): 16 leads handed out by `leadq.py next 16`. Outcomes: 5 added (6 places: the Lotbinière lead holds two mills, recorded against moulin-du-portage-lotbiniere), 1 on the map already, 3 gone, 0 dropped, 7 nosource, 0 later, 0 not reached.
Added: the Brooklyn Bridge (Wikipedia); the Moulin du Portage and the Moulin du Domaine-de-Lotbinière (Canada's Historic Places, read with page.py at historicplaces.ca, and Wikipedia); the Oldtown Covered Bridge in Greenup County (Kentucky historical marker 1585, the City of Greenup's covered bridges page, the Kentucky Atlas and Gazetteer, Wikipedia); the Flick Cabin in Way Park, Custer (SDPB article by the 1881 Courthouse Museum's director; the National Register record names "Way Park Museum, also known as Log Cabin Museum" at the same corner, and the Commons picture of "Way Park Museum" shows the 1875 log cabin); the Sears, Roebuck and Co. complex in Dallas (The Dallas Morning News, 2019). Pins looked at with pincheck.py; the Brooklyn Bridge pin was moved off the mid-river Wikipedia point to the Brooklyn tower.
Not checked: hours anywhere (the Moulin du Portage's tourism page reset the connection; the Flick Cabin's opening not checked); parking for all six; who maintains the Oldtown bridge (Greenup says foot traffic only while Wikipedia says the bridge carries Frazer Branch Road, so conf='mixed'); the Brooklyn promenade's rules. The Park Service's record answered 504 throughout, so no Register form was read.
Gone: Parkersburg's Masonic Home (demolished 2020, per a blog quoting WTAP-TV); Green Island shops (car shop burned 2011 and pulled down per Wikipedia; the leaf-off aerial shows cleared ground and no roundhouse or water tower, so the roundhouse and tower were judged gone from the aerial alone: worth a second look by a person); Fort Church, Little Compton (the lead's own Wikipedia summary: batteries buried or built over).
Hesitated: the Flick Cabin's identity with the Register's "Way Park Museum" rests on the same park and corner, the 1875 date and the Commons picture, not on a source naming both (conf='mixed'); its brick='some' is from the Commons picture showing a red chimney. The Illinois Watch observatory was closed nosource, not gone: no source says the building is down. Second Presbyterian, Kansas City: the State Historical Society's finding aid confirms a building with drawings from 1914 on, but no address was found; the old Missouri religious-properties survey PDF answered 404.

## Leads
| Place | Where | What is known | What is missing |
|---|---|---|---|
| Second Presbyterian Church | Kansas City, MO | SHSMO finding aid K1467: congregation records 1905-2017 and drawings of its building from 1914 | Address, description, whether it stands |

## Tips
- historicplaces.ca reads in full with page.py for Quebec Register ids (`place-lieu.aspx?id=<n>`); the Quebec ministry's own `rpcq/detail.do?...&id=<n>` page answers "Élément inexistant" for the same numbers, which are federal-register ids.
- npgallery.nps.gov answered 504 to form.py for the whole session; historypointer.com/nris/resource/<number> gave the Register name, address and alternate name.
