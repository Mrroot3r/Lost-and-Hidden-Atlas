# hours_vmhx: hours for the last 9 waiting churches and 11 Illinois libraries
state: several (Alaska, Quebec, Kentucky, Illinois)
region: several
date: 2026-11-29
places: 0
file: hours_vmhx.py

## What this batch is
An "hours" session (PROMPTS.md type 7): no new places and no pins. No church waited in New York; the nine places of worship still waiting anywhere were all looked up, so `--kind worship` now lists nothing. The rest came from Illinois (`tools/hours.py list Illinois`), which had the most other places waiting: all Carnegie library buildings that are still public libraries. Twenty places were recorded: eleven with hours, nine `?`.

Hours recorded (address or town on each page checked against the place):
- Ursuline Monastery, Quebec City: Pôle culturel du Monastère des Ursulines "Hours and Admission" page (museum and chapel, October 2026 to April 2027). Open.
- Notre-Dame-des-Victoires, Quebec City: Paroisse Notre-Dame de Québec home page (its own block for the church, October 12, 2026 to June 4, 2027; summer hours will differ). Open.
- St. Francis de Sales, Paducah: Diocese of Owensboro parish listing (116 S 6th St. on the page). Open.
- St. Peter's Episcopal, Seward: the parish's own site (2nd Avenue & Adams Street), found through the Episcopal Diocese of Alaska directory, which gives 239 Second Ave. Open.
- Libraries, each from the library's own site: Jerseyville (105 North Liberty), El Paso (149 W 1st St), C. E. Brehm, Mount Vernon (101 South 7th), Galena (601 S Bench St), Sycamore (103 E State St).

## Pages that would not open, or gave no times (recorded `?`)
| Place | Page tried | What happened |
|---|---|---|
| Broadway United Methodist, Paducah | broadwayumc.org | That site is Broadway UMC, Indianapolis; no page of the Paducah church's own found, only directories |
| Christ Episcopal, Springfield IL | christepiscopalchurch.com | That site is Christ Episcopal, Springfield, Missouri; no Illinois page found; the Diocese of Springfield's parish page answered 404 |
| Sts. Sergius and Herman, Nanwalek | oca.org parish page (OCA-AK-EGCSSH) | The Orthodox Church in America's page gives no service times |
| St. John the Baptist, Angoon | oca.org parish page (OCA-AK-ANGSJB) | No service times |
| St. John the Baptist Chapel, Naknek | oca.org parish page (OCA-AK-NAKSJB) | No service times; "serviced by diocesan clergy" |
| Mautino Memorial Library, Spring Valley | library.springvalleyil.us | 403; it now redirects to richardmautinolibrary.org, which also refused |
| Sterling Public Library, IL | sterlinglibrary.org | That is Sterling, Massachusetts (directions via Clinton and Bolton) |
| Greenville Public Library, IL | greenville-publiclibrary.org | That is Greenville, Ohio (Darke County) |
| Buffalo Township Library, Polo | poloil.gov library page | Gives only City of Polo office hours |
| Oregon Public Library, IL | oregonpubliclibrary.org / .com | The .org is Oregon, Wisconsin; the .com refused (403) |
| Savanna Public Library | savanna-il.us library page | 404 |

No church was found closed or sold.

## Tips for the next session
- Several Illinois library sites refuse the shell (403); the web fetch tool opened Sycamore's. Library names repeat across states (Sterling, Greenville, Oregon): check the address line before recording.
- Left waiting in Illinois: Marseilles, Moline (music shop), Vienna, Arcola, McPike Mansion (own site reset the connection), Mount Carroll, Freeport City Hall, Sheffield, Aledo, Hotel Père Marquette, Marion, Fire Barn No. 5 (only directories found), Flagg-Rochelle, Plano.
- Notre-Dame-des-Victoires and the Ursulines have winter hours; a session after June 2027 may refresh them.
