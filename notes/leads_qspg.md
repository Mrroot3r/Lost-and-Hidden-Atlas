# leads_qspg: Leads settled: Cheyenne, Philadelphia, Newark, Kansas City and Springfield
state: Kansas, New Jersey, Ohio, Pennsylvania, Wyoming
region: ks, njn, oh, pae, wy
date: 2026-12-09
places: 5
file: data_leads_qspg.py

## What this batch is
A scheduled leads session: sixteen leads from `leadq.py next 16`, all sixteen settled. 5 added, 5 on the map already, 3 gone, 3 nosource, 0 dropped, 0 later, none left undone. Added: the Nagle-Warren Mansion in Cheyenne (Wikipedia, the Register record 76001955, the inn's own tour page, Cowboy State Daily 2023); the Benjamin Franklin Hotel in Philadelphia (Wikipedia, Register record 82003808, Philadelphia Inquirer 2017); the Medical Tower (Medical Arts Building) at 31-33 Lincoln Park in Newark (the Lincoln Park Historic District Register form 84002646, NJIT's Newark architecture list); St. John's Orphanage, now the Strawberry Hill Museum, in Kansas City, Kansas (Clio, the Kansas Historical Society's register list, the museum's visit page read with the web fetch tool because it answers 403 to page.py); and the 1911 Springfield High School in Springfield, Ohio, now The Dome (Wikipedia, Springfield News-Sun 2015). On the map already: Walker School in Concord, St. Katharine's in Davenport, Drexel's Main Building, the Birch Creek charcoal kilns, the Hunter River grist mill. Gone: Troy's River Road Covered Bridge (burned 2021), the old St. Elizabeth Hospital in Lafayette (demolished 2019), the old Sacramento County courthouses (the 1910 one demolished 1970). Nosource: the Clintonville ironworks (the Pomeroy Foundation says little evidence is left), the Puumaile Home in Hilo (no source says anything survives), and the OpenStreetMap "Old Mill (Ruins)" at Stockertown, Pennsylvania (nothing names it). Every pin is an address point looked at on the aerial; Springfield's was moved onto the dome. Red brick is "?" for all five: no picture was looked at for it. Not checked: the Nagle-Warren Mansion's public tour days (its page names none, so `hours='?'`); whether the Franklin's lobby can be seen by passers-by; interiors of the Medical Tower and The Dome; the Strawberry Hill Museum's season, read from a page that still spoke of the 2025 Christmas season.

Hesitations: the Springfield lead was a video's "new high school" with nothing else; the 1911 domed school is the likeliest building (the video's "old high school" is a separate row), and the entry stands on its own sources whatever the video meant. The Newark lead was a video's "medical arts building"; NJIT lists the Medical Tower under that name. The Kansas City lead joined two State Register listings in one row; St. John's Orphanage was added and the White Church Memorial Church is left in the table below. Clintonville was closed as nosource, not gone, because the source says "little evidence", not none. The Hunter River lead named the mill and its wood-drying kiln; the mill is on the map and the kiln (Register 10363) has no entry.

## Leads
Places you read about and could not finish. One row each; delete the example row. Leave the table header.

| Place | Where | What is known | What is missing |
|---|---|---|---|
| White Church Memorial Church | 2200 North 85th Street, Kansas City, KS | Kansas State Register listing (Kansas Historical Society list, Wyandotte County page 5) | Any source on the building, its date and whether it stands; was part of a joint lead with St. John's Orphanage |

## Tips
- strawberryhillmuseum.org answers 403 to page.py; the web fetch tool read its visit page.
- dana.njit.edu (NJIT's Newark architecture list) will not connect from the shell; the web fetch tool reads it.
- jconline.com answers 402 and springfieldnewssun.com and daytondailynews.com 429 to page.py; the web fetch tool read a News-Sun story.
