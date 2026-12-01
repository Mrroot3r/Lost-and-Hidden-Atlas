# nb_wqhd: Dalhousie, Bathurst, Miramichi, Shediac, Sussex, Sackville, Woodstock, St. Stephen and Saint John, New Brunswick
state: New Brunswick
region: nb
date: 2026-12-01
places: 13
file: data_nb_wqhd.py

## What this batch is
Thirteen standing places in New Brunswick (93 on the map before, 106 after), from the Canadian Register of Historic Places: the Dalhousie Town Hall (1939), two of Thomas Fuller's federal post offices (Bathurst 1885, Chatham/Miramichi 1892-95) and Saint John's Old Post Office (1881), three churches (St. George's in Bathurst, Milltown United and St. Stephen's Roman Catholic in St. Stephen, Upper Sackville United), the Shediac and Sussex railway stations, the Pascal-Poirier House in Shediac, and the Carleton County Jail and L. P. Fisher Library in Woodstock. Each Register statement was read with `page.py --all`; the Sussex station also from the town's page. Region nb was claimed with `choose.py --thinnest`. Pins are the ArcGIS geocoder's point for each Register street address, each looked at on the aerial; the St. Stephen's RC pin was moved 45 m onto the church with `pix.py`, and Milltown United uses the 452 address from the Register's text because the 345 in its heading fell on a small house. Not checked: opening hours (every place that may be entered is `hours='?'`), parking on the ground, interiors, whether the Fuller post offices can be entered. L. P. Fisher Library's brick is described by the Register as mauve; a Commons photograph looks red-brown, so brick is left `?`. Pictures: 5 chosen (Bathurst, Sussex station, jail, library, Saint John post office), the other 8 none. One date recorded with `built.py`.

## Leads
| Place | Where | What is known | What is missing |
|---|---|---|---|
| Holy Trinity Anglican Church | Lower Saint Marys, east of Fredericton, NB (Highway 105) | Register id 2713: 1846 cruciform Gothic Revival church, an early Bishop Medley church with butternut pews; Provincial Historic Site | A coordinate: the geocoder has no address point on Highway 105 and "Lower Saint Marys" is only a locality |
| Trinity Anglican Church | Sussex, NB (857 Main Street) | Register id 8713: 1874-76 Gothic Revival, McKean and Fairweather, stained glass, rood screen; full statement read | The geocoder's address point fell in an empty meadow; the church was not clearly found on the aerial, so no pin was made |
| Pascal-Poirier House museum hours, Shediac station and Sussex station museums | Shediac and Sussex, NB | Places are on the map with hours '?' | A page of whoever runs each (town of Shediac, the museums) giving days and times |
| Other Shediac Main Street Register places (Deacon-Surette Pharmacy, Edna Cormier Building, Scovil House, Webster House) | Shediac, NB | Local Historic Places listed in a search | Register ids and statements |
| Kirkhill Cemetery, Wallace Twins Houses | Sussex, NB | Register ids 8704 and 10338 | Statements read, pins |
| Other Woodstock Register entries (Carleton Lodge Oddfellows Hall, former Woodstock African Methodist Episcopal church, 115 St. James Street; Newnham & Slipp Pharmacy, 604 Main Street) | Woodstock, NB | Register ids 8545 and 5425 | Statements read |

## Tips
- A web search with `allowed_domains: ["historicplaces.ca"]` and the town's name returns the Register ids of a whole town at once (Shediac gave ten); then read each with `page.py <url> --all -n 40000`.
- The search summary can describe the wrong record (it once called the jail page "a data error" when the page itself was right): read the Register page itself, never the summary.
- In `photo_find.py look`, the numbers printed for each place restart at 1; when several places are looked at together, check the number against that place's own list before `set` (one pick was entered from the wrong list and had to be set again).
- The ArcGIS geocoder's address points were right for 11 of 13 Register addresses; a Register page can give two different street numbers (Milltown United: 345 in the heading, 452 in the text), so geocode both when the aerial shows a house.
