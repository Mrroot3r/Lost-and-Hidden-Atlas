# hours_yvad: hours for the last 10 waiting churches (Nova Scotia, Connecticut) and 20 libraries, museums and public buildings in Iowa and Indiana
state: Iowa
region: ia
date: 2026-11-29
places: 0
file: hours_yvad.py

## What this batch is
An "hours" session (PROMPTS.md type 7): no new places and no pins. `tools/hours.py` showed only ten places of worship still waiting anywhere (eight in Nova Scotia, two in Connecticut); all ten were looked up, then twenty non-church places in Iowa (the state with the most waiting) and Indiana. Sixteen got times from the page of whoever runs them, each read with `tools/hours.py page` (or the page's text read directly where the tool dropped an hours table) and its street address checked against the place; fourteen are recorded `?`.

Hours recorded:
- Nova Scotia: St. Mary's Polish Church, Whitney Pier (stmaryspolishchurch.ca, 21 Wesley St: the place list says 15); St. George's Round Church, Halifax (roundchurch.ca); Little Dutch Church, Halifax (roundchurch.ca/parish-buildings: daily offices June to September, Eucharist Easter Monday and All Souls' Day; the times of the offices are on the parish home page but it does not say they are the same at the Little Dutch Church, so none were given).
- Connecticut: Trinity College Chapel (trincoll.edu events and services: Sunday 4 p.m. Eucharist, open to all).
- Iowa: Hawarden, Villisca, West Liberty and Maquoketa public libraries (their own sites); Sheldon Prairie Museum (City of Sheldon's museum page, summer and winter hours); Montezuma Carnegie building (Poweshiek County Historical and Genealogical Society contact page, 200 S 3rd St); Dubuque City Hall (City Clerk's page: office hours in City Hall).
- Indiana: Winamac (Pulaski County Public Library), Vincennes (Knox County Public Library, 502 N 7th St), Syracuse-Turkey Creek and New Castle-Henry County libraries.

Not checked: nothing was seen on the ground and no telephone call was made. West Liberty's page gives Sunday 10 to 5 and Saturday closed, which reads oddly but is what the page says.

## Pages that would not open, or gave no times
| Place | Page tried | What happened |
|---|---|---|
| Cole Harbour Meeting House NS | coleharbourfarmmuseum.ca/hours-and-admission/ | The society's hours are for the farm museum at 471 Poplar Drive, not the meeting house at 1436 Cole Harbour Road |
| St. Patrick's Church Museum, Sydney NS | oldsydney.com | Would not connect; searches gave only directories |
| St. Philip's African Orthodox, Whitney Pier NS | (searches) | No page of the congregation's own found |
| Holy Ghost Ukrainian Church, Whitney Pier NS | diversitycapebreton.ca | 404; hgucc.org is a Holy Ghost church in Ohio, not this one |
| Smith's Cove Meeting House and Temperance Hall NS | smithscovehistoricalsocietyandmuseum.org | "Now closed for the season", no hours given |
| Temple Beth Israel (Charter Oak Cultural Center), Hartford CT | charteroakcenter.org | HTTP 403 |
| Polk County Courthouse, Des Moines IA | polkcountyiowa.gov courthouses page; iowacourts.gov Polk page | Only the Justice Center's hours are given |
| US Post Office (Polk County Heritage Gallery), Des Moines IA | polkcountyheritagegallery.org | No opening hours on the gallery's pages |
| Davenport City Hall IA | the city's civiclive site | No office hours found |
| Manchester, Estherville IA libraries | manchester.lib.ia.us, estherville.lib.ia.us | HTTP 403 |
| Clear Lake, Logan, Malvern, Humboldt IA libraries | <town>.lib.ia.us | Would not connect from here; searches gave only directories. Worth another try with the web fetch tool |
| Fairfield Carnegie Library IA | fairfield.lib.ia.us | Not recorded: the library's hours are for its new building at 104 W Adams, not the Carnegie building at 112 S Court St (still waiting) |
| Linton Carnegie Heritage and Arts Center IN | in.gov/lintonpubliclibrary | Not recorded: the library's hours are for 95 SE 1st St, not the Carnegie building (still waiting) |

Closed or sold: none found.

## Leads
None.

## Tips for the next session
- No church waits anywhere now; the next hours sessions are museums, libraries and public buildings.
- Small-town library sites (`*.lib.ia.us`, `*.lib.in.us`) often put the hours in a table that `tools/hours.py page` drops; when it prints only an address, read the page's text and look under "Hours" or on the contact page. Many of these hosts refuse or reset the shell's connection.
