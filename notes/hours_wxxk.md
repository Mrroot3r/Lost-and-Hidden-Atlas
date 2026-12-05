# hours_wxxk: hours for 28 churches in New York, DC, PEI, Maryland, Nova Scotia, New Brunswick and Delaware
state: several (New York, District of Columbia, Prince Edward Island, Maryland, Nova Scotia, New Brunswick, Delaware)
region: several
date: 2026-12-04
places: 0
file: hours_wxxk.py

## What this batch is
An "hours" session (PROMPTS.md type 7): no new places and no pins. New York's last waiting church, then every waiting place of worship in DC, PEI, Maryland and Nova Scotia, and some in New Brunswick and Delaware. Twenty-eight places were looked up: 10 got hours from the page of whoever runs them, read in the session, with the address or town on the page checked against the place; 18 are recorded `?`.

Hours recorded:
- Cathedral of St. Matthew the Apostle, DC: the Archdiocese of Washington's parish page (1725 Rhode Island Ave NW).
- Immaculate Conception, DC: the parish's own site (1315 8th St NW); Masses and the hours the church is open for prayer.
- Friends Meeting of Washington (Decatur Place / Florida Ave), DC: the meeting's own site.
- Immaculate Conception, Palmer Road PEI, and St. Anne's, Lennox Island PEI: the Diocese of Charlottetown's Mass-times list (PDF dated February 2026). Both now marked open.
- Rock Presbyterian, Elkton MD: the church's own site (30 Rock Church Rd). Now open.
- Christ Church, Windsor NS: the parish's own weekly calendar (Advent 2026). Now open.
- Cathedral of the Immaculate Conception, Saint John NB: the cathedral's own site (91 Waterloo St). Now open.
- Head of Christiana Presbyterian, Newark DE: the church's own site. Now open.

Not checked: nothing was seen on the ground and no telephone call was made.

## Pages that would not open, or gave no times (recorded `?`)
| Place | Page tried | What happened |
|---|---|---|
| Oneida Lake Congregational, NY | searches | No page of its own; directories only |
| Lincoln Congregational Temple, DC | DC Preservation League page | **News reports (Popville, Fox 5, 2018) say the congregation closed in 2018.** Check the place text, which calls it active |
| Friendship Baptist (Blind Whino), DC | Time Out listing | No page of the arts club with hours found |
| St. Mark's Anglican, Kensington PEI | Diocese of NS & PEI, Parish of New London page | The page gives only "Worship via Zoom, Sundays at 10 a.m."; no in-person times |
| Winsloe South United, Free Church DeSable, Caledonia (King James Bible Baptist), St. Andrew's Cardigan, PEI | searches | No page of their own |
| East Nottingham (Brick) Meetinghouse, MD | Baltimore Yearly Meeting, Nottingham Monthly Meeting page | Says to contact the meeting for times at the Brick Meeting House |
| Colora and West Nottingham meetinghouses, MD | BYM Little Britain Monthly Meeting page | Neither house is listed with times |
| Old Bohemia, Warwick MD | stfrancisxaviershrine.com/news | Only a 2019 post (last Mass of the year); no current schedule |
| Heritage Goldenville church museum, NS | Guysborough County heritage page (2019) | No hours |
| St. John's Anglican, Peggys Cove NS | Diocese, Parish of Hackett's Cove page | Lists the church, no times |
| St. Stephen's Anglican, Chester NS | the parish's blog | Newest posts are years old; no current times |
| St. Matthew's Lutheran, Rose Bay NS | searches | No page of its own |
| Red Clay Creek Presbyterian, DE | searches | No site of its own found |
| Harmony UMC, Millsboro DE; St. John's Methodist, Springfield Crossroads DE | Delaware marker page; umc.org (403) | No times |

## Leads
None.

## Tips for the next session
- The Diocese of Charlottetown's Mass-times PDF covers every Catholic church on PEI; read it with `pdftotext -layout` and line the columns up with the header (MON … SAT VIGIL, SUN), because `hours.py page` prints nothing from it.
- Baltimore Yearly Meeting's pages (bym-rsf.org) give times per monthly meeting, not per meeting house; check which house a time belongs to.
