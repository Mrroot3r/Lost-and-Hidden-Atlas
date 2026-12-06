# leads_jtah: Leads settled December 6, 2026
state: Kansas, Nevada, New York, Saskatchewan
region: ks, nv, sk, wny
date: 2026-12-06
places: 4
file: data_leads_jtah.py

## What this batch is
A scheduled leads session: twelve leads from `leadq.py next 12`, all settled. Outcomes: 4 added, 1 onmap, 4 gone, 1 dropped, 2 nosource, 0 later; no page failed. Added: Holy Angels Academy's 1874 building in Buffalo (now D'Youville's Koessler Administration Building; Buffalo Architecture and History's page for 320 Porter Avenue, which quotes the college's heritage series); First United Methodist Church in Manhattan, Kansas (the church's own centennial bulletin of October 11, 2026, a PDF read with page.py: architect Clarence Johnson, dedicated October 1926, 40 window panels, 1880 cornerstone and its time capsule; service times from the same bulletin); the Johnson Lake Mine in Great Basin National Park (Wikipedia and four National Park Service pages; the two NPS pages disagree on the hike, 8.0 miles and 2,520 feet against 7.4 miles round trip and over 2,700 feet, so the entry gives both and is conf='mixed'); and the Land Titles Building in Moose Jaw, now the Yvette Moore Gallery (Canadian Register, Wikipedia and the gallery's own "Our building" page, which gives the 1910 contract and its hours, but no days). Gone: Six Flags New Orleans (cleared by March 2026, Wikipedia), the Claypool Hotel (Encyclopedia of Indianapolis: fire 1967, demolished 1969), Fort Anderson at Paducah (a convention center and roadside markers now) and the Old Kloman Bridge at Republic, Michigan (its HMdb marker is headed "1911-1985" and overlooks the new bridge). Onmap: the Highland Park oil mill and office, already named and given an address in `highland-park-mill-rock-hill`. Dropped: the Mull House and Cemetery, Coeymans, a private house whose claim is its age. Nosource: the Denver Chamber of Commerce "1884" building (see the hesitation below) and the 1890 hall of Fall River's Young Men's Irish Catholic Temperance Association (no page found). Not checked: anything on the ground; the interiors of Holy Angels and the Land Titles Building; parking rules in the three towns; the Johnson Lake pin, which is an area pin because snow and trees hide the lake and cabins on the aerial (the trailhead tile shows the Snake Creek lot). Red brick: Holy Angels 'yes' from its Commons photograph; Johnson Lake 'no' (log, by its sources); Manhattan and Moose Jaw '?'. Pictures: Holy Angels has the Koessler Administration Building photograph; Manhattan's candidates were all of New York City (none); Johnson Lake and Moose Jaw show their Wikipedia pictures.

Where I hesitated: the Denver lead. 5280 Magazine says the Board of Trade became a chamber of commerce in 1884 with its first headquarters at 14th and Lawrence; the standing Chamber of Commerce Building at 1726 Champa (Register 00001647) is of 1910, so I could not tell which was meant and closed it as nosource rather than add the 1910 building under this lead. The Moose Jaw lead named four buildings; only the Land Titles Building was added, and the other three are listed below. The Mull House was dropped, not added: the guide leaves out ordinary houses whose one claim is age, and its burial ground is on the private lot.

## Leads
| Place | Where | What is known | What is missing |
|---|---|---|---|
| Chamber of Commerce Building (Chamber Lofts) | 1726 Champa Street, Denver, CO | 1910, Marean and Norton, Classical Revival (Register record 00001647); covered with a metal facade, restored in the late 1990s with its 400 facade lights (DenverUrbanism) | Present use and a look at the pin; not on the map yet |
| Moose Jaw Fire Hall, Capitol Theatre, CNR Station | Moose Jaw, SK | Municipal heritage properties; the Capitol Theatre is at 217 Main Street North (historicplaces.ca id 6462) | Register pages not read |

## Tips
- `photo_find.py look` on two places took about six minutes with no Commons login: run it in the background from the start.
- A church's own Sunday bulletin, posted as a PDF on its site, can hold its whole history (architect, dedication, windows) and its service times; `page.py` reads it.
