# leads_pxek: Leads: a Yale dormitory, a college on a bluff, a stone library, a church that came through the bombing, a carpenter's house and Yuquot
state: British Columbia, Connecticut, Delaware, Iowa, Oklahoma
region: bc, ctsw, de, ia, ok
date: 2026-12-08
places: 6
file: data_leads_pxek.py

## What this batch is
A scheduled leads run (December 8, 2026) handed 16 leads by `leadq.py next 16`. Outcomes (in `tools/lead_pxek.py`): 6 added, 3 on the map already, 3 gone, 2 dropped, 2 nosource, 0 later; none left untouched. Added: Welch Hall at Yale (Wikipedia), the Marycrest College campus in Davenport (Wikipedia on the Register district), McFarlin Library at the University of Tulsa (the library's own history and hours pages, GTR Newspapers), First Methodist Church in Oklahoma City (HMdb's two marker texts, Retro Metro OKC; brick and the "First Church" sign from 2023 Commons photographs), the Moore House at Smyrna, Delaware (Register record and form of 1982), and Yuquot (Friendly Cove) on Nootka Island (Parks Canada's register entry, the Mowachaht/Muchalaht First Nation's own page, which welcomes visitors and points to landing fees, and the MV Uchuck III's page for the sailings). Dates recorded for McFarlin (ground May 3, 1929, dedicated June 1, 1930) and First Methodist (dedicated 1904). Pins were looked at on the aerial and moved onto the building for Welch Hall, McFarlin (OpenStreetMap), First Methodist (OpenStreetMap) and Yuquot (village clearing, `area`). NOT checked: anything on the ground; whether the public may walk into Yale's Old Campus; who now worships in the Oklahoma City church and when (HMdb 2021 named a tenant, a 2023 photograph shows a "First Church" sign); Yuquot's fees (the Explore Nootka page was not read) and which building in the clearing is the church; Moore House only from the 1982 form and an aerial that shows a house there among trees; brick at Moore House is '?'.

Closed without a place: Eudowood Sanatorium (gone, Towson Place shopping centre; no demolition year in the source, so no `--lost`), old Erie City Hall (gone in the 1960s, Erie History blog), the old Los Angeles Polytechnic High School building (replaced 1935, Trade-Tech campus plan EIR of 2003), Kodak Park (dropped: a working industrial park with no named surviving early building), the Cleveland School cafeteria in Arkansas (dropped: a small plain vacant frame building), Trojan Hook and Ladder No. 3's house in Troy (nosource: the 1889 history gives only "a brick engine-house on State Street"), Cowesett Pound in Warwick (nosource: OpenStreetMap's point falls on a driveway in front of a house and neither the aerial nor the LiDAR shows the pound; no owner or access found).

Hesitations: Marycrest takes in plainly modern halls of the 1950s and 60s; it was added for the 1888 Petersen house, the 1910 Struck house and the 1939 Collegiate Gothic Upham Hall, and the text says the later halls are modern. Moore House is a private frame house; added because the form describes an unusual plan, intact outbuildings and a carpenter's showpiece, not just its age. Yuquot is reserve land: added only because the First Nation's own page invites visitors.

## Leads
None: every lead handed out was settled (Cowesett Pound is closed as nosource in the outcome file, with what is missing).

| Place | Where | What is known | What is missing |
|---|---|---|---|

## Tips
- `leadq.py done ... gone --lost` will not take a decade ("1960s demolished"); when a source gives only a decade, leave `--lost` off and put the decade in the reason.
- `photo_find.py look` on four places took about six minutes without a Commons login; run it in the background from the start.
- For a campus building, an address lookup lands on the street; OpenStreetMap (`nom.py "<building>, <town>"`) had both the Tulsa library and the Oklahoma City church on the building.
