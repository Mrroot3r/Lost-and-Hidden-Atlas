# hud_rqvm: Rockland County: rifle range tunnels, a print works, an old theatre and a drawbridge
state: New York
region: hud
date: 2026-12-26
places: 17
file: data_hud_rqvm.py

## What this batch is
The first batch of its own for Rockland County (the Atlas had about 15 places there, mostly in the north parks and Tappan).
17 places: one 4-star, eight 3-star, eight 2-star. Read from historical markers (hmdb.org county list), tools/form.py
(Park Service records; most New York forms are not online), and the pages of the people who run a place. Every pin was looked
at on the state's bare-tree aerial; the rifle range pin is set on walls seen in the state's LiDAR. NOT checked: nothing was
checked on the ground; the Lafayette Theatre's showtimes; hours at the Garnerville mills; any rule about entering the
Bluefields tunnels; whether the Piermont drawbridge may be crossed. No pictures: Wikimedia Commons refused this session
(429 and login refused) and Wikipedia answered 429, so `photo_find.py` should be run on these later. `tools/gaps.py ny`
failed (Park Service map service 502), so there is no count of Register listings left. The county claim could not be written
to the claims branch.

## Leads
Places read about and not added.

| Place | Where | What is known | What is missing |
|---|---|---|---|
| Orak, George Briggs Buchanan's mansion ruin | Harriman State Park, Stony Point, NY (perhaps near 41.2253, -74.0656) | Built 1923, taken down 1973; reached from a lot on County Route 106 up an old paved road on the yellow Suffern-Bear Mountain Trail, then a woods road to the left | No foundations could be made out on the aerial or LiDAR, so no sure pin |
| Rose O. Redard estate ruins | near Upper Pound Swamp, Harriman State Park | Named as estate ruins | A position and a source to read |
| Knickerbocker Ice Company foundations and Rockland Lake hamlet | Rockland Lake State Park (marker HMdb 84086 at 41.14423, -73.90960) | The marker tells the ice works' history | Where the foundations are |
| Hook Mountain quarry ruins | Hook Mountain State Park, Upper Nyack | Quarry buildings left in the woods | A source that opens |
| Mapped ruin of the J J Wood saw mill | 41.20873, -74.07082 | On OpenStreetMap | Any source |
| Old chimney of about 1935 ("Camp 18") | 41.17362, -74.12655 | A mapped ruin | Any source |
| DeBaun Mill | Tallman, NY | National Register 93000852, 1845 | Whether it still stands |
| Old buildings of Rockland State Hospital | Orangeburg, NY | Not researched | Everything |
| Sloat's Dam and mill pond | Sloatsburg, NY | National Register 00000344 | A look at what is left |
| Haverstraw King's Daughters Public Library | Haverstraw, NY | HMdb 138317 | Not written up |
| Haverstraw Brick Museum | 12 Main Street, Haverstraw, NY | hudsonrivervalley.org gives Saturday and Sunday 1 to 4 | Age of its building; hours from the museum itself |
| Mine Hole | Piermont, NY | HMdb 307944 | Not written up |
| Old horse troughs | West Nyack and Suffern, NY | HMdb 21379 and 24981 | Not written up |
| Glenwood Hotel | Sloatsburg, NY | HMdb 82148 | Whether it still stands |
| Ladentown church of 1865 | Ladentown, NY | HMdb 84088 | Not written up |
| USCO Church and Camp Hill School | Garnerville and Pomona area, NY | National Register 16000225 and 100004244 | Not written up |
| Blauvelt-Cropsey Farm | Rockland County, NY | National Register 100000614 | Not written up |
| Sloat House of 1755 | Sloatsburg, NY | HMdb 64693; private | Whether it can be seen from a street |
| The Manse (1726), Edward Hopper House, John Green House (1819), Terneur-Hutton and Tallman-Budke houses | Tappan, Nyack and around, NY | Named on markers or the Register | Not written up |
| Post offices of Haverstraw, Nyack, Pearl River, Spring Valley and Suffern | NY | National Register | Not written up |

## Tips
- hmdb.org's county list (results.asp?Search=County&State=New+York&County=Rockland+County) with Page=1 to 3 is the fastest way to find places here; marker photos often settle brick.
- hmdb.org answers 403 to a guessed full-size photo address, and the tools then leave the site alone: use only the photo addresses its pages give.
- scenesfromthetrail.com, scenichudson.org, piermonthistoricalsociety.org, friendsofharmonyhall.org, visitbearmountain.com and tappantown.org read well.
- patch.com, rcbizjournal.com, news.yahoo.com, nyacknewsandviews.com, ramapoparks.org and garnerartscenter.org refused or showed a robot check.
