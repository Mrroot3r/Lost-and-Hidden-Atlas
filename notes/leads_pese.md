# leads_pese: Leads: Milwaukee Safety Building and the Buffalo Normal School
state: New York, Wisconsin
region: wi, wny
date: 2026-12-03
places: 2
file: data_leads_pese.py

## What this batch is
A scheduled leads run: twelve leads from `leadq.py next 12`, all names heard in walk-through videos. Outcomes: 2 added, 0 onmap, 4 gone, 0 dropped, 6 nosource, 0 later. Added: the Milwaukee County Safety Building (Wisconsin Historical Society inventory record 111205; Urban Milwaukee, December 2025 and September 2026, on the county's plan to raze it for a new criminal courthouse, work expected from about the end of 2026) and the 1913–1914 Buffalo State Normal School building, later Grover Cleveland High School (SUNY Buffalo State's own history pages, the Buffalo Architecture Index, Preservation Ready Sites, Wikipedia). Gone: DeGive's Grand Opera House in Atlanta (Loew's Grand, burned 1978; Wikipedia), Boise's first Ada County Courthouse (City of Boise, Shaping Boise Landmarks), Galen Hall in Atlantic City (torn down 1959; Restaurant Ware Collectors Network), and the Los Angeles State Normal School's downtown campus (Wikipedia; PBS SoCal Lost LA). Nosource: the Schwabacher Brothers store in Walla Walla, the old Tarrant County jail, the old Muncie High School, an unnamed Saginaw high school, the Worcester YMCA and the Louisville Catholic Club (the reasons are in `tools/lead_pese.py`). Pages that failed: the Milwaukee County Historical Society's Safety Building PDF (HTTP 403), Wisconsin Historical Society record HI119411 (404), a Muncie history article on bluewaterhealthyliving.com (403), berksnostalgia.com (404); none was needed in the end. Not checked: interiors, parking spots, and the Safety Building's state on the day (demolition may have begun). Where I hesitated: the Safety Building's years (the inventory gives 1927 as year built and also "built in 1928 and 1929"; Urban Milwaukee says 1929), so it carries `conf='mixed'`; its style is Art Deco or Art Moderne in the inventory, which is not the modernism rule 8 excludes. The Buffalo lead may have meant the first building of 1869–1871 (gone, razed from November 1914) rather than its 1914 successor; the entry is the successor and says what happened to the first. Its dates (cornerstone October 9, 1913; classes from September 1914) earn the "Seems impossible" mark from the rule. Brick for both was read from the Commons pictures chosen for them.

## Leads
| Place | Where | What is known | What is missing |
|---|---|---|---|
| Tarrant County jail of 1918 (Criminal Courts Building), 200 West Belknap Street | Fort Worth, TX | Tarrant County Sheriff's history of the jail: built 1918, remodelled for offices, now the county's community supervision department; a Texas Historical Commission marker exists | A read of the marker or Register form for its architect and look, and a pin check |

## Tips
- Video leads for whole downtowns often name a building type only ("YMCA", "high school with the tower"); when the video record already says "no name given", close it as nosource at once rather than searching.
- The Restaurant Ware Collectors Network's IDwiki pages carry short, dated histories of old hotels (Galen Hall's demolition year came from there when nothing else turned up).
