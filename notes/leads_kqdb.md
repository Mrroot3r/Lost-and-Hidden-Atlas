# leads_kqdb: Leads: ten places from the queue
state: Indiana, Iowa, Louisiana, Maryland, New York, South Carolina, Wyoming
region: ia, in, la, md, nyc, sc, wy
date: 2026-12-10
places: 10
file: data_leads_kqdb.py

## What this batch is
A scheduled leads run: sixteen leads handed out by `leadq.py next 16`, all settled. Eight ended as **added** (ten places: the Spartanburg County lead held three Register listings, Arcadia Mill No. 2, the Pacolet Mills cloth room and the Marysville School), two as **gone** (the Ritz Theatre in Indianapolis, torn down early 2023; the People's Trust Company building in Philadelphia, cleared for the Convention Center by 1989), five as **nosource** (LDS University in Salt Lake City, the Tintic headframes at Eureka, the St. James Hotel in Utica, the Medina sandstone quarries, the Lansford and Summit Hill districts), one as **later** (the Nevada State Hospital cemeteries: the Historic Reno Preservation Society tour page answered 404 and the Nevada Appeal column 403), none onmap, none left untouched. Places added: the Brooklyn Museum (hours from the museum's visit page), the 1926 Masonic Temple in New Orleans (now a Hilton), the 1927–28 federal courthouse in Des Moines (sold 2025), the Plymouth Block in Sioux City, the old YMCA in Evansville, Fort McKinney at Buffalo, Wyoming, the Brunswick B&O station, and the three Spartanburg County buildings. Sources were Wikipedia as raw text, Park Service records and Register forms (`form.py`), SAH Archipedia through the web fetch tool, the Brooklyn Museum's visit page, Indiana Landmarks, WEHT, KCCI, the IBJ, Philadelphia Magazine, WyoHistory.org, the Wyoming SHPO and HMdb. Not checked: anything on the ground, parking in the cities, interiors, the New Orleans hotel's own page (no hours given), who owns the Brunswick station house, and which buildings at Fort McKinney are the fort's. Pins: the Masonic Temple, the Plymouth Block and the Brunswick station could not be picked out on the aerial with certainty and are marked `site`; Fort McKinney is the Register's area point. Brick left `?` for most places; the Plymouth Block is red brick by its Register form, the Evansville YMCA buff by its Commons photograph, the Masonic Temple limestone.

Where I hesitated:
- **Evansville YMCA.** Wikipedia's "YMCA (Evansville, Indiana)" article and the Park Service record (82000128, 203 NW Fifth St) give 1924–25, Tudor Revival, W. F. Thompson and B. G. Geary; an HMdb marker quotes that same text for the YWCA at 118 Vine St, and Wikipedia's coordinate falls on the YWCA. Indiana Landmarks calls the YMCA a 1913 Shopbell and Campbell building. The entry follows Indiana Landmarks, says the record may mix the two, is `conf='mixed'`, and does not link the Wikipedia article.
- **Plymouth Block.** The 1995 Register form says red brick with stone and terra cotta, five storeys; SAH Archipedia says rock-faced stone, four storeys. Both are in the text; `conf='mixed'`. No picture on Commons.
- **Fort McKinney.** WyoHistory says the hospital and the dairy remain; the HMdb marker says only the hospital. Both given. It is a working veterans' home, so `view` from the highway and marker.
- **New Orleans Masonic Temple.** The video said "the second version, the temple"; taken as the 1926 temple at 333 St. Charles, the later of the city's Masonic temples.
- **People's Trust Company.** The video's caption read "people's chest"; taken as the People's Trust at 12th and Arch, the one Philadelphia building of that name the search found.

## Leads
| Place | Where | What is known | What is missing |
|---|---|---|---|
| Nevada State Hospital cemetery | Sparks, NV, field east of the hospital near 21st Street | A friends-group blog (2008) and a 2018 blog: burials 1882–1949, a fenced plot on 21st Street with an obelisk naming 767 patients | A position, and a page from the state or the friends group on whether visitors may see it (also queued as `later`) |

## Tips
- Wikipedia's "YMCA (Evansville, Indiana)" carries the YWCA's text and coordinate; do not use it for the YMCA.
- `photo_find.py look` on four places ran past ten minutes once; run it in the background with `nohup` from the start.
