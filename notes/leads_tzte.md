# leads_tzte: Leads: Snowflake, Humboldt AZ, Frelighsburg, Portland ME, Perryville, Shelbyville
state: Arizona, Kentucky, Maine, Quebec
region: az, ky, mes, qc
date: 2026-12-08
places: 7
file: data_leads_tzte.py

## What this batch is
A scheduled leads-queue run: sixteen leads from `leadq.py next 16`, all settled or put back. Outcomes: 6 added (7 places: the Perryville lead held two houses, the H. P. Bottom House and the Crawford House), 0 onmap, 4 gone (First Presbyterian Church No. 3 in Seattle, razed early 1960s; the Bannister Federal Complex in Kansas City, demolished 2019; the Ada Odd Fellows Temple in Boise, 1953 and 1994; the Brooklyn Home for Destitute Children, 1937), 1 dropped (the Park Hotel in Chattanooga), 3 nosource (Sacred Heart convent in Fall River; the Elks lodge and the Holy Child Jesus academy in Cheyenne), 2 later (the Mobile YMCA; the Eagles aerie in Cheyenne), 0 not reached.

Places added: the James M. Flake House in Snowflake (Register form 1971 and a 2025 Deseret News article); the Woolsey ranch house ruins north of Humboldt, Arizona (Sharlot Hall Museum "Days Past" article and the Register record); the Moulin Freligh in Frelighsburg, Quebec (French Wikipedia, Grand Québec, the municipality's history page); the Cumberland County Courthouse in Portland, Maine (Wikipedia only); the H. P. Bottom House and the Crawford House at Perryville (Register forms, American Battlefield Trust, the state marker and HMdb, the preservation association's history page); Science Hill in Shelbyville, Kentucky (Wikipedia, Wakefield-Scearce Galleries' own site), chosen for the Shelbyville historic-district lead because the district's Register form holds only photograph sheets.

Pins: Register list points, Wikipedia and French Wikipedia coordinates, and the Crawford marker, all looked at on the aerial; the Bottom and Crawford pins were moved onto the houses. The Woolsey pin is `area`: no walls could be made out, and the site lies about 700 m east of Highway 69 in farm fields. Not checked: who owns the Bottom House (the federal land map draws the state historic site's edge right beside it, while it puts the Crawford House inside the site); the Woolsey site's owner (none found; view from the highway only); hours of Wakefield-Scearce Galleries (`hours='?'`, its visit pages answer 404); the Snowflake Heritage Foundation's walking-tour times; any interior.

Where I hesitated: the Flake House's year (form 1896, Deseret News 1895: both given, `conf='mixed'`). The Ada Odd Fellows Temple: Wikipedia says a low wall of its sandstone stands in front of a restaurant at Plaza 121; too thin for an entry, closed as gone. The Park Hotel: the 2020 Downtown Chattanooga district form counts it non-contributing because a 1981 aluminium and glass front hides all but its storefront; a 2024 condo article mentions a renovation but not the front, so it was dropped; the 1907 Elks Lodge next door at 123 E. 7th Street (Charles Bearden, contributing) is in that form and could be a place. The Bannister lead: the DOE page (May 2019) says only a few bricks remain; nothing said of the 1922 speedway. The Crawford House: an HMdb photograph of 2025 is captioned "the restored Crawford House"; the entry says so without claiming more.

## Leads

| Place | Where | What is known | What is missing |
|---|---|---|---|
| Elks Lodge (1907), 123 E. 7th Street | Chattanooga, Tennessee | Downtown Chattanooga Historic District form (2020): four-storey Neoclassical Revival lodge by Charles Bearden, contributing, at 7th and Walnut | Present use and access; a pin |

## Tips
- `form.py` found no Park Service record for the Chattanooga Park Hotel (80003821); the Downtown Chattanooga district form on tn.gov (2020-nr-listings) reads with `page.py` and describes each building.
- The Perryville Register forms read well; the Crawford House form (76000852) is photograph sheets only.
- `photo_find.py look` on five places runs past two minutes: start it in the background as PROMPTS.md says.
- alabamamosaic.org cannot be reached from the shell; mobilebaymag.com answers 403.
