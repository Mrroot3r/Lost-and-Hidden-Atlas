# leads_shzx: Leads: a Utah stage stop, Victoria PEI, a Kauai heiau and four more
state: Hawaii, Kansas, Missouri, New York, Pennsylvania, Prince Edward Island, Utah
region: adk, hi, kcmo, ks, pae, pe, ut
date: 2026-12-08
places: 7
file: data_leads_shzx.py

## What this batch is
A scheduled leads run: sixteen leads from `tools/leadq.py next 16`, all settled. **7 added, 2 onmap, 4 gone, 3 nosource, 0 dropped, 0 later, 0 not reached.**

Added: Kimball Stage Stop near Park City (Register form 71000855 read as text, Summit County's own history page, Wikipedia); the Merrill-Magee House in Warrensburg, now The Bond 1786 (Park Service record, Wikipedia, Warren County EDC, Glens Falls Business Journal and Saratoga Living of 2021); St. John's Lutheran Church on West Orange Street, Lancaster (Lancaster Streetscape, which quotes Our Present Past, 1985); the Studna Garage Building in Kansas City's River Market (Missouri's copy of the 2006 Register form); Leasure Hall at Kansas State University, built as the college's veterinary building (the university's building page); Holoholokū Heiau and the birthstones of the Wailua complex on Kauai (National Park Service page, Hawaii State Parks page for hours and fees, Wikipedia), a heiau in a state park whose managers invite visitors; and Main Street in Victoria, Prince Edward Island, as one `town` entry (three Canadian Register records and Wikipedia).
Onmap: Mordington (mordington-frederica) and Ashcroft Manor (ashcroft-manor-ranch). Gone: the West End Trust Building, Philadelphia (Philaphilia blog: razed 1930); the Bijou Theatre, Milwaukee (Cinema Treasures: demolished, year not given); the American Life Insurance Building, Philadelphia (Encyclopedia of Greater Philadelphia; Philly Bricks: razed 1961); the Rensselaer Iron Works, South Troy (Lost Landmarks of Troy: last building demolished after a fire in May 2008). Nosource: the "Central Savings Bank" of a Denver video (the likeliest match, the Central Bank Building at 15th and Arapahoe, was torn down after a demolition permit of 1989, but no source names it Central Savings); St. Luke's Hospital, Cedar Rapids (a working modern hospital, no early building described); the Flatbush Theatre, Brooklyn (only Cinema Treasures, which says closed in 1952 and made a carpet store; nothing on what the front shows now).

Not checked: nothing on the ground; no place's hours except the Wailua park's; whether The Bond 1786 is still trading (its web site now carries casino spam, so it may have lapsed); whether St. John's Lutheran still holds services; parking for the heiau, the church, the Studna garage and Warrensburg. The Holoholokū pin marks the area from the Park Service's directions (about 300 yards northwest of Routes 56 and 580); the heiau could not be seen under the trees, and the Commons photograph of it was taken about 200 m from the pin. Brick from pictures: Studna Garage red brick (Commons, 2015); Leasure Hall stone; the Lancaster church has pressed-brick sides of a colour no source gives, left `?`.

Where I hesitated: the Manhattan "veterinary building" video lead was taken to mean Leasure Hall, the building the college put up for veterinary medicine in 1908; the video may have shown an earlier one. The Denver lead was closed as nosource, not gone, because the match was not proved. The Wailua lead also named Kukui Heiau; only Holoholokū was written up.

## Leads
Places you read about and could not finish. One row each.

| Place | Where | What is known | What is missing |
|---|---|---|---|
| Poliʻahu Heiau and the Wailua bellstone | Kuamoʻo Road (Route 580), across from ʻŌpaekaʻa Falls, Wailua, Kauaʻi | National Park Service page on the Wailua Complex of Heiaus: a luakini heiau of just over an acre on the bluff, with the bellstone nearby; in Wailua River State Park | A pin and the park's parking for that section |
| Hikinaakalā Heiau and Hauola place of refuge | North end of Lydgate Beach Park, Wailua, Kauaʻi | National Park Service page: at the end of Nalu Road past the beach pools | A pin on the aerial and the county park's page |

## Tips
- `photo_find.py look` on five places runs past the two-minute shell limit; start it with nohup as PROMPTS.md says.
- Lancaster Streetscape (lancasterstreetscape.com) reads in full with `page.py` and gives architect and date for Lancaster's stone churches.
- Missouri's state copy of a Register form (`form.py`) gave the whole Studna Garage text where the Park Service had only a placeholder.
