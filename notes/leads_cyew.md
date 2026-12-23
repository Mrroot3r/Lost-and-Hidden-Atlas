# leads_cyew: Leads settled: an Arizona boomtown store, a Buffalo factory, a K-State hall and the Fort Jemseg monument
state: Arizona, Kansas, New Brunswick, New York
region: az, ks, nb, wny
date: 2026-12-23
places: 4
file: data_leads_cyew.py

## What this batch is
A scheduled leads run: 16 leads handed out by `leadq.py next 16`, all settled. Added 4: the Kirkland Store (Kirkland Bar and Steakhouse), Kirkland, Arizona, from its 1998 Register form, Sharlot Hall Museum's "Days Past" article and the HMdb marker; the Barcalo Manufacturing Company plant, Buffalo, from Preservation Ready Sites and the Erie County IDA project page (no Register form could be read: it has no Park Service record); Dickens Hall, the old Horticulture Hall at Kansas State University, from the university's building page and gardens history; and the 1929 Fort Jemseg monument, Lower Jemseg, New Brunswick, from CBC News (2023) and the New Brunswick Military Heritage Project. On the map already: 2 (the Bristol County Superior Courthouse in Fall River; the Newark Paramount Theatre). Gone: 4 (the Majestic Theater, Louisville, demolished about 1928; the Carrollton Hotel, Baltimore, burned 1904; the Arcade Building, Philadelphia, demolished; the 1906 YMCA, Spokane, demolished 1964). Dropped: 1 (the Scarritt Point and Bellefontaine Avenue residential districts, Kansas City: streets of houses whose landmark houses are already on the map). No source: 4 (Victoria Heritage Park, NL; the Boston-Wyoming smelter site, Encampment; the Fall River fire tower; the Oktaha School). Later: 1 (Citizens' Bank of Louisiana). None left untouched. NOT checked: whether the Kirkland Bar and Steakhouse is open today and its hours (no page of its own was found; it is given as view only, conf mixed); who owns the ground round the Jemseg monument (given as view from the road; the aerial shows the road under trees, not the monument); parking on the K-State campus. Pins were all looked at on the aerial.

Where I hesitated:
- The horticultural hall at Manhattan, Kansas (a video name): the college had a Horticultural Hall of 1876 (1912 history on KSGenWeb) and a later Horticulture Hall, now Dickens Hall. I added Dickens Hall, which stands, and the entry says the 1876 hall was another building. Its year is not settled: the university says 1908, its gardens history has the 1907 conservatory going up beside it, so conf is mixed and no build dates were recorded.
- The Oktaha School: the 1978 form describes it well (sandstone 1909, burned, rebuilt in red brick), but nothing newer says it stands, and the aerial at the Register point shows an empty fenced lot beside the present school campus. Closed as nosource rather than add a building that may be gone.
- The Arcade Building, Philadelphia: closed as gone from the Skyscraper Center's status "Demolished"; that page does not give the year, so no --lost was recorded.
- Victoria Heritage Park: a village of buildings (store, saltbox house, forge, church, station) with no age given for any; the 1904 power house beside it is on the map and names the park.

## Leads
| Place | Where | What is known | What is missing |
|---|---|---|---|
| Oktaha bank and trading company ruins | Oktaha, OK | The 1978 Oktaha School Register form: "the substantial ruins of the one-time bank and trading company building" within the town limits | Whether anything is left today, a position, who owns it |

## Tips
- npgallery.nps.gov answered 504 for the first record lookups and then worked a minute later; `form.py <state> "<name>"` found the Kirkland form and the Oktaha form's own asset id when the number alone failed.
- For the Citizens' Bank of Louisiana, richcampanella.com reset the connection and lib.lsu.edu and NYPL's digital collections could not be reached from the shell.
- Wikimedia Commons refused the first `photo_find.py look`; a second run after the build (about six minutes) went through.
