# leads_pecm: Leads: Wyoming truss bridges, Acadian churches, a Paris mill and two old town centres
state: Arkansas, California, New Brunswick, New Jersey, Ontario, Wyoming
region: ar, ca, nb, njc, on, wy
date: 2026-12-22
places: 9
file: data_leads_pecm.py

## What this batch is
A scheduled leads run (December 22, 2026) handed sixteen leads by `leadq.py next 16`. Outcomes: 6 added (9 places), 2 on the map already, 1 gone, 1 dropped, 3 nosource, 3 later, 0 not reached. Added: San Diego State College's 1931 quadrangle and Hepner Hall (Register form 97000924, Wikipedia); the Pick and Butler truss bridges over the North Platte in Carbon County, Wyoming (one lead, two places: `dmj-pick-bridge-saratoga` and `dml-butler-bridge-encampment`; the outcome file names the first); the Paris, Arkansas courthouse square as a town entry (Register form 09000314); Middletown Village on the Kings Highway, New Jersey, as a town entry (Wikipedia's village and Christ Church articles only: the 1974 form reads as photographs); the Penman Textile Mill at Paris, Ontario (Parks Canada's page); and from one New Brunswick lead three places, the Caraquet Convent ruins, Église Saint-Isidore and Église Sainte-Rose-de-Lima (Canadian Register pages 7946, 2494, 2322; the outcome file names the convent). Sources were read with `form.py`, `wiki_raw.py` and `page.py`; web search only to find pages. Not checked: service times of the churches, parking everywhere but San Diego State, whether the bridges still carry traffic (both look intact on the aerial), Middletown's individual houses and their years, the Paris square's present shops. Red brick is `?` for Paris, Middletown and the Penman mill (sources say brick or name no material, and no picture settled the colour). Pins moved: Pick Bridge (the Register point was 640 m west of the river, moved to the bridge OpenStreetMap maps), Butler Bridge (60 m onto the truss), Saint-Isidore (address point on the road, moved onto the church). The Caraquet Convent pin is placed by the parish church; a 2025 Commons aerial photograph 19 m from it shows the roofless walls.

Where I hesitated: the Butler Bridge's year (the form gives the 1930 contract; Wikipedia says 1920; kept as mixed). The video lead "Lincoln School" in Walla Walla was closed as gone (the 1888 school of that name was torn down in 1927), though the narrator may have meant the 1928 Paine School on the same site, which a later session could write up with a current source. Sarah Heinz House in Pittsburgh was closed nosource: no source read says whether the 1914 building still stands, though the association that runs it is still at One Heinz Street. East Baptist Church and Ingalls School in Lynn were closed nosource: neither source says the buildings in question are old ones.

Pages that failed: brooklyneagle.com (403, Manufacturers National Bank), the Worcester diocese's and parishes' ecatholic.com news pages (403, St. Anne's), siouxcityhistory.org (429, Union Depot), wwps.org (403), the MHC's Lynn town report (404), sarahheinzhouse.org/about (404).

## Leads
Places you read about and could not finish. One row each.

| Place | Where | What is known | What is missing |
|---|---|---|---|
| Paine School (1928), now Lincoln High School? | Walla Walla, WA, S. Fourth Street | Washington Trust for Historic Preservation, Historic Schools Status Report (2002): built 1928 on the site of the 1888 Paine/Lincoln School; an alternative high school in 2002 | Its present name and use (wwps.org answered 403), a picture |

## Tips
- `leadq.py done ... added` takes one place id; when one lead yields several places, name the others in the note.
- `photo_find.py new` and `look` take four to five minutes for three places without a Commons login: run them in the background and wait.
- Saint-Isidore and Sainte-Rose-de-Lima have no Commons pictures under their own names; the name search returns French and Caribbean churches of the same dedication.
