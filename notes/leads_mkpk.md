# leads_mkpk: Leads finished: Rochester, Old Salem, New Bedford, Lawrence
state: Kansas, Massachusetts, New York, North Carolina
region: ks, nc, south, wny
date: 2026-12-05
places: 4
file: data_leads_mkpk.py

## What this batch is
A scheduled leads session (`leadq.py next 12`). Of the twelve leads: 4 added, 1 onmap, 3 gone, 2 dropped, 2 nosource, 0 later. Added: the old Sagamore Hotel at 111 East Avenue, Rochester, now One Eleven on East (RocWiki read with the web fetch tool after `page.py` got a connection reset, and a 2012 Rochester blog; they give 1921 and 1921 to 1925, so `conf='mixed'`); the Davy House site in Old Salem (Old Salem's marker as transcribed on HMdb 172141); the 1910 Union Street Railway carbarn in New Bedford, now the Car Barn Apartments (Wikipedia, the 1978 Register form, the Standard-Times on Yahoo News, Fun 107); and Ninth Street Missionary Baptist Church, 847 Ohio Street, Lawrence (two Lawrence Journal-World articles, 2002 and 2013, and the Register list; the Register form itself, 100010526, has no Park Service record yet and Kansas's copy is not reachable from `form.py`). Onmap: Hoag's Tavern (its marker is already in `hoags-corners-anti-rent`; no source says which building the tavern is). Gone: Hotel Seneca, Rochester (razed 1969 for Midtown Plaza), the Denison Hotel, Indianapolis (razed 1933), the Springfield, Illinois YWCA (demolished 2017). Dropped: the old Ball High School, Galveston (the 1884 building and dome were torn down after 1954; the 1915 wings survive only inside American Indemnity's 1959 office complex) and Fort Halleck, Wyoming (private ranch; HMdb's marker position falls among the ranch buildings on land the federal map calls closed). Nosource: a St. James Hotel in Baltimore (no such building found) and the Gidney grist mill, Town of Newburgh (the marker says only "site of"). Pins are address points or HMdb's marker position, each looked at on the aerial; none checked on the ground. Red brick: the carbarn yes (Register form and Wikipedia), the Lawrence church no (Commons pictures show a stone church); the Sagamore and the Davy site not checked (no picture found). Hours not checked for the Lawrence church (no page of its own read), so it is view-only. Where I hesitated: the Davy pin falls in the yard behind the South Church Street houses, so it is `site`; Ninth Street's founding story differs between the two articles (First vs. Second Missionary Baptist, rooms burned in 1863 vs. a hardware store), and the entry keeps to what each says; the Standard-Times says the Car Barn Apartments stand on the repair shop's site while Wikipedia says the repair shop was demolished and the carbarn stands, and Fun 107 calls the apartments the Car Barn, so the entry follows Wikipedia and Fun 107.

## Leads
Places you read about and could not finish. One row each; delete the example row. Leave the table header.

| Place | Where | What is known | What is missing |
|---|---|---|---|

## Tips
- HMdb pages read with `page.py` again today (December 5, 2026): the 403s of late November did not happen for three marker pages.
- A Wyoming roadside marker's HMdb position can fall inside the private land it describes (Fort Halleck); look at the aerial before calling a marker public.
