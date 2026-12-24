# leads_vdtm: Leads settled: a mill fed by a tunnel, Willa Cather's opera house, an eight-sided barn and a church in the Bering Sea
state: Alaska, Minnesota, Nebraska, Oregon
region: ak, mn, ne, or
date: 2026-12-24
places: 4
file: data_leads_vdtm.py

## What this batch is
A scheduled leads run: sixteen leads handed out by `leadq.py next 16`. Fourteen settled: 4 added, 1 onmap, 1 gone, 1 dropped, 5 nosource, 2 later; 2 not reached (Old Ebenezer Church, Latta SC; the LiDAR walled farm site msf4 in Monroe State Forest, MA). Added: Tunnel Mill near Spring Valley, Minnesota (Register form 75000978 and the mill's own 2015 history page); the Red Cloud Opera House, Nebraska (Register record 82004925, the Willa Cather Archive's 2003 report, Hear Nebraska, an NPS article); the Imbrie Farm octagonal barn and house, Hillsboro, Oregon (Wikipedia and McMenamins' page); Sts. Peter and Paul Church, St. Paul Island, Alaska (the Russian Orthodox multiple-property Register form 80000744; the map bounds now reach the Pribilofs). Not checked: opening hours for the opera house and the roadhouse (`hours='?'`; willacather.org answered 403, the McMenamins hours were not read), service times at St. Paul, the brick of the Imbrie buildings. The Tunnel Mill pin is `area` (which roof is the mill could not be told under the trees). The Imbrie pin is on a many-sided roof judged to be the barn from its shape only. Dates disagree at Tunnel Mill (form: completed 1871, tunnel about 600 ft and most of a year; 2015 history: begun 1869, two years, 640 ft), so the entry is `conf='mixed'` and gives both.

Hesitations: Fire Station No. 6, Albany, closed as nosource rather than added, because the one source read (a 2011 blog post on its roof collapse) says nothing of the building since. Joshua's Meadows, Bel Air, closed as nosource: the 1982 form is rich, but nothing later says it stands or can be seen, and the house could not be picked out on the aerial in the development. Old Gurley Town Hall closed as onmap because the Gurley Historic District entry already describes it at length 54 m away. Tracy Pratt Office dropped as too altered and slight; Lowe Mill covers the village. Los Pinos Lookout and McCosh Grist Mill went back as later: history read, but access could not be (Forest Service pages 403; SAH Archipedia connection reset). WebSearch was rate limited (HTTP 429) for much of the run.

## Leads
Places you read about and could not finish. One row each; delete the example row. Leave the table header.

| Place | Where | What is known | What is missing |
|---|---|---|---|
| Old Ebenezer Church | SC 38, Sellers vicinity, 5 mi S of Latta, Marion County, SC (Register 73001719; not address restricted) | 1856 white clapboard meeting-house church on brick piers, two front doors, classical cornices and pilasters; built under William Dillon by enslaved artisans; slave gallery removed (SC Archives page nationalregister.sc.gov/marion/S10817734011/; the form PDF there is a scan) | A position: the ArcGIS geocoder has "Ebenzer Rd" at 34.26950, -79.42166 by US 501, not checked on the aerial; OSM's "Ebenezer Church" on Dudley Road (34.2871, -79.38561) is probably another church |

## Tips
- WebSearch hit its rate limit (HTTP 429) after a few searches and stayed limited for 20 minutes or more: spend searches on the leads that need them most.
- The South Carolina Archives National Register pages (nationalregister.sc.gov/<county>/S...) open with page.py and give a usable summary when the form PDF is a scan; find the link on the county page nr<county>.htm.
- photo_find.py look can take six or seven minutes for three places without a Commons login: run it with a long timeout.
