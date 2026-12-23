# leads_edsm: Leads settled, December 23
state: Alberta, Arizona, North Carolina, Quebec, Saskatchewan
region: ab, az, nc, qc, sk
date: 2026-12-23
places: 7

## What this batch is
A scheduled leads session (`leadq.py next 16`). Of the sixteen leads handed out: 5 added (7 places), 3 onmap, 2 gone, 0 dropped, 3 nosource, 3 later, 0 not reached. Outcomes are in `tools/lead_edsm.py`.

Added: the Krenz-Kerley Trading Post in Tuba City (National Register record and form 98001040); the old federal post office and courthouse in Salisbury, NC, now the Rowan County Administration Building (Courthouses.co); St. Augustine's Roman Catholic Mission Church by the Shaftesbury Trail near Peace River, Alberta (the Municipal District of Peace's two pages, Tourisme Alberta, a 2012 visit write-up), inside the Peace River Correctional Centre's grounds and marked ask-first; the Auberge Grand-Mère in Shawinigan (Canadian Register 13260); and, from one Regina lead, the Canada Life Assurance Building, the Northern Crown Bank and the Regina Armoury (Canadian Register 1336, 1342, 9583).

Onmap: the Nevada Central turntable at Austin; the Popeville (Bellmont) Catalan forge (catalan-forge-brainardsville); the Bonavista lead (the James Ryan Tenement House is named in the Ryan Premises entry; the Joseph and Selena Templeman house is a private vernacular fisherman's house and was left out as an ordinary house).
Gone: the Jeffries Ford Covered Bridge (burned by an arsonist April 2, 2002, Wikipedia) and the 1935 Kiowa County administration building in Hobart (demolished 2011, Courthouses.co).
Nosource: the Central School (O'Quinn) fire tower in Angelina County, Texas (one line in the lookout association's table, no owner or story); the Muncie round barn (one line in Dale Travis's list, last seen 2002, no name); Spring Garden near Laurel, Delaware (the form places it only on the north side of Delaware Avenue Extended; no house could be told apart on the aerial).
Later: the Chickasaw Octagon House (SAH Archipedia reset the connection); Schoolhouse Peak Lookout (the park's cultural-resources page gave 504, npshistory.com reset); the Fratt-Link House (the Park Service record gave 504).

Not checked: present use and opening of the Krenz-Kerley Trading Post and the Auberge Grand-Mère; any interiors; the Salisbury county offices' hours. The Auberge Grand-Mère pin is the register point (area): a large L-shaped building with dormers just north of it by the river may be the inn, but was not confirmed. The Regina Armoury pin was moved from the address point in a parking lot onto the large drill-hall building beside it, judged from the aerial alone.

## Leads
| Place | Where | What is known | What is missing |
|---|---|---|---|

## Tips
- Hesitations. Salisbury: Courthouses.co gives the architect as "James K. Knox, of Washington, DC"; that was not copied into `arch` (it reads like a garbled name and no second source was opened), only into `archw`. Salisbury's picture is a street view (Downtown Salisbury 11.jpg) in which the building is on the left; a closer one would be better. St. Augustine's: the church's year differs between sources (1896 the municipal district, 1894 a 2012 blog), so `conf='mixed'`. Fratt-Link House: an ordinary-size private house with no street number; whether it belongs at all is for a person to decide.
- `leadq.py done ... dropped` refuses a reason that mentions a page that failed, even when the failure is not the reason; write `later` honestly then.
- historicplaces.ca id 11611 (St. Augustine's) serves an empty shell page; the Municipal District of Peace's PDF on the Shaftesbury and Bricks Hill sites reads in full with `page.py`.
