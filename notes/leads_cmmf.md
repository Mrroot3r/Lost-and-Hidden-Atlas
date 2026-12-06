# leads_cmmf: Leads settled, December 6
state: California, District of Columbia, Maine, Massachusetts, Missouri, Montana, Wisconsin
region: bos, ca, dc, kcmo, mes, mt, south, wi
date: 2026-12-06
places: 9
file: data_leads_cmmf.py

## What this batch is
A scheduled leads session took twelve leads from the queue (tools/leadq.py next 12) and settled all twelve: 8 added (nine places, since the Augusta lead held two buildings: the F. M. Mack General Store and Quinn's Garage), 1 onmap, 1 gone, 1 dropped, 1 nosource, 0 later. Added: the Duncanson–Cranch and Edward Simon Lewis houses in Southwest Washington (Register record and both 1973 forms, tools/form.py), the Marston Building in San Diego's Gaslamp Quarter (HMdb marker, San Diego History Center, the city's archive, PCAD, a 2021 blog), the St. James Hotel (Franklin Square House) in Boston's South End (SAH Archipedia through the web fetch tool, When and Where in Boston, POAH), the Bank Street Armory in Fall River (Fall River Historical Society, the Herald News, the downtown district's Register form), the Anderson Electric Car Company Building in Kansas City (the Missouri SHPO's copy of the 2022 form, Flatland), the Mack store and Quinn's Garage in Augusta, Montana (Historic Montana's sign texts from the nominations, Montana Historic Landscape), the Malaga Island Memorial in Pineland Cemetery, New Gloucester (Pineland Farms, Bangor Daily News, Maine Public), and Washington High School in Milwaukee (Wisconsin Historical Society inventory, Urban Milwaukee). Every pin is a geocoded address or an OpenStreetMap point, looked at on the aerial. Not checked: anything on the ground; hours of the F. M. Mack antique store (its own page is on Facebook); whether the Anderson building's loft conversion has happened; the present state of the armory's sale.

Hesitations. Marston Building: the San Diego History Center says built 1881 by Stewart Brothers and PCAD says constructed 1882 (PCAD's header also tags it "demolished" while its own 2013 photo and the city's caption show it standing), and the store left in 1896 (marker) or 1898 (city): both versions given, conf mixed, and the pin marks the site because the aerial cannot pick out its roof. Duncanson–Cranch House: Wikipedia's infobox gives the architect as Francis Allen; the Register record and form give William Lovering, which is the one recorded. The two DC houses are one entry because they were one lead and stand a few doors apart; their brick was answered red from recent Commons photographs (the 1973 forms called them painted). Anderson Electric: its only Commons picture is filed under the ABC Storage warehouse next door, but shows the Anderson building's white terra cotta front beside it. Fowler's Ruts was dropped because the form describes a fenced private pasture and no page read says it can be visited or seen from the road; the Kansas Historical Society's "140 acres preserved ... publicly accessible" sentence belongs to the other Ford County listing, the Santa Fe Trail Remains west of Dodge City, already on the map. Payson Memorial Church is the Second Parish church at Congress and Pearl Streets, demolished in March 1965 (Portland Public Library photo record). Muncie's Washington School could not be tied to any building.

## Leads
| Place | Where | What is known | What is missing |
|---|---|---|---|

## Tips
- Missouri's moved forms: page.py on an old mostateparks.com address answers 404, but `form.py mo "<part of the name>"` found the 2022 form at its new address at once.
- The Kansas Historical Society's register search page links every nomination PDF; the cached page in research/pages/ holds the links (search it for "nominationsNRDB").
