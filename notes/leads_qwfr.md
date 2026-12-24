# leads_qwfr: Leads settled (Indiana, Iowa, Massachusetts, Kentucky, Alabama, New Jersey, New Mexico)
state: Alabama, Indiana, Iowa, Kentucky, Massachusetts, New Jersey, New Mexico
region: al, ia, in, ky, njn, nm, pv
date: 2026-12-24
places: 8
file: data_leads_qwfr.py

## What this batch is
A scheduled leads run: sixteen leads from `leadq.py next 16`, all settled or put back. Outcomes (tools/lead_vabs.py): 8 added, 2 on the map already (St. Paul's Lutheran, Albany; St. Vincent Villa, Fort Wayne), 0 gone, 0 dropped, 5 nosource (Anna T. Jeanes School, the Montgomery rail warehouse, Unadilla Waterworks, the Orrell House, the Beach Haven stone octagon barn), 1 later (Brown-Lord House, Wilmington NC), none left untouched. Added: the former First Presbyterian Church in South Bend (Register form and the West Washington association's page; they give 1888 and 1889), the old Des Moines Central Library now the World Food Prize Hall of Laureates (Wikipedia and the Foundation's tour leaflet), the Ludlow fire tower (Forest Fire Lookout Association page), Wilson's Station near Danville, Kentucky (Register form, 1997), the L&N freight depot at Athens, Alabama (Encyclopedia of Alabama and The Madison Record, 2021; its year is not known), the Byrd School in Selma (Icehouse district Register form and Abandoned Alabama, 2025), the Morton Street School in Newark (the school district's facilities database and a 2019 history blog) and the Rufina Vigil House, Casa de Flecha, in Socorro (Register form). Read with form.py, page.py, wiki_raw.py and web search result lists; no web fetch tool. Every pin was looked at on the aerial; the South Bend pin was moved off the street onto the corner building, and the Selma, Danville and Athens pins mark the site. NOT checked: the Hall of Laureates' hours (the Foundation's pages answered 202 to the shell; the hours are from an undated leaflet and say so), whether the Ludlow tower's road is open to the public, whether the Morton Street School still stands after the 2020 state aerial, the Athens depot's year and present use, and the Byrd School's present state beyond 2025. Pictures: 4 chosen, 4 none (Commons had nothing for Ludlow and Selma; none fit Athens and Newark).

## Leads
| Place | Where | What is known | What is missing |
|---|---|---|---|
| Six more Register houses of Socorro (Cooney, Cortesy, Eaton, Fitch, A. H. Hilton, 405 Park Street; and 303 Eaton Avenue) | Socorro, NM (Register 91000029 to 91000035) | Forms are on npgallery with text layers; Commons has street photographs of several (TDBurleigh) | Read each form; only the Rufina Vigil House was written up |
| Anna T. Jeanes School | 6925 Twin Beech Road, Fairhope, AL | School from 1913; four cinderblock rooms remain (Gulf Coast Media 2021) | When the standing rooms were built, to place them against the 1945 line |

## Tips
- worldfoodprize.org answers HTTP 202 (a bot check) to page.py for every page, but its PDFs under /documents/filelibrary/ read in full.
- leadq.py refuses nosource when the reason mentions a page answering 403, even if other sources were read; such a lead goes to "later".
- publish.sh may report another batch as newest when one merged while you worked: take a new batch time, copy the data file into the clone and run check.py --sources there.
