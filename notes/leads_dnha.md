# leads_dnha: Leads: Memorial Hall, Clarkdale, Colebrook, Cataloochee
state: Arizona, North Carolina, Pennsylvania
region: az, nc, pac, pae
date: 2026-12-12
places: 5
file: data_leads_dnha.py

## What this batch is
A scheduled leads run (December 12, 2026): sixteen leads from `leadq.py next 16`. Outcomes: 4 added (5 places, the Cataloochee lead giving two), 2 on the map already, 4 gone, 1 dropped, 4 nosource, 1 later, 0 not reached.

Added: Memorial Hall in Fairmount Park, Philadelphia (for the video lead "1876 World's Fair buildings": the only large Centennial Exposition building still standing; Wikipedia), the Clark Memorial Clubhouse in Clarkdale, Arizona (the 1982 Register nomination, read in full through its text layer, and Sedona.Biz notices of the historical society's tours in 2017 and 2019), the Colebrook Iron Master's House in Lebanon County, Pennsylvania (Wikipedia, the Park Service record and the HMdb page quoting the nomination), and Palmer Chapel and the Beech Grove School in Cataloochee (NPS place and history pages, Wikipedia's list of the park's structures). All pins were looked at on the aerial; Memorial Hall's Wikipedia point was on the lawn and was moved onto the hall. Red brick: none of the five has any; the two Cataloochee buildings were settled from Commons photographs (white clapboard), the others from sources naming granite, concrete block and stucco, and brownstone.

Not checked: Please Touch Museum hours (its own site answered 403; the access note quotes an Inquirer report of October 2025, and `hours='?'`); whether the Clarkdale clubhouse tours still run (the town's site answered 403); Cataloochee road conditions and seasonal closures; interiors of all five. The Beech Grove School's date differs between the NPS (1901) and Wikipedia's list (1907): both are given and the entry is `conf='mixed'`. Palmer Chapel's 1898 rests on Wikipedia's list alone.

Lead outcomes where I hesitated:
- Hot Springs Bathhouse (video): no bathhouse of that name on Bathhouse Row; closed nosource.
- Columbia Female College (video): closed onmap as Senior Hall, which Wikipedia says the Columbia Baptist Female College acquired in 1857.
- Phipps Institute building, Philadelphia: Penn's page gives only "built 1913"; nothing read says whether it stands. nosource.
- News-Pound Building, Chattanooga: removed from the Register in 1988 (historypointer); no record page or form; nosource rather than gone, because a delisting is not proof of demolition.
- Robert Frost Farm, South Shaftsbury ("The Gully"): dropped as a private altered house whose landmark status was withdrawn in 1986.
- Western North Carolina Sanatorium: later; NCpedia answered 403 and the state survey report 404.

## Leads
| Place | Where | What is known | What is missing |
|---|---|---|---|
| Robert Frost Stone House Museum | South Shaftsbury, VT | Wikipedia: 1769 stone house, Frost's home 1920-1929, restored and opened as a museum in 2002 by the Friends of Robert Frost, owned by Bennington College since 2017 | Not on the map: needs the museum's own hours page and a pin |
| Ohio House, Centennial Exposition | Fairmount Park, Philadelphia | Wikipedia (Centennial Exposition): one of three state houses from the 1876 fair still standing, at its original site | A page of its own and its present use |

## Tips
- The Please Touch Museum's site (pleasetouchmuseum.org) answers 403 to `page.py`, front page included.
- `photo_find.py new` takes more than two minutes even for five places; run it in the background from the start.
