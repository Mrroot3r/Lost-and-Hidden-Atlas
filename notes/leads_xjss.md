# leads_xjss: Leads settled: Erie, Rapide-Danseur, Walhachin
state: British Columbia, Pennsylvania, Quebec
region: bc, paw, qc
date: 2026-12-07
places: 3
file: data_leads_xjss.py

## What this batch is
A scheduled leads session settled twelve leads from the queue (`tools/leadq.py next 12`), recorded in `tools/lead_xjss.py`. Counted by lead: 4 added (two of them, a video name and a LEADS.md row, were the same Erie Masonic Temple), 4 onmap, 1 gone, 3 nosource, 0 dropped, 1 later. Three places were added: the Erie Masonic Temple (Hagen History Center blog, the Old Time Erie blog and the Register list on Wikipedia; the Register form itself, 100005518, has no record or form online yet), the historic site of Rapide-Danseur in Abitibi (the Canadian Register statement, id 11151), and the remains of the Walhachin flume seen from the Ghost of Walhachin overlook on Highway 1 (HMdb marker 188008 and the Ashcroft-Cache Creek Journal). Every pin was looked at on the aerial. Not checked: anything on the ground; whether the Rapide-Danseur church opens to visitors or its service times; where on the hills the flume pieces lie and who owns that ground; the inside of the Erie temple. Erie's brick is from the Commons photograph: a pale buff facing, recorded as not red, colour "maybe". Pages that failed: the Tourisme Abitibi-Témiscamingue page for the Rapide-Danseur church (404) and sortirauquebec.com (403); NARA's withdrawn-listing PDF for Tintic listing 79003477 (403), which is why the South Tintic lead went back to the queue as later.

Hesitations: Fort Boreman magazine closed as onmap on the Fort Boreman entry 19 m away, since an HMdb marker says the fort itself had the powder magazine. St. John's Hospital in Cheyenne closed as nosource: Wikipedia puts its 1882 or 1883 building at 23rd and Evans, where Cheyenne Regional Medical Center now is, but nothing read says whether the old building stands. The Sioux City police station and the Magnolia Block in Indianapolis could not be identified from anything read.

## Leads
| Place | Where | What is known | What is missing |
|---|---|---|---|
| St. John's Hospital of Laramie County | Cheyenne, WY, 23rd Street and Evans Avenue | Building of 1882 or 1883 on land given by the Union Pacific; the hospital became Cheyenne Regional Medical Center (Wikipedia) | Whether any of the old building survives in the medical centre |

## Tips
- `leadq.py done ... nosource` refuses a reason that mentions a page that would not open, even as an aside; write `later` then, or leave the failed page out only if it truly did not matter.
- `photo_find.py look` on three places took about ten minutes with no Commons login: run it in the background from the start.
