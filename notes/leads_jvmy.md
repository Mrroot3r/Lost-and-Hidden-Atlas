# leads_jvmy: Leads: an incubator hall, a nail mill, a Pilgrim burying ground and five more
state: Alberta, Colorado, Connecticut, Massachusetts, Minnesota, Quebec, Vermont
region: ab, co, ctsw, mn, qc, south, vtn
date: 2026-12-05
places: 8
file: data_leads_jvmy.py

## What this batch is
A scheduled leads run: twelve leads from `leadq.py next 12`, all settled. Outcomes: 8 added, 0 onmap, 2 gone, 0 dropped, 2 nosource, 0 later. Added: the Wonderland amusement park's Infantorium in Minneapolis (Wikipedia, MNopedia, HMdb marker), the Tremont Nail Factory in Wareham (Wikipedia, MassDevelopment and its 2017 vision plan, The Wareham Week), the Myles Standish Burial Ground in Duxbury (Wikipedia), the Swanton covered railroad bridge site and its 1902 trail bridge (Wikipedia, Swanton Historical Society, Trail Finder), the Mount Royal Hotel / Les Cours Mont-Royal in Montreal (Wikipedia), West High School in Denver (Wikipedia, Denver Architecture Foundation), the Second National Bank of New Haven at 129 Church Street (Historic Buildings of Connecticut, I Love New Haven, KBA Architects) and the Ukrainian Catholic Church of Spasa (Muskalik) near Mundare, Alberta (Canadian and Alberta Registers, National Trust for Canada, Grant's Tracks). Gone: the Andrews Hotel, Minneapolis (Hennepin County Library blog: imploded January 16, 1984; another blog says 1986) and the early First Baptist Church buildings in Austin (THC marker: razed 1970). Nosource: the Brush Electric Light Company plant in Buffalo (only that it stood on Ganson Street in 1881) and the Holy Martyrs church and Coaker gravesite at Port Union (no position in any source; both already described in `port-union-factory`). Not checked: hours anywhere (Les Cours Mont-Royal has no page of its own found; Duxbury cemetery hours), parking except Wareham, interiors. Pages that failed: Star Tribune (429), the UMN archives page (202), wgrz.com from the shell (read with the web fetch tool instead), The Wareham Week (403 from the shell; read with the web fetch tool), archipedia (connection reset), outhistory.org (bot wall).

Where I hesitated: the Spasa church pin was found by eye on the aerial from the Alberta Register's legal land description (NE 36-53-16-W4; a domed cruciform church beside Range Road 160 with cemetery rows to the south); `conf='mixed'` because the Register says 1924 and the National Trust 1925, and its current state rests on a 2017 visitor's blog and a 2021 photo blog mentioning restoration. The Swanton entry is `conf='mixed'` because sources give 1895 and 1898, and no source opened says the trail bridge sits on the covered bridge's own piers. The Second National Bank pin is on the east side of Church Street next to the post office, but which roof is the bank was not settled; its brick is left '?' (the Commons picture is small). The Wareham Week article on ending the developer agreement carries no date. Denver Architecture Foundation calls West High a National Historic Landmark of 1992; that was not repeated in the entry.

## Leads
Places you read about and could not finish. One row each; delete the example row. Leave the table header.

| Place | Where | What is known | What is missing |
|---|---|---|---|
| Holy Martyrs Anglican Church; Coaker gravesite | Port Union, NL | Canadian Register district 10189: Gothic Revival church with twelve memorial windows; marble tomb and bronze bust on a hilltop near the community cemetery | A position for each (not in OpenStreetMap; not picked out on the aerial) and visiting times |

## Tips
- outhistory.org now sits behind a bot wall (Anubis): neither page.py nor the web fetch tool reads it.
- For a church in rural Alberta with only a legal land description: Township Road N0 is the north line of township N-1 and Range Road R0 the east line of range R, so section 36's NE quarter sits in the corner of those two roads; `osmnear.py` finds the two roads and `look.py` at 200 m half-width showed the church.
