# leads_vpja: Leads settled: Tacoma, Mobile, Paris (Arkansas), Forest Hill (Maryland)
state: Alabama, Arkansas, Maryland, Washington
region: al, ar, md, wa
date: 2026-12-04
places: 4
file: data_leads_vpja.py

## What this batch is
A scheduled leads session (`leadq.py next 12`). Of the twelve leads: 4 added, 0 onmap, 2 gone, 3 dropped, 3 nosource, 0 later; no page failure kept a lead open. Added: St. Luke's Memorial Episcopal Church in Tacoma, the 1880s stone church taken down downtown and rebuilt in the North End by 1947 (Clio, the Pacific Coast Architecture Database; they give the dates differently, both kept, `conf='mixed'`); Government Street United Methodist Church in Mobile (the 1984 HMdb marker, the Encyclopedia of Alabama); the Tolbert E. Gill House and Evelyn Gill Walker House in Paris, Arkansas, two concrete-and-stone folk houses with faux-log concrete work, as one entry (Park Service records and both 1993 Register forms, read with `form.py`); and the Ma & Pa station at Forest Hill, Maryland (the HMdb marker says it is intact; a Wikimedia Commons photograph of December 2021, 6 m from the marker, shows the small wooden station). Gone: the domed 1850s Odd Fellows Hall in Indianapolis (demolished 1907, Clio) and the 1906-07 St. Paul Auditorium (demolished 1982, Wikipedia; its 1932 wing is the Roy Wilkins Auditorium). Dropped: the Sheboygan Valley lime kilns (a private residence since 1963, no viewing point), the Black Springs firehouse (a 1970 cement-block garage, now a museum) and the Pilot Hosiery Mill (a 1944 concrete-block factory). Nosource: Cincinnati's "old fire city hall" (no building can be picked out), the Barton Mountain quarries (only a blog's transcription of a quarry history; nothing on what is left or access) and Erie's Downtown YMCA (only a blog and Waymarking, which disagree on 1910 and 1912). Not checked: anything on the ground; service times for both churches (no parish page could be tied to the building; the Tacoma parish's squarespace page gives Sunday times but names no town), so both are view-only with `hours='?'`; owners and current use of the Forest Hill station; parking everywhere. All four pins are address points or the marker's position, looked at on the aerial. Red brick: no for Tacoma (Wilkeson sandstone, Clio), the Gill houses (stone and concrete, Register forms and the photograph) and the wooden station (photograph); `?` for Mobile (stuccoed).

Where I hesitated: the Pilot Hosiery Mill and the Black Springs firehouse both have good sources and are Register-listed; dropped as plain mid-century buildings whose claim is history of use, not the building. The Forest Hill station rests on one marker and one photograph; its pin is `site`. The Indianapolis lead said "domed building", which is the hall pulled down in 1907; the 1908 Odd Fellow Building (One North Pennsylvania) on the site stands and is not on the Atlas.

## Leads
Places you read about and could not finish. One row each; delete the example row. Leave the table header.

| Place | Where | What is known | What is missing |
|---|---|---|---|
| Odd Fellow Building (One North Pennsylvania) | Pennsylvania and Washington Streets, Indianapolis, IN | Clio: 13-story building by Rubush & Hunter, dedicated 1908, briefly Indiana's tallest; Wikipedia article "One North Pennsylvania" | Not written up; a position and a look on the aerial |
| Roy Wilkins Auditorium | St. Paul, MN (44.94485, -93.09945, Wikipedia) | Wikipedia: 1932 arena wing of the old St. Paul Auditorium, designed by Clarence W. Wigington; the 1907 hall was demolished in 1982 | Not written up |

## Tips
- North Carolina Register forms answer at `https://files.nc.gov/ncdcr/nr/<code>.pdf` (Surry County SR1494 read in full) while the `dncr.nc.gov/nr/<code>/download` address in search results answered 404; `form.py` has no state road for North Carolina yet.
- `leadq.py done` names its outcome file with its own four letters (here `lead_vpja.py`); name the data file after it before building, or the batch and branch end up with different letters.
