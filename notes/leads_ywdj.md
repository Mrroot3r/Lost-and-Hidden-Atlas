# leads_ywdj: Leads settled: a Milwaukee college quad, a lakefront apartment tower and a moved prairie church
state: North Dakota, Wisconsin
region: nd, wi
date: 2026-12-23
places: 3
file: data_leads_ywdj.py

## What this batch is
A scheduled leads run: sixteen leads from `tools/leadq.py next 16`, all settled or put back. Outcomes: 3 added, 3 onmap, 2 gone, 0 dropped, 6 nosource, 2 later, 0 not reached.

Added: the Milwaukee-Downer "Quad" (four Collegiate Gothic college buildings by Alexander C. Eschweiler, 1897-1905, now the University of Wisconsin-Milwaukee), from the 1974 Register form, Wikipedia and SAH Archipedia; the Cudahy Tower (Buena Vista Flats, 1909, Ferry and Clas, with Holabird and Root's 1929 tower), from SAH Archipedia (Buildings of Wisconsin) and Radio Milwaukee; Ladbury Church near Dazey, North Dakota (Kensal's first church of 1899-1900, moved 25 miles by tractor in 1926), from the 2005 Register form, which now reads as text (the lead said photographs only). The Ladbury pin was moved onto the small building seen on the aerial, which agrees with the form's corner coordinates and OpenStreetMap's point. Not checked: any interior, whether Ladbury opens for visitors beyond the events the 2005 form names, campus parking rules at UWM. Pictures: Commons gave the Quad and the Cudahy Tower one each; none for Ladbury.

Onmap: Old City Hall in San Diego, Canemount at Alcorn, and the Schuyler Falls grist mill (turner-grist-mill-schuyler-falls).
Gone: the Philharmonic (Temple) Auditorium, Los Angeles, demolished 1985 (Wikipedia, Hazard's Pavilion); the 1923 Ashley County courthouse at Hamburg, replaced by the 1968-1969 courthouse (courthouses.co, Encyclopedia of Arkansas), year it came down not found.
Nosource: Fonsylvania (its form now reads, but no coordinate can be had: no Register point, unreadable UTM, only "Fisher Ferry Road"); the Milner Hotel in Hartford (no building of that name found); the "Clinton market" in Buffalo (only the Clinton-Bailey market found, whose administration building came down in 2023); Burrus Old Mill Park (pages describe only the new playground park); the Syracuse Northern bridge at Pulaski (the Trestle Pool restoration pages describe an abandoned railroad trestle removed in part in 2023 but never say where); St. John's Lutheran, Elgin (no building date anywhere read).
Later: old Sherman Hospital campus, Elgin (Becker's ASC article on its demolition answered 403); DeWitt County courthouse of 1899, Clinton, Illinois (chroniclingillinois.org reset the connection; nothing else read says whether it came down).

Where I hesitated: the Cudahy Tower is filed as `landmark` (an apartment block fits no other kind). The Syracuse Northern lead may well be the Salmon River "Trestle Pool", but nothing read ties the two together, so it was closed as nosource rather than guessed. Fonsylvania could be added by a session that can place Section 16, Township 14 North, Range 4 East in Warren County and see the house on the aerial.

## Leads
| Place | Where | What is known | What is missing |
|---|---|---|---|
| None | | Every lead handed out was closed or put back in the queue | |

## Tips
- Register forms that earlier notes called "photographs only" may now read as text through `tools/form.py` (Fonsylvania and Ladbury both did): run it again before giving up on such a lead.
- `photo_find.py look` on three places took about four minutes without a Commons login; run it in the background from the start.
