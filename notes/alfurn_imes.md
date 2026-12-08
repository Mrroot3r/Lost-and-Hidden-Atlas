# alfurn_imes: Alabama iron furnaces
state: Alabama
region: al
date: 2026-12-08
places: 11
file: data_alfurn_imes.py

## What this batch is
Eleven iron-industry places in Alabama, the second batch of the iron furnace theme (the first was `kyfurn_rjpr`). Furnaces of the charcoal and Civil War era: Shelby Iron Works Park (Shelby County), the Irondale (Cahaba, McElwain) furnace ruins on the Mountain Brook trail and the Oxmoor and Trussville furnace sites (Jefferson), the Little Cahaba Iron Works at Brighthope in the Nature Conservancy's Bibb County Glades Preserve (Bibb), Round Mountain and Rock Run with its surviving commissary (Cherokee; Rock Run was a LEADS.md row, now deleted), Cedar Creek Furnace, the first in the state (Franklin), and the Hale and Murdock site at Vernon (Lamar). Two places that fed the later coke furnaces: the Blocton beehive coke ovens (Bibb) and the Ruffner Mine No. 3 ore crusher on Ruffner Mountain (Jefferson). Brierfield, Cornwall, Janney, Sloss and Tannehill were already on the map and were left alone.
Sources: the Encyclopedia of Alabama (Shelby Iron Works Park, Little Cahaba Iron Works, Ruffner Mountain), HMdb marker pages read with `page.py` (they opened without trouble today), the Cedar Creek National Register nomination through `form.py 77000203`, Bhamwiki (Oxmoor, Cahaba Iron Works; read with the web fetch tool because `page.py` gets 403), Clio (Rock Run, web fetch), the Gadsden Messenger's history of Cherokee County furnaces, Wikipedia through `wiki_raw.py`, and for access the Shelby County Historical Society's park pages, the Nature Conservancy's preserve page, Jefferson County Greenways' Ruffner Mountain page, Alabama Recreation Trails, Hiking Project and Alabama Birding Trails.
Pins: every pin was looked at on the aerial and the bare-ground LiDAR (`pincheck.py --lidar`). The LiDAR showed the Irondale furnace mass at its pin and the Blocton oven rows (pin moved 68 m onto them). Round Mountain, Hale and Murdock, Oxmoor, Trussville and Rock Run are pinned at their markers, Little Cahaba at the preserve parking, Cedar Creek at the Register's coordinate, which the aerial and LiDAR could not confirm.
Not checked: nothing on the ground. What, if anything, remains at Round Mountain and Hale and Murdock (no source read says). Hours for the Irondale trail (Mountain Brook's page answers 404), the Blocton park (only Alabama Birding Trails gives 7 a.m. to 7 p.m.) and Ruffner Mountain (Greenspace Hours page 404). Parking for Shelby, Round Mountain, Rock Run, Hale and Murdock, Oxmoor and Trussville. Brick: Shelby is yes from a Commons photograph of the machine-shop smokestack; Little Cahaba no from the Encyclopedia's words (sandstone; stone foundations left); every other place '?'. Dates recorded with `built.py` for Rock Run, Round Mountain, Oxmoor and Blocton; facts for all eleven.

## Leads
| Place | Where | What is known | What is missing |
|---|---|---|---|
| Tecumseh Furnace | Tecumseh, Cherokee County, AL | Built 1873, 12 by 60 feet, one of the largest charcoal stacks, dismantled 1890 (Gadsden Messenger county history) | A position and any source for what is left |
| Stonewall Furnace | Langdon City, Cherokee County, AL | Built after the Civil War by J. M. Selkirk (Gadsden Messenger) | Everything but the name |
| Furnace Hill, Sheffield | W. 20th Street at W. 15th Street, Sheffield, Colbert County, AL (34.7593, -87.7080) | Five coke furnaces 1886 to 1895, run by Sloss-Sheffield until 1927; 1976 marker (HMdb 28428) | Whether anything is left half a mile west; a later-era coke works, left out of this charcoal-era batch |
| Wares Furnace (Horace Ware's charcoal furnace) | about 6 miles south of Columbiana, Shelby County, AL (federal names file 33.11178, -86.6022) | Ware's second furnace, built to supply Shelby (Encyclopedia of Alabama) | Whether it is the same spot as Shelby Iron Works or a separate site, and what is left |
| Red Mountain Park mines | Birmingham, AL (33.4454, -86.8622) | State park on old U.S. Steel ore mines, trails pass mine sites (Wikipedia, Alabama Travel) | Which mine ruins, their positions, the park's own page |

## Tips
- HMdb opened with `page.py` today (December 8, 2026) for every marker tried, and `nearbylist.asp` worked too; to list a nearby list's markers by number, read the cached page in `research/pages/` with a small Python regex on `m.asp?m=`. The shell's grep here is ugrep and refuses `.{0,400}` patterns ("exceeds complexity limits"): use Python for context snippets.
- HMdb's "Appalachian Iron Furnaces" series (`results.asp?Search=Series&SeriesID=443`) lists furnace markers state by state; in Alabama it holds few, so search HMdb for "Alabama Historic Ironworks Commission" markers as well.
- Bhamwiki (bhamwiki.com) answers 403 to `page.py` and reads in full with the web fetch tool; it is the best source for Jefferson County furnaces.
- ruffnermountain.org now redirects to jeffcogreenways.org, whose park page reads with `page.py`; its "Greenspace Hours" page answers 404.
- The Commons login worked for the first and last `photo_find.py` runs and was refused once (JSONDecodeError) in between; the slower pace still finished.
