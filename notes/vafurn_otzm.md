# vafurn_otzm: Virginia iron furnaces
state: Virginia
region: va
date: 2026-12-08
places: 11
file: data_vafurn_otzm.py

## What this batch is
Eleven Virginia iron sites, mostly charcoal-era stone stacks: Callie and Catawba (Botetourt), Clifton Furnace and the Longdale Furnace iron company village (Alleghany), Mount Torry (Augusta), Glenwood and Buffalo Forge (Rockbridge), Van Buren (Shenandoah), Raven Cliff (Wythe), the Isabella Furnace office and Yager Spring (Page, Luray) and the 1620s Falling Creek Ironworks (Chesterfield). Every entry rests on the Virginia Department of Historic Resources register page and the nomination PDF it links (read with page.py; most forest furnaces come from the 1996-1999 "Iron Industry of Virginia" set, which also covers Australia Furnace), plus Wikipedia where there is an article, the Forest Service's Raven Cliff page, the Town of Luray's history page, Experience Chesterfield and the HMdb copy of the Falling Creek park sign. Pins were looked at on the aerial and the LiDAR (Callie, Catawba, Van Buren and Glenwood show their mounds; Clifton, Raven Cliff and Falling Creek are area pins; Mount Torry's falls on the edge of Route 664). Brick was settled from the Wikipedia pictures for Callie, Mount Torry, Clifton and Falling Creek (no brick to see); the rest are '?'. Not checked: anything on the ground; Forest Service hours or closures for the roadside furnaces (no Forest Service page was found for any but Raven Cliff, whose page showed the site closed with a bridge being replaced); whether the 1956 wayside at Clifton Furnace on U.S. 220 is still open; whether the Isabella Furnace grounds are open to the public now; Falling Creek Ironworks Park's hours; how much of Buffalo Forge and the Longdale chimneys can be seen from the road; whether the Lucy Selina stack still stands at Longdale.

## Leads
| Place | Where | What is known | What is missing |
|---|---|---|---|
| Lucy Selina Furnace stack | Longdale Furnace, Alleghany County, VA (37.80917, -79.68444) | The 1995 district form (DHR 003-0338) describes the 1827 stack, 37 feet by 9 feet, as part of the past; the village and two 106-foot brick chimneys are now on the map as longdale-furnace-village | Whether any of the stack survives, and if so where and whether it can be seen from a public road |
| Australia Furnace | Alleghany County, VA, on national forest land "1/4 mile from Route 64" (DHR 003-0098; HMdb 107981) | 1999 form: the furnace itself was removed by the Longdale Iron Company; retaining walls, terraces, an old road bed and three later brick structures remain | A position for the walls (no grid reference was read) and a way in |
| Princess Furnace | Clifton Forge, VA | Callie Furnace's 1996 form: D. S. Cook and Harris Wilton completed this coke furnace in 1884 nearer the railroad at Clifton Forge | Any source for what is left and where |
| Accokeek Furnace | Stafford County, VA (NRHP 84003598) | Register list: archaeological site, address restricted | A source that says the public may visit; leave it otherwise |
| Hunter's Ironworks | Falmouth, Stafford County, VA (38.324167, -77.487222; NRHP 74002147) | On the Register list | Not read: the DHR page and form, what is left, owner |

## Tips
- The DHR register pages (`dhr.virginia.gov/historic-registers/<id>/`) read with page.py, and the nomination PDF link sits in the cached page: grep research/pages/ for `PDFNoms/<id>` or `wp-content/uploads/2018/04/<id>`. The `dhr.am.virginia.gov` copies a search returns answer 504; the same path on `www.dhr.virginia.gov` reads.
- The county lists at `dhr.virginia.gov/location/<county>-county/` are paged and show only a few listings; the multiple property page 011-5116 names all ten Forest Service furnaces.
- The 1996-1999 Forest Service furnace forms give UTM (NAD27, zone 17) grid references; rasterio's `warp.transform('EPSG:26717','EPSG:4326',...)` converts them (pyproj is not installed).
- photo_find.py printed "Commons could not be logged in to (JSONDecodeError)" in its look step, though the `new` step said logged in; it carried on at the slow pace (about 10 minutes for six places).
