# leads_ykag: Leads settled (ykag)
state: Kentucky, Massachusetts, Pennsylvania, Texas, Virginia
region: ky, pae, tx, va, worc
date: 2026-12-23
places: 6
file: data_leads_ykag.py

## What this batch is
A scheduled leads run: 16 leads were handed out by `leadq.py next 16`. Outcomes: 5 added (6 places, since one lead covered two forge mansions), 3 on the map already, 2 dropped, 1 nosource, 5 later, 0 not reached.

Added: the San Jacinto County Jail (Old Jail Museum) at Coldspring, Texas (Wikipedia, the Texas Historical Commission's marker record, the Register record 80004148); the old Worcester YWCA on Chatham Street, now Chatham Lofts (Wikipedia, the016, Worcester Business Journal, History Pointer); the old Henry Clay High School at 701 East Main Street, Lexington, Kentucky (Wikipedia, the Lexington History Museum wiki, LEX 18, WEKU); Appomattox Manor at City Point, Hopewell, Virginia (Wikipedia, two Park Service pages); and Windsor Forge Mansion and Spring Grove Forge Mansion in Lancaster County, Pennsylvania (Wikipedia and the Register records 89002283 and 84003447). Pages were read with `page.py`, `wiki_raw.py` and `form.py`; web searches found the addresses. Every pin was looked at on the aerial; Appomattox Manor was moved 25 m onto the house.

Not checked: the Coldspring museum's hours (no page of the historical commission's gives any, so `hours='?'`); red brick for the YWCA, Henry Clay and Appomattox Manor (`'?'`); which wing of the Lexington complex is the 1928 building and which building at Windsor Forge is the mansion (both pinned as the site); whether the two Pennsylvania houses can actually be seen through the trees (OpenStreetMap puts the public road 70 m and 90 m away); interiors. Sources disagree on the YWCA's date (1890s or 1915 to 1924; Wikipedia gives 1892) and on Henry Clay's (built 1926 or opened 1928, and moved out in 1970, 1971 or 1973): both are given, `conf='mixed'`.

Hesitations:
- The Worcester YWCA entry is named "Worcester Young Women's Christian Association (Chatham Lofts)" on purpose: its Wikipedia article's picture is of the YWCA's 1962 International Style building, 400 m away, and a name sharing the word "YWCA" with the article title would let the article-photo lookup put that picture on this place. Its picture is set to none.
- Concord YWCA (dropped): the 1905 building is described in the Register form as "nearly totally replaced" by additions of 1966 and about 1990.
- Calgary Zoo (dropped): a working zoo with no old building named; the video record itself notes none was shown.
- Seward Sanatorium, St. Francis Solanus School, Mount Tuscarora fire tower, First Methodist Fort Wayne and the St. Johnsbury octagon house went to later, each because a page that might settle it would not open (listed below).
- Deadwood Creek Covered Bridge was recorded as on the map; its lead was only the unsettled road closure of May 2026, which was not looked into.

Pages that failed: cityofseward.us (403), muddyrivernews.com (403), stfrancissolanus.com history page (404), parks.ny.gov Allegany master-plan appendix (404), fwhistorycenter.org (403), fwn-egen2.fortwayne.com (no connection), archipediavm.upress.virginia.edu (connection reset), fcps.net (403), fwphil.org (403), umedia.lib.umn.edu (403).

## Leads
Places you read about and could not finish. One row each.

| Place | Where | What is known | What is missing |
|---|---|---|---|

## Tips
- The article-photo lookup (`tools/photos.py`) matches an article to a place by one shared word in the title within 1 km, so an organisation's article (YWCA of Central Massachusetts) can hand a new place the picture of the organisation's other building. Check what the article's picture shows before keeping such a link and name.
- archipediavm.upress.virginia.edu, a mirror of SAH Archipedia, also resets the connection from the shell.
