# alb_spots_qhdw: Albany: the owner's desk-scouted spots, West Hill and Sheridan Hollow
state: New York
region: alb
date: 2026-12-05
places: 7
file: data_alb_spots_qhdw.py

## What this batch is
Twelve spots the owner marked from his desk on December 5, 2026 ("Spot many" pins on buildings drawn on an old topographic
map that still show on today's map), round West Hill, Arbor Hill and Sheridan Hollow in Albany. Each spot was matched to
an address and read about; seven became places: St. Casimir's Church Complex (from its National Register form, 100001964,
read as text), the Washington Avenue Armory (Wikipedia, the Clio, the state military museum, the venue's site), St. John's
Evangelical Lutheran on Central Avenue and the former Our Lady of Angels church (the findingyourpast blog's parish
histories; a Commons photograph for OLA's red brick), former Public School No. 9 (Hoxsie's 1922 school list), and two
churches in the Clinton Avenue Historic District (the nomination as Living Places prints it, and Wikipedia). Most of the
sites were read through the web fetch tool, because the shell could not reach them. Every pin was looked at on the
leaf-off aerial and sits on the building. Build dates recorded for St. Casimir's and Our Lady of Angels (built_pvyf.py).
Not checked: anything on the ground, interiors, service hours for the working churches, present use of the old Our Lady
of Angels church (map data names Blessed Hope Worship Center), the date of St. John's present building (1859 or 1885),
that the church at 513 Clinton Avenue is the 1888 Hope Baptist the nomination describes (taken from its position), and
the colour of the armory's brick. The smoke test could not run here: no Playwright browser is installed in this workspace.

## Leads
Places you read about and could not finish. One row each.

| Place | Where | What is known | What is missing |
|---|---|---|---|
| Albany Public School No. 22 (gone?) | Albany, NY, 292 Second Street (42.66400, -73.76360) | Built 1874, architect Frederick W. Brown, an eight-room school for West Hill (Historic Albany Foundation's 2011 endangered list via New York Almanack; Times Union real estate blog); Hoxsie 2013 calls it "another decaying hulk". OpenStreetMap tags it demolished, and the leaf-off aerial shows an empty lot with rubble at the spot | A source for when it came down; then add it as gone |
| Grace and Holy Innocents Episcopal Church | Albany, NY, 498 Clinton Avenue (42.66381, -73.76756) | Clinton Avenue HD nomination: "an unobtrusive brick building constructed in 1951". Now St. Francis Mission (Episcopal) and Loaves and Fishes | A picture to settle its style; a 1951 modern building is not wanted |
| Building at 340 First Street | Albany, NY (42.66386, -73.76506) | Large flat-roofed building; an Albany United Methodist Society food pantry; OpenStreetMap names "Patricia Club of St. Patrick's Church" | What it was built as, and when |
| Building at 5 Lexington Avenue | Albany, NY (42.66376, -73.76317) | Owner's spot by the School 22 lot; looks like a row house on the aerial | Anything about it; may be dropped |

Dropped: the owner's spot at 400 to 410 Sheridan Avenue is Sheridan Preparatory Academy, built about 2005 on the site of
the demolished Our Lady of Angels school.

## Tips
- evangelist.org, landmarkconsulting.net, museum.dmna.ny.gov, theclio.com and hoxsie.org cannot be reached from the shell (page.py, curl); the web fetch tool reads them.
- form.py has no route for New York's own copies of Register forms: the Clinton Avenue HD and Washington Avenue Armory forms are not in the Park Service's digitized set, and Living Places prints the Clinton Avenue nomination's text.
- Washington Avenue Corridor HD (100004669) stops at about 142 Central Avenue, so it does not cover 160 or 183-193 Central.
