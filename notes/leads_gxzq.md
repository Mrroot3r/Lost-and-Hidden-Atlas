# leads_gxzq: Leads finished: Prince Rupert, Edmonton, Winnipeg, Schuyler Lake, Sioux Falls and Shelter Island
state: Alberta, British Columbia, Manitoba, New York, South Dakota
region: ab, bc, mb, nyc, scho, sd
date: 2026-12-12
places: 6
file: data_leads_gxzq.py

## What this batch is
A scheduled leads session: 16 leads from `tools/leadq.py next 16`. Outcomes: 6 added, 1 on the map already, 2 gone, 2 dropped, 4 nosource, 1 later, 0 not reached. Added: Kwinitsa Railway Station museum (Prince Rupert), Strathcona Fire Hall No. 1 (Edmonton), Brookside Cemetery (Winnipeg), Schuyler Lake Stone Church, First Methodist Episcopal / First United Methodist Church (Sioux Falls) and Manhanset Chapel (Shelter Island). Sources were read with `page.py`, `wiki_raw.py` and `form.py`, found through web search: the Canadian Register of Historic Places, RETROactive, The Northern View (2011), the Museum of Northern BC, the City of Winnipeg's cemetery page, a 1950 Universalist history of the Schuyler Lake church, HMdb, a South Dakota marker text on Waymarking, the Sioux Falls church's own site and the Park Service record. Dates went into `built_gcgs.py` (Strathcona, Schuyler Lake, Sioux Falls) and facts into `facts_kpby.py`. Pins looked at on the aerial; none was moved. NOT checked: anything on the ground; hours for the Kwinitsa museum and the Walterdale Theatre (`hours='?'`); Brookside's summer hours (the city gives only November to February); parking everywhere; what the Schuyler Lake church is used for now (a 2024 Register listing at 7378 NY 28 is the newest evidence that it stands; the state marker there oddly says "Site of"); red brick except Strathcona (`?` for the other five). Hesitations: Sioux Falls rests on the marker text saying the 1913 church was dedicated "at this site" plus the church's 2025 page (the aerial shows a domed church at the marker point); Strathcona's pin is an address lookup marked `site` because the small hall could not be picked out on the aerial; the Shelter Island lead also named the Heights district and Camp Quinipet, and only the chapel was added; the Kansas City, Kansas lead held three listings and was closed as nosource (Huron Building imploded 1999, Immanuel Baptist is mid-century modern, First AME has no readable source); the Lancaster YMCA was closed as gone for the 1901 building, though the video does not say which YMCA it meant. Pages that failed: banknotehistory.spmc.org (connection reset: Kansas Valley National Bank left as later), kcpl.i8.dgicloud.com (reset), umc.org (403), visitprincerupert.com (404), parks.ny.gov form PDFs for Schuyler Lake and Whalen Bottling (404), pipeorgandatabase.org (drawn by script).

## Leads
| Place | Where | What is known | What is missing |
|---|---|---|---|
| Shelter Island Heights Historic District; Camp Quinipet | Shelter Island Heights, NY (41.0844, -72.3572; camp 41.0708, -72.3822) | Register district (1993); Camp Quinipet a Methodist camp with 19 buildings from about 1830 to 1965 (Wikipedia) | The district nomination for its best buildings; whether the camp takes visitors |
| First African Methodist Episcopal Church | Kansas City, KS (NRHP 100011120, listed late 2024) | Only the Park Service weekly list of 29 Nov 2024 names it | Address, date, description |

## Tips
- WebSearch worked without asking for approval in this scheduled run and found the pages `page.py` then read; the web fetch tool was not used.
- `photo_find.py look` on five places ran past ten minutes (Commons slow, no login); start it with nohup and wait, as the prompt says.
- Kansas Historic Sites Board minutes (`kansashistory.gov/preserve/pdfs/Minutes_MMDDYYYY.pdf`) summarise each nomination with its style and period: they settled Immanuel Baptist (mid-century modern) in one read.
