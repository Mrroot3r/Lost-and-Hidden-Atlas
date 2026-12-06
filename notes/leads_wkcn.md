# leads_wkcn: Leads settled (December 2026, wkcn)
state: Alabama, District of Columbia, Mississippi, Nevada, New York, Texas
region: adk, al, dc, ms, nv, tx
date: 2026-12-06
places: 7
file: data_leads_wkcn.py

## What this batch is
A leads-queue session: 12 leads settled. Outcomes: 6 added, 0 onmap, 4 gone, 0 dropped, 2 nosource, 0 later. Added: Keith and Branch Ford factory at Upper Jay (Register form, address lookup), the Saenger Theater at Hattiesburg (Park Service record, the 1979 nomination from the Mississippi archives, a 2023 news report), Grace Episcopal Church and First Presbyterian Church in Galveston (Register records, Wikipedia, the parishes' own pages, the state marker text; one Galveston lead row covering six buildings was closed as added with Grace), the Tuskegee VA hospital campus (2012 Register form, Wikipedia), Baker Ranger Station (1995 Register form, Wikipedia) and the Omni Shoreham Hotel (Wikipedia only). Gone: the Adams Hotel in Denver (demolished 1969), the Park Theatre in Philadelphia (1968), the 1889 Franklin County Jail in Columbus (1971), old Champlain Canal Lock 19 (submerged, by the canal society sheet). Nosource: Travelers Hotel in Wichita and the Muncie YMCA (which building the video meant could not be told). No page failed. Not checked: interiors; the Saenger's visiting hours on the theatre's own page (only a 2023 news report gives them, so hours are left as not known); the Omni Shoreham's style and brick; what the Baker Ranger Station buildings are used for now; the Register form for First Presbyterian (not digitised at the Park Service).

Hesitations: the Saenger's 1979 form calls the front buff brick, but the Commons photographs show reddish-brown brick, so brick is left as not checked and both are said in the text. The First Presbyterian pin falls on open ground beside what is probably the church; left at site precision. The Omni Shoreham rests on Wikipedia alone.

## Leads
| Place | Where | What is known | What is missing |
|---|---|---|---|
| Garten Verein Pavilion | Galveston, TX (29.292778, -94.794722) | Register 77001444, State Antiquities Landmark | No article; nothing read yet |
| Trinity Protestant Episcopal Church | Galveston, TX (29.302222, -94.791944) | Register 79002946 | No Wikipedia article under that title; nothing read yet |
| Reedy Chapel AME Church | Galveston, TX (29.3, -94.788611) | Register 84001717 | Nothing read yet |
| Congregation Beth Jacob | Galveston, TX (29.2986, -94.7929) | 1931 synagogue, Register 2024 (Wikipedia) | Service times, a look at the pin |

## Tips
- leadq.py refuses a reason that contains a street number such as "500 S Mulberry": it reads 500 as an HTTP error. Write the street without its number.
- Texas Register forms are not at the Park Service for older listings; the Texas Historical Commission atlas (atlas.thc.texas.gov/Details/<id>) gives the marker text and reads with page.py.
