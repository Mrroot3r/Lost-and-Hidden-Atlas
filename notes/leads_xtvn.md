# leads_xtvn: Leads settled: the Storz chimney, a Portland settlement house and an Orange Turnpike inn
state: Nebraska, New York, Oregon
region: midh, ne, or
date: 2026-12-10
places: 3
file: data_leads_xtvn.py

## What this batch is
A scheduled leads session (Claude Opus 5.5) handed 16 leads by `leadq.py next 16`. All 16 were settled: 3 added, 1 onmap, 4 gone, 1 dropped, 6 nosource, 1 later (outcomes in `tools/lead_xtvn.py`). None was left untouched.

Added: the **Storz Brewery chimney**, North Omaha (North Omaha History, 2015 and 2025; the chimney's round top was found on the aerial about 110 m east of North 16th Street; private industrial ground, view from the street); **Neighborhood House**, Portland, Oregon (Register record and 1979 form, Oregon Encyclopedia; now the Cedarwood Waldorf School per the NAIS directory, view only, next to Lair Hill Park); the **Checkerboard Inn**, Monroe, New York (Wikipedia from the 2006 Register form; town-owned, beside the Mansion Ridge golf clubhouse). Not checked: anything on the ground; the Checkerboard Inn's state today (the newest source read is Wikipedia, whose sources run to 2009; it shows standing on the aerial), and whether visitors may walk up to it; who owns the Storz chimney's ground and when the chimney was built; brick for the Storz chimney and the Checkerboard Inn (no picture; Commons has none for the chimney). Dates recorded for Neighborhood House only (work begun October 3, 1909, dedicated December 7, 1910).

Outcomes, and where I hesitated:
- Onmap: Egmont Key (fort-dade-egmont-key, which covers the fort and the lighthouse).
- Gone: Wanamaker's Grand Depot (razed, replaced 1911 by the Wanamaker Building, on the map); Pierce's Palace Hotel, Buffalo (burned February 16, 1881); the McWhirr store, Fall River (a 2008 blog says demolished years ago; no date: hesitated, a thin source for gone); the 1884 State Agricultural Pavilion, Sacramento (razed 1908). For the pavilion I took the video's "Pavilion" to be the 1884 one; the fair's later Agricultural Pavilion on Stockton Boulevard (now UC Davis Medical Center) still stands and is not on the map. Also Safford High School's 1915 building (razed in the mid-1990s, Wikipedia).
- Dropped: Dulcito Plantation, near New Iberia: private house down a private drive; Wikipedia's coordinate now falls on a house in a grove, not confirmed as Dulcito.
- Nosource: Fifth Avenue Hotel, Topeka (stood at SW 5th and Quincy in 1939; fate not found; hesitated, could be gone); Lafayette, Indiana high school of 1890 (SW corner of Sixth and Columbia; fate not found); Lyric Theatre, Philadelphia (five Lyrics in 1914; which one unknown); Michigan Central depot, Saginaw (several; which one unknown); Mappa Hall, Barneveld (no position).
- Later: Lima Tuberculosis Hospital: the news pages on its demolition answered 404 and the aerial shows it part demolished.

## Leads
| Place | Where | What is known | What is missing |
|---|---|---|---|
| State Fair Agricultural Pavilion (Stockton Boulevard) | 2922 Stockton Boulevard, Sacramento, CA | Wikipedia (California State Fair): the former Agricultural Pavilion of the 1909 fairgrounds is now a UC Davis Medical Center facility | Its date, a description and a view from a public way |
| Storz Brewery building, 1807 North 16th Street | Omaha, NE | North Omaha History (2015): the last major building of the brewery still stands there | Its date and whether it still stands |

## Tips
- Hometown Stations (Lima, Ohio) article addresses change between `news/` and `news/allen_county/` and both answered 404; their archived copies cannot be read from here.
- The kspatriot.org copy of the WPA's Kansas guide (1939) gives addresses and dates for Topeka's old buildings and reads with `page.py`.
- My first batch time was typed ahead of the clock and `check.py` refused it: take it from `date -u` at the moment of writing.
