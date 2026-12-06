# leads_nfdq: Leads: a Finnish church, a mountain schoolhouse, a Carolina school, a college hall, a railroad ghost town and a church front
state: California, New Jersey, New Mexico, Rhode Island, South Carolina, South Dakota
region: ca, njn, nm, riprov, sc, sd
date: 2026-12-06
places: 6
file: data_leads_nfdq.py

## What this batch is
Twelve leads from the queue (`leadq.py next 12`), settled as: 6 added, 0 on the map already, 2 gone, 2 dropped, 1 nosource, 1 later (outcomes in `tools/lead_nfdq.py`). Added: the Old Finnish Lutheran Church in Lead, SD (Register form and the HMdb marker, which say it was moved again in 1994 to West Main Street; the form gives 1891, the marker 1889, so conf='mixed'); the Sierra City School, CA (LocalWiki and the owner's blog; the Register text is still a placeholder); the Burroughs School in Conway, SC, now the Horry County Museum (Register form, Wikipedia, the county's pages; the museum's own site and the county's page give different hours, both are in the hours row); Sayles Hall at Brown (Wikipedia, Brown 250, the chaplains' organ page); Steins, NM (Wikipedia, Legends of America updated 2026, Gribblenation 2018; private, look-only); the Wickliffe Presbyterian Church facade in Newark (Wikipedia and NJIT's Newark database both say only the freestanding front wall was kept; conf='mixed', not seen on the aerial). Gone: the AOUW Temple in Portland (demolished 2017) and the Whittle Music building in Dallas (demolished 1965). Dropped: Postville Courthouse (row says a replica, left out on purpose) and First Presbyterian Fort Worth (present church opened 1956; nothing older found). Nosource: "Canal Bank" in New Orleans (several bank buildings; no telling which). Later: the Whiting Hotel, Traverse City (TADL history page refused the shell; the two newspaper pages read give no address).

Not checked: anything on the ground; whether Steins can still be seen from the road (last first-hand account 2012); whether the Wickliffe facade still stands (the aerial does not show it); the Finnish church's opening times and present use; Sayles Hall's interior opening; the Burroughs School pin sits on Main Street beside the school, not on the building. Brick is '?' for Steins and Wickliffe. Hesitations: Wickliffe (one encyclopedia and one university database, neither dated; added as a ruin with the pin as area only), Steins (private, access from the road from a 2012 visit), Fort Worth (dropped rather than nosource because the only building at the address is the 1956 church).

## Leads

| Place | Where | What is known | What is missing |
|---|---|---|---|

## Tips
- `facts.py set` refuses a "how" that is one word ("LocalWiki"): give the source and what it says.
- Each side tool (lead, facts, pics, built) picks its own four letters in one workspace, so the files in one pull request carry different letters; that is expected.
