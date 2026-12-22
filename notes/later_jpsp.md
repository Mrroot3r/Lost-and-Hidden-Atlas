# later_jpsp: the later pile, read through the owner's Chrome (December 22, 2026)

A scheduled run of job 13. Fifteen places behind a page that would not open were taken from
`built.py next 6 --tried` (twice, the second list in part) and `archs.py next 6 --tried`.
One new tab, read only, closed at the end. Nothing was typed, no sign-in, no download.

Files: `tools/built_zjbk.py`, `tools/archs_jpsp.py`, `tools/facts_vypj.py`.

**Count:** 17 pages tried, 16 opened, 1 showed a robot check. 1 place got dates, 12 were recorded as
looked (7 for a date, 5 for an architect), 2 as later.

## Dates (built.py)

| Place | Page | Opened? | Recorded |
|---|---|---|---|
| michigan-trust-building-grand-rapids | Wikipedia: Michigan Trust Company Building | yes | set: begun 1891, completed 1892; facts material (sandstone; brick; terracotta), floors 10. The SAH Archipedia page was not needed and not opened. |
| portville-free-library | Wikipedia: Portville Free Library | yes | looked: built 1847, no dated start or finish |
| erie-station-elmira | Library of Congress, loc.gov/item/ny0497 | **no: robot check** ("Performing security verification"), left alone | later (second failed try; it now rests) |
| st-joan-of-arc-church-indianapolis | The Criterion, October 1, 2021 (the archindy.org address redirects to criteriononline.com); the parish home page, sjoa.org | yes, both | looked: "dedicated in 1929", no day and no start; the parish home page has no history |
| cove-warehouse-wethersfield | Historic Buildings of Connecticut, ?p=53 | yes | looked: "built around 1690", restored 1934 |
| sharpstein-school-walla-walla | School Designs project page; Walla Walla 2020, 2001 awards | yes, both | looked: built 1898 (1898-1905 in the second), no dated start or finish; facts material brick, floors 3 |
| trinity-episcopal-church-parkersburg | Wikipedia: Trinity Episcopal Church (Parkersburg) | yes | looked: old church torn down 1878, present one completed and consecrated 1879, bare years and no start |
| garcia-opera-house-socorro-nm | Wikipedia: Garcia Opera House | yes | looked: "built in 1886" only |
| log-cabin-oak-park-heights | Wikipedia: Log Cabin (Oak Park Heights) | yes | looked: no building dates; fact fire "1932-05 replaced" (the Chicken Shack burned in May 1932 and the log roadhouse replaced it) |
| lord-nelson-orange-lodge-woody-point | Canadian Register, place-lieu.aspx?id=2229 | yes, but it is the wrong place | later: the page is about Hearn House, Brigus (second failed try; it now rests) |

## Architects (archs.py)

| Place | Page | Opened? | Recorded |
|---|---|---|---|
| panna-maria-church | Handbook of Texas: Panna Maria, TX | yes | looked: nobody named |
| blydenburgh-new-mill-smithtown | Suffolk County Parks: Blydenburgh County Park | yes | looked: names only the owners who had the mill built (Isaac Blydenburgh, Joshua Smith II, Caleb Smith II) |
| clyde-public-library-carnegie | Clyde Public Library: history | yes | looked: nobody named; fact material granite ("Sandusky County granite") |
| lebanon-public-library-carnegie | Lebanon Public Library: about us | yes | looked: the page has no history of the building |
| cheboygan-carnegie-library | Clio entry 123222 | yes | looked: nobody named |

## Not done

- **firemans-fountain-chattanooga** was handed out and not tried: its one unread source is the Park
  Service's nomination file (`npgallery.nps.gov/NRHP/GetAsset/NRHP/79002438_text`), an address that
  may hand the browser a file to save, and this job downloads nothing. Nothing was recorded for it.
- From the second dates list, juniata-carnegie-hall-museum and nut-grove-albany were not reached.

## For a person to look at

- **lord-nelson-orange-lodge-woody-point**: the place's only source link is wrong. Canadian Register
  id 2229 is Hearn House at Brigus, not the lodge. The place needs its right Register address.
- **loc.gov** shows a robot check to this browser; HAER pages there will stay in the pile.

## Tips

- Wikipedia opens every time in the browser (the shell's 429s are the shell's); several pages on it
  can go in one batch. Most give "built in" a year and nothing more, as the test run found.
- No page asked the session to do anything.
