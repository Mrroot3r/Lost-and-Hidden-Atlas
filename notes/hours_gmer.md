# hours_gmer: hours for 24 places that take visitors (the last three churches, then hotels and others)
state: several (South Dakota, Nevada, Indiana, Arkansas, Colorado, California, Newfoundland and Labrador, and others)
region: several
date: 2026-12-01
places: 0
file: hours_gmer.py

## What this batch is
An "hours" session (PROMPTS.md type 7): no new places and no pins. `tools/hours.py` showed only three churches waiting anywhere, all in South Dakota; none has a page of its own, so all three are `?`. The session then took the other places that take visitors. What is left is almost all working hotels, restaurants, shops and post offices. Twenty-four were looked up: nine got hours from the page of whoever runs them, read in the session; fifteen are recorded `?`.

Hours recorded (address or town on each page checked against the place):
- Marcus P. Beebe Memorial Library, Ipswich SD: the library's own site (hosted at mpb.mileupmarketing.com), 120 Main Street.
- Minden Flour Milling Company: Minden Mill Distilling's own site, 1601 Water St, "tour our historic mill and creamery". Its hours are not labelled tasting room hours.
- Indianapolis Union Station: Amtrak's Great American Stations page, 350 South Illinois Street. The waiting room hours change from day to day round the trains, so the row only gives the pattern.
- Crescent Hotel, Eureka Springs: the hotel's FAQ says its dining is "all open to the public". No clock times given.
- Hotel Colorado, Glenwood Springs: the hotel's amenities page. No clock times except happy hour.
- Glynmill Inn, Corner Brook: Steele Hotels' dining page, 1B Cobb Lane.
- The Broadmoor: the resort's FAQ. Restaurants and shops take visitors who are not staying; tours are for overnight guests only.
- Biltmore Los Angeles: the hotel's Rendezvous Court page. It gives afternoon tea as "2:00am - 5:00am" on Saturdays, which is plainly a typo for p.m., so the row says "2 to 5".

## Not found (recorded `?`)
- Churches: St. Peter's Catholic, Jefferson SD (the diocese puts it in the Pastorate of the Holy Angels, but no page gives Mass times); St. Paul Lutheran, Union County SD; Pleasant Hill Chapel (United Brethren), Spink SD. None has a page of its own, only aggregators.
- Post offices in Hinsdale NH and Fort Worth: the USPS locator pages came back generic, with no name or address, so the hours could not be tied to these buildings.
- Book Tower, Detroit: the dining page lists no hours.
- Paris Depot, Paris KY (Trackside restaurant): only OpenTable listings. The city's attractions page redirects to pariskytourism.com.
- Machias Railroad Station: the town page says the chamber is at the old station but gives no hours.
- Old Engine Company No. 6, DC: Sixth Engine restaurant had only aggregator listings, and 438 Massachusetts Ave NW is listed for sale on LoopNet. **It may have closed; someone should look.**
- Lyric Theatre, Birmingham AL; Fort Shaw MT; Montgomery Union Station visitor center: no page of the operator found.
- Hale Bathhouse (Hotel Hale): the NPS page says "open to public: no" and points to hotelhale.com, which this session could not open.
- Mountain View Hotel, Centennial WY: its site gives only phone numbers.
- Jefferson Hotel, Richmond: only the Historic Hotels of America page, which gives no hours.
- Patterson Hotel, Bismarck (Peacock Alley): peacock-alley.com could not be opened.

## Tips for the next session
- Not recorded, so still waiting: Banff Springs Hotel. Its own events pages list hotel history tours on single dates only (meeting place: Adventure Centre at the Gatehouse Rotunda); the weekly resort guide PDF may give a recurring schedule.
- The shell's network reaches almost none of these sites, so read pages with the web fetch tool.
- Most of what is left is chain hotels whose brand pages give no lobby hours. A dining or FAQ page is the likeliest place to find times.
