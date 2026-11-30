# hours_zfrs: hours for 23 places, the last two waiting churches and then museums and other places that take visitors
state: several (Mississippi, Washington, Alabama, British Columbia, Ontario, Quebec, Arkansas, Maine, Oregon, Alberta, New Mexico, North Carolina)
region: several
date: 2026-11-30
places: 0
file: hours_zfrs.py

## What this batch is
An "hours" session (PROMPTS.md type 7): no new places and no pins. Only two churches were left waiting anywhere (both in Vicksburg, Mississippi); after them the session took museums, house museums, libraries and other places that take visitors, from `tools/hours.py list` with no kind. Twenty-three were looked up: fourteen got hours from the page of whoever runs them, read in the session; nine are recorded `?`.

Hours recorded (address or town on each page checked against the place):
- Duff Green Mansion, Vicksburg: its own tours page (mansion tour about 9 a.m. after the guest breakfast; others by appointment).
- Ritzville Carnegie Library: the Ritzville library district's own site (302 W. Main Ave. on the page).
- Union Springs Public Library: its page on the Alabama Public Library Service host (103 Prairie Street North on the page; the page's heading wrongly says "Arab Public Library", a template leftover).
- North Pacific Cannery, Port Edward: its own hours page (closed for the winter, reopens May 1).
- Britannia Shipyards, Richmond: Steveston Heritage Sites' plan-your-visit page (winter Friday to Sunday, spring and summer daily).
- Elkhorn Tavern, Pea Ridge: the park's basic-information page gives grounds and visitor-center hours only. Not marked open: the page does not say the tavern's inside can be visited.
- Citadelle of Quebec: its own hours page (guided tour only).
- Village historique de Val-Jalbert: its own hours and prices page (2026 season; outdoor visit only October to May).
- Quigley's Castle, Eureka Springs: its own hours page, which is old (copyright 2011) and says both "March through October" and "April 1 thru October 31"; both are in the row.
- Whitehern, Hamilton: the City of Hamilton's page (41 Jackson St. W.).
- Chapman-Hall House, Damariscotta: Lincoln County Historical Association's page (270 Main St.; season Memorial Day to Indigenous Peoples Day).
- Historic Butteville Store: butteville.org's store page.
- Grist Mill at Keremeos: the mill's own site (2691 Upper Bench Rd.; May to September).
- Jasper Park Information Centre: Parks Canada's Jasper hours page (500 Connaught Drive).

## Not found (recorded `?`)
- Yokena Presbyterian Church, Vicksburg: no site of its own; the EPC's 2025 pastor-search form (7125 Russum Westside Road) gives no worship times. The congregation was seeking a pastor.
- Bethel AME Church, Vicksburg: no site of its own found in two searches.
- Magnolia Hotel, Biloxi: the Coastal Mississippi Mardi Gras Museum's own site gives its address as 792-A Howard Avenue, not the Magnolia Hotel; the museum looks to have moved out. Someone should check what the building is now and whether `acc='open'` still stands.
- McRaven House, Vicksburg: mcraven.com is drawn by script and gave no text, even in a browser.
- Eufaula Carnegie Library, Alabama: its page on the APLS host gives neither address nor hours.
- Woodchester Villa, Bracebridge: the town's page says visits are arranged by email with Economic Development staff; no set hours.
- Hyman & Sons store, Forillon: Parks Canada's hours page shows it closed for the season with no dates.
- Mabel Dodge Luhan House, Taos: its site says "call ahead for visiting hours"; closed during retreats.
- Ayr Mount, Hillsborough: the foundation's site is drawn by script and gave no hours.

## Pages that would not open
- The shell could not reach many small library and museum sites (neillsvillelibrary.org, barronpubliclibrary.org, trinidadlibrary.org, libraries.ne.gov, moulinlegare.com, ayrmount.com, nbrailwaymuseum.com, seigneuriedesaulnaies.qc.ca), and several answered 403 (bayfieldlibrary.org, cityofpalestinetx.com, libwww.freelibrary.org, colonialwilliamsburg.org, lincolncountyhistory.org, stonemillvt.com). Some of these opened through the web fetch tool (Whitehern, Chapman-Hall), others not.
- Delaware State Museum (Old Presbyterian Church), Dover: the Division's "Visit our museums" page is from 2022 and does not mention this building; left waiting, not recorded.

## Tips for the next session
- Almost no churches wait now (0 in every state). What is left is mostly post offices, hotels, theatres and libraries. USPS pages give the tools nothing; the hotels have no hours that mean much.
- Stone Mill, Middlebury: its page gives market and restaurant hours but does not say the building itself is open to visitors; left waiting.
- Sexsmith Blacksmith Shop: the museum society's page gives hours (May 15 to September 1, 10 to 5) but does not tie them to the shop; left waiting.
