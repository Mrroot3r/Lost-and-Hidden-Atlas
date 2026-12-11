# leads_zgce: Leads: eight places from Kansas City to Saranac Lake
state: Connecticut, Kansas, Kentucky, Minnesota, Mississippi, Missouri, New York
region: adk, ctsw, kcmo, ks, ky, midh, mn, ms
date: 2026-12-11
places: 8
file: data_leads_zgce.py

## What this batch is
A scheduled leads run: sixteen leads handed out by `leadq.py next 16`. Fifteen were settled: 8 added, 1 already on the map, 4 gone, 2 with no usable source; 0 later; 1 not done (below). Added: the Switzer School buildings in Kansas City (National Register record and Missouri's copy of the form), Bethany Place in Topeka (what is left of the College of the Sisters of Bethany: Wikipedia and the Episcopal diocese's 2021 article), Temple Adath Israel in Cleveland, Mississippi (Wikipedia and the Register record; the scanned form has no readable text), Paul Smith's power company complex in Saranac Lake (Wikipedia, the Register record, Historic Saranac Lake LocalWiki), Yale's Hall of Graduate Studies (Wikipedia), the Hopewell Junction depot (the Town of East Fishkill's 2001 survey and Destination Dutchess), the Eastern State Hospital Cemetery in Lexington (Wikipedia, the Kentucky Archaeological Survey, WEKU, Kentucky Historic Institutions; the position comes from OpenStreetMap), and the Cushing Hotel, now the Afton House Inn (Wikipedia and the inn's own pages). Pages were read with page.py, wiki_raw.py and form.py; Bhamwiki and the Elgin listing page were read with the web fetch tool. **Not checked:** red brick for all eight (all '?'); hours for the Hopewell depot museum (its own site answered 503) and the Afton House Inn (its site lists events, not regular hours); whether the Eastern State cemetery is open to walk in (it is marked view and ask); which buildings on the Bethany Place grounds are the two of 1875 (that pin marks the area); whether Adath Israel still holds services; and the present use of the Saranac Lake office building. The Saranac Lake pin was moved about 60 m from the address point onto the buildings on the Lake Flower dam. The Adath Israel pin is under trees on the satellite picture and is set to site. Pictures: Switzer, Yale and Hopewell got one from Commons; Bethany got none (an 1880s engraving only); Adath Israel, Paul Smith's and Cushing show their Wikipedia picture; the cemetery had nothing on Commons.

Outcomes: Lc9a071a6c3 (McQuillan homestead and Appanoose church) onmap: both are already on the map (`mcquillan-farmstead-willow-springs-ks`, `appanoose-church-of-the-brethren-ks`); the tool takes one id. Gone: Hotel Nadeau (1932), the Molton Hotel (1979), the 1952 Continental National Bank tower in Fort Worth (imploded 2006), and the 1909 Boston Opera House (1958). Nosource: the Kings County Wheelmen clubhouse (stands "unrecognizable" on Bedford Avenue, with no street number in either article) and the Elgin Turners hall (only a listing page: 112 Villa Street, early 1870s).

Where I hesitated: **Boston Opera House**. The video record could not tell whether it meant the 1909 house or the present one. The video lists it with the lost Huntington Avenue buildings, so I closed it as gone. The present Boston Opera House on Washington Street is not on the Atlas and could be its own lead. **Continental National Bank**: I read the video's "new" Continental National Bank as the 1952 tower. The separate Continental Bank and Trust lead was not touched. **Cushing Hotel lead**: it also named the 1856 Bolles and 1864 Gilbert houses, which are private houses and were not added. **Hopewell depot**: a Commons caption says the depot once stood a little way off, but the 2001 survey says it is on its original site; the entry follows the survey.

Not done: **L6b73c84340, the O'Keefe Ranch update**. It asks to change another batch's entry (`okeefe-ranch` in `data_bc_ftpi.py`), and a leads pull request may only carry its own files, so it stays in the queue for a session that may edit that file.

## Leads
| Place | Where | What is known | What is missing |
|---|---|---|---|
| Boston Opera House (the present one, former B. F. Keith Memorial Theatre) | Washington Street, Boston, MA | Not on the Atlas; the 1909 Huntington Avenue house is gone | Any source opened; not researched in this run |
| Elgin Turners hall | 112 Villa Street, Elgin, IL | A place-listing page: a private club in a building of the early 1870s, with Friday public dining | A local history source for the building |

## Tips
- `leadq.py done ... onmap` takes one place id. A lead that names two places already on the map can only point at one; give the other in the note.
- A lead that asks to correct an existing entry (the O'Keefe Ranch update) cannot be done by a leads run, which may only change its own files. Such leads might be better parked for a pins or maintenance session.
- `photo_find.py look` on five places runs longer than two minutes; start it in the background as PROMPTS.md says.
