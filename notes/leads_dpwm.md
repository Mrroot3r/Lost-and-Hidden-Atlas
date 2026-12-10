# leads_dpwm: Leads settled: a Newark movie palace, a Delaware fire control tower, a Hartford seminary and more
state: Connecticut, Delaware, Idaho, Indiana, Kentucky, New Jersey
region: cthv, de, id, in, ky, njn
date: 2026-12-10
places: 6
file: data_leads_dpwm.py

## What this batch is
A scheduled leads run: 16 leads from `leadq.py next 16`. Outcomes: 6 added, 1 on the map already, 3 gone, 2 dropped, 3 nosource, 1 later, 0 not reached. Added: the Newark Paramount Theatre (Wikipedia, Cinema Treasures, Jersey Digs); the Big Stone Beach fire control tower of Fort Saulsbury, Delaware (state marker page KC-115, Wikipedia; the pin is the road junction where the marker stands, prec area, the tower itself not picked out on the aerial, and who owns its ground was not checked); Le Mans and Holy Cross Halls at Saint Mary's College, Notre Dame (Wikipedia and the college's own catalogue disagree on the halls' dates, 1903/1906 and 1923/1926, both given, conf mixed; grounds marked public because the college's visit page welcomes pets in its outdoor spaces, but no visitor parking was found); the former La Salette seminary at 85 New Park Avenue, Hartford (Historic Buildings of Connecticut, La Salette Cheshire, a 2026 CBRE sale listing read with the web fetch tool after page.py got 403); the Hotel Paris, Paris, Idaho (Register record and form; the 1982 form says apartments, Wikipedia says still a hotel, no page of the hotel's own found, conf mixed, acc view); the Warehouse District and Southern Railway depot, Danville, Kentucky (Register record and form 86000634, Advocate-Messenger 2017). Red brick for the La Salette seminary and the Danville warehouse comes from the Commons pictures chosen for them; the Hotel Paris from its form. Hours: none of the six is open at set times. Not checked on the ground: everything.

Closed without a place: Chadbourne Hall, Madison (gone, demolished 1957, replaced by a new dorm); Durgin silver factories, Concord NH (gone, both demolished, no year found); Sunnyside Sanatorium, Indianapolis (gone, 1977, Asylum Projects); Broadway Market, Buffalo (dropped: the present market hall is of 1954-56); Schunk Lodge, Wyoming (dropped: private permit cabins, location withheld by the Register); Richard Borden Mill No. 2, Fall River (nosource: only the Wikipedia mill-list row); Temple B'nai Israel, Kalamazoo (nosource: cannot tell which building the video meant); Pleasant Grove Cemetery, Camden Point (nosource: still no position); Central State Hospital, Indianapolis (onmap: central-state-hospital-in, the main building itself is gone). Arthur Hill High School, Saginaw, is back in the queue (later): sites.rootsweb.com answered 403.

Hesitations: the Big Stone Beach tower is added on two sources and an area pin, because the marker page places it at a public road junction; the fort's batteries are left out (private, no access). Saint Mary's is `public` on private college land on the strength of the visit page only. Danville's Register record names "Coger, George" as architect while the form says builder unknown (George Coger looks like the warehouse owner Cogar), so no architect was recorded.

Pages that failed: sites.rootsweb.com (403), dana.njit.edu (connection refused), archon.library.wmich.edu (refused), d.lib.msu.edu and mmm.lib.msu.edu (429), digital.bentley.umich.edu (403), cbre.com (403 to page.py, read with the web fetch tool), scholarworks.indianapolis.iu.edu (script wall).

## Leads
Places you read about and could not finish. One row each.

| Place | Where | What is known | What is missing |
|---|---|---|---|
| Church of Our Lady of Loretto | Saint Mary's College, Notre Dame, IN | The college catalogue places it west of Bertrand Hall | Its date, a source on the building, visiting or Mass times |

## Tips
- `facts.py set ... floors` takes a whole number only; a source's "4.5-story" cannot be kept.
- `leadq.py done ... gone --lost` needs a year; when a source says demolished with no date, leave `--lost` off.
- `photo_find.py look` did not write a contact sheet for a place whose only candidates were one Flickr picture uploaded twice (Danville): the JSON in research/ still names it, and the thumbnail can be fetched from its `src` to look at.
