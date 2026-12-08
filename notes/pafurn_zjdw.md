# pafurn_zjdw: Pennsylvania iron furnaces
state: Pennsylvania
region: pac, pae, paw
date: 2026-12-08
places: 14
file: data_pafurn_zjdw.py

## What this batch is
Fourteen places of Pennsylvania's charcoal-iron era, part of the cold blast furnace pass (batch 1 was Kentucky): the stacks at
Pine Grove Furnace (with Peter Ege's 1829 Ironmaster's Mansion, now the Appalachian Trail hostel), Caledonia (Thaddeus Stevens's
works, burned by Early in 1863; the stack is the Alpine Club's reduced 1927 rebuilding), Cornwall (PHMC museum), Centre Furnace
(stack and mansion, Centre County Historical Society), Eliza (hot blast pipes still on top) and Buena Vista on the Ghost Town
Trail, Laurel Hill (Westmoreland), Rockland (Venango), Buchanan (Clarion), Farrandsville (Clinton, the 54-foot coke furnace of
1837), Allegheny Furnace and Elias Baker's mansion in Altoona, and Joanna (Berks, Hay Creek Valley Historical Association).
Sources read: DCNR park and history pages (page.py reads pa.gov fine), the PHMC Cornwall page, ASME landmark #106, centrehistory.org
(visit page and county encyclopedia), blairhistory.org home page (tour hours), the Indiana County Parks furnace leaflet and
SAH Archipedia (web fetch tool; page.py gets 403 from indianacountyparks.org), hgsic.org, the PA SHPO blog on Joanna, haycreek.org
(web fetch tool), the Appalachian Trail Museum hostel pages, the Tribune-Review on Laurel Hill, HMdb marker 60100, Michigan Tech's
industrial archaeology archive, Wikipedia via wiki_raw.py. Pins checked on the state leaf-off aerial and LiDAR; Pine Grove's moved
onto the stack; mansions, Cornwall, Centre, Eliza and Buena Vista seen at the pin; Caledonia, Laurel Hill, Rockland, Buchanan,
Farrandsville, Joanna are prec site (stack not picked out), Allegheny Furnace area. Brick from Commons/Wikipedia pictures opened
(Cornwall: red brick chimney on the stone furnace house; Caledonia: red brick panel round the plaque) and the DCNR words for the
Pine Grove mansion; Allegheny Furnace stays '?' (only a black-and-white picture). NOT checked: anything on the ground; owners and
public access at Rockland, Buchanan, Farrandsville, Allegheny Furnace and Laurel Hill (all view only); parking at Centre,
Cornwall (a Miners Village lot is near but was not given), Buchanan, Farrandsville, Allegheny, Buena Vista (the Heshbon trailhead
lot is mapped but its tile looked like roadside by houses, so no th), Joanna; Ghost Town Trail hours; Caledonia blacksmith shop hours.

## Leads
| Place | Where | What is known | What is missing |
|---|---|---|---|
| Ross Furnace | Fairfield Twp., Westmoreland Co., PA (40.32583, -79.09056), SW of Tubmill Reservoir off PA 711 | Wikipedia/NR 91001142: 1842 stone stack 25 ft square, 30 ft high, in blast to about 1850-55 | Owner and lawful access |
| Mount Vernon Furnace | Eutsey Road, Bullskin Twp., Fayette Co., PA (40.09583, -79.51056) | Wikipedia/NR 91001127: Isaac Meason 1795, rebuilt 1801, 24 ft square, 30 ft high, out of blast 1825 | Owner, access, a look on the aerial |
| Swatara Furnace | Suedberg, Schuylkill Co., PA (40.54305, -76.48923, NR 91001140) | Register listing only | Any description, owner |
| Codorus Forge and Furnace | Saginaw, York Co., PA (40.05161, -76.65690, NR 91001132) | Register listing only | Description, access |
| Franklin Furnace HD; Mt. Pleasant Iron Works House | Edenville and Fort Loudon, Franklin Co., PA (NR 91001136, 74001785) | Register listings | Sources, access |
| Logan Furnace Mansion; Harmony Forge Mansion; Bellefonte Forge House | Bellefonte and Milesburg, Centre Co., PA (NR 77001138, 79002183, 99001020) | Register listings; Harmony Forge worked with Centre Furnace (Centre County Encyclopedia) | Sources, whether visible |
| Colebrook Iron Master's House | South Londonderry Twp., Lebanon Co., PA (NR 10000405) | Register listing | Description, access |
| Sally Ann, Mary Ann, Robesonia, Dale furnaces; Reading Furnace HD; Isabella Furnace | Berks and Chester Cos., PA (NR 76001604, 91001141, 91001128, 91001134, 87000797, 91001135) | Register listings left by gaps.py | Sources, owners (mostly private) |
| Durham Mill and Furnace | Durham, Bucks Co., PA (40.57643, -75.22375, NR 76001608) | Register listing | Sources, access |
| Allegheny Furnace company store (Woman's Club of Altoona) | Altoona, near the furnace remains | PA Bucket List: the furnace company store still stands, now the Woman's Club | A second source, address, a look |

## Tips
- To list every Register furnace left in a state: loop tools/gaps.py <state> "<County>" over the counties and grep furnace|forge|iron; gaps.py with only a state prints just the top 30 counties, so name the small counties too.
- Port 8766 for the smoke test may already be served by another session's workspace on the same machine (the test then loads the wrong build and fails to find the new place): serve dist on another port.
- photo_find.py new said "Logged in to Commons", but photo_find.py look in the same session said Commons did not accept the login and asked at the slower pace.
- check.py refuses an archw that reports a source's own hedge ("likely supervised"): name the person a source states plainly and put the hedged one in the story.
- indianacountyparks.org answers 403 to page.py; the web fetch tool read its furnace leaflet PDF. clarioncounty.info resets the connection.
