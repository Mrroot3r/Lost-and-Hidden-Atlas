# leads_peqs

## What this batch is

A scheduled leads run of December 7, 2026: sixteen leads from `tools/leadq.py next 16`, each settled from sources read in the session. Outcomes (in `tools/lead_peqs.py`): 7 added (8 places), 1 on the map already, 2 gone, 5 nosource, 0 dropped, 1 later. None left untouched.

Added, in `data_leads_peqs.py`:
- Temple Bar Building, 44 Court Street, Brooklyn (from a video name): Brownstoner and the Old First Reformed Church fact sheet on George L. Morse. Brick not checked (the one Commons street view shows pale masonry and green cupolas; the walls' material is not stated).
- Wesley Building (Robert Morris Hotel), Philadelphia, for the video's "Robert Morris building". **Hesitation:** the video names it in passing beside Rittenhouse Plaza; the Wesley Building, known as the Robert Morris Hotel, is the only "Robert Morris" building a search found, so that is the reading taken. If a person knows another Robert Morris Building in Philadelphia, the lead should be reopened.
- Kensington Town House and Union Meetinghouse, Kensington NH (Wikipedia articles exist now; both from them and the Register records). The Union Meetinghouse pin falls on trees on the aerial and is `area`. Town office hours were not on the town's front page: `hours='?'`.
- Miner's Hat, Kellogg ID: the Register nomination (Idaho SHPO PDF) and Wikipedia. Filed as `landmark`.
- Gustaf Adolph Lutheran Church, New Sweden ME: Wikipedia and the Register record; pin moved 43 m onto the building east of Capitol Hill Road. **Hesitation:** the lead was titled "Timmerhuset, Gustaf Adolph Lutheran Church"; only the church was written up. Timmerhuset (a log house in New Sweden) was not researched. The church's web address (galc.org) now serves an unrelated spam site, so no service times.
- Warder-Totten House (Warder Mansion), Washington DC: the Register nomination and Wikipedia.
- Madison County Courthouse, Canton MS: the Register nomination of the Canton Courthouse Square Historic District. Red brick from Commons photographs; whether it is still a working courthouse was not checked (Commons files call it the "Old Madison County Courthouse").

Not added:
- Needham Carnegie library site: already on the map (`needham-carnegie-library-site`).
- Eastern Railroad station, Lynn: gone, replaced in 1952 (Wikipedia, Lynn station).
- Commercial Club building, Indianapolis: gone. **Hesitation:** the 1920s demolition rests on comments under a Shorpy photograph; the Encyclopedia of Indianapolis and Indiana Memory give the place and year (SW corner of S. Meridian and W. Pearl, 1893) but not its end.
- First National Bank of Walla Walla: nosource (1921 building near Second and Alder, Beezer Brothers, but no address and nothing on whether it stands).
- Chicago and North Western passenger station, Lincoln: nosource.
- Superior YMCA: nosource (nothing on whether it stands).
- Fourth Avenue Baptist Church, Louisville: nosource (no such church found; searches return Fourth Avenue Methodist).
- Raystown Branch guard lock: nosource (form not digitized; still no owner or way in).
- Studebaker School, South Bend: later (Indiana Memory record answered 429; city documents drawn by script).

Build dates in `built_gsnw.py` (Temple Bar, Gustaf Adolph, Union Meetinghouse); facts in `facts_qrtm.py`; pictures in `pics_mrfa.py` (Temple Bar, Canton).

## Leads

| Place | Where | What is known | What is missing |
|---|---|---|---|
| Timmerhuset | New Sweden, ME | Named in the lead with the Gustaf Adolph church | Not researched: what it is, who runs it, hours |

## Tips

- Pages that failed: digital.library.in.gov (Indiana Memory) answers HTTP 429 to page.py and failed in the web fetch tool once, though it read on another try; perfectduluthday.com answers 403 to page.py but reads with the web fetch tool; shorpy.com resets page.py's connection and reads with the web fetch tool; docs.southbendin.gov WebLink pages are drawn by script.
- galc.org, the Gustaf Adolph Lutheran Church's address on Wikipedia, now serves an unrelated spam site.
- `facts.py set` takes one place id per command, and every value needs its own source text (a bare "Wikipedia" is refused).
