# leads_qket: Leads settled: a Denver stock show arena, a Tuskegee church and a Baltimore glasshouse
state: Alabama, Colorado, Maryland
region: al, co, md
date: 2026-12-22
places: 3
file: data_leads_qket.py

## What this batch is
A scheduled leads run: sixteen leads from `tools/leadq.py next 16`. Outcomes (in `tools/lead_qket.py`): 3 added, 1 on the map, 3 gone, 1 dropped, 6 nosource, 2 later, 0 not reached.

Added: the 1909 Stadium Arena (National Amphitheater) of the National Western Stock Show, Denver (Historic Denver's site page and The Fence Post; the video's "1916" is the year of the Livestock Exchange's east wing, not the arena); Butler Chapel A.M.E. Zion Church, Tuskegee (the Register record and form read with `form.py`, Wikipedia, the U.S. Civil Rights Trail page); the Rawlings Conservatory in Druid Hill Park, Baltimore (Wikipedia, the conservatory's own visit page for hours, the city's page). Pins looked at on the aerial; two moved onto the buildings. Not checked: whether Stadium Arena can be entered now that the shows have left it; Butler Chapel's service times (no page of the church's own was found) and the year of the present building, which only Wikipedia gives (1957); red brick for all three (no picture looked at; Stadium Arena's brick walls are covered, Historic Denver says). Dates recorded for the arena (opened January 18, 1909) and the conservatory (opened August 26, 1888) in `built_jknc.py`; facts in `facts_tdyb.py`. No outside picture of Stadium Arena on Commons.

On the map already: the Queen Victoria Wing in St. John's is the semi-detached wing of the Old General Military Hospital (`old-military-hospital-stjohns`), whose entry names it.
Gone: Richard Borden Mill No. 1, Fall River (fire 1981); Nicollet Hotel, Minneapolis (demolished 1991); St. Leo's Church, Denver (torn down 1965).
Dropped: Thomas Mountain cabin (the row itself says it was left out on purpose).
Nosource: West Side High School, Newark (an operating 1925 school; nothing on the building worth an entry); St. Francis DeSales Church, Lexington NY (described, but the Register point is on a house and nothing ties OpenStreetMap's "Lexington Mission" to it); Godfrey Farmhouse, Cohoes; Old Brickyard Place, Port Gibson; Hebron Academy, Rankin County MS; Blue Mountain Sanatorium, Walla Walla (none of these four can be placed or said to stand).
Later: First Baptist Church, Wichita (the Wichita State SOAR item answered with a connection reset; gpsmycity 404); South Congregational Church, Concord NH (the 1885 county history on ldsgenealogy.com answered 403; no source says the present church is the 1860 one).

Where I hesitated: Stadium Arena's kind (`amuse`, as a fairground arena); the Rawlings Conservatory's kind (`inst`, as a park building); St. Francis DeSales, which a session with Street View could probably settle as the Route 42 church.

## Leads
Places you read about and could not finish. One row each; delete the example row. Leave the table header.

| Place | Where | What is known | What is missing |
|---|---|---|---|
| Richard Borden Mill No. 2 | Plymouth Avenue, Fall River, MA | 1889 granite mill, standing and in use by shops (Wikipedia, List of mills in Fall River) | A coordinate and a look on the aerial; a second source |

## Tips
- ldsgenealogy.com (old county histories) answers 403 to `page.py`.
- The Civil Rights Trail's attraction pages read in full with `page.py --all`; the matching filter alone missed most of the text.
- alabama.travel pages are drawn by script and come back empty.
