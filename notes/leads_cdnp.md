# leads_cdnp: Leads settled: Wasatch Academy, Galesburg, Fogo, Brooklyn, Hoosick, Buffalo
state: Illinois, New York, Newfoundland and Labrador, Utah
region: il, nl, nyc, renss, ut, wny
date: 2026-12-04
places: 6
file: data_leads_cdnp.py

## What this batch is
A scheduled leads run: twelve leads from `tools/leadq.py next 12`, all settled (outcomes in `tools/lead_cdnp.py`). **6 added, 2 onmap, 1 gone, 0 dropped, 3 nosource, 0 later.** Added: the Wasatch Academy campus at Mount Pleasant, Utah (Register form 78002690 read as text); Mayo General Hospital / Galesburg State Research Hospital (Northern Public Radio, WGIL's November 2025 report and the Asylum Projects wiki); the Old RC Schoolhouse museum at Fogo (Heritage NL page and the Town of Fogo Island's museum page for the season and hours); Higgins Hall, the old Adelphi Academy, in Brooklyn (Wikipedia's Adelphi University and Pratt Institute articles, the restoration architects' pages); the Stone School House at Hoosick (HMdb's Potter Hill panel and Jane Griswold Radocchia's column); the Buffalo Zoo Entrance Court (Register record and form 13000305, TCLF, the zoo's visit page). On the map already: Pont couvert de Warwick, Bethany Memorial Chapel. Gone: the Louisville Industrial Exposition building (site sold in 1883 for a post office razed in 1943; the Filson's newsmagazine). Nosource: Warde Hall at Mount Mercy (nothing beyond a Wikipedia caption), "University School" in Bridgeport (no building could be identified), Mercy Hospital in Davenport (histories read, nothing on what old building stands). No page failed outright.
Not checked: anything on the ground; parking everywhere except the zoo; who owns the Hoosick schoolhouse and the zoo land; interiors. Hesitations: **Higgins Hall** is `conf='mixed'`: Wikipedia says the academy began at 412 Adelphi Street and moved to Clinton Hill, and that "the building that originally housed" it is now Pratt's, so which building came first is unclear, and no source opened gives its building dates. The Commons pictures' captions say the north wing is the Adelphi Academy of 1869 by Mundell & Techritz and another part was built 1887 by Charles C. Haight; those captions were not used as sources. **The Hoosick pin** was moved onto the small building in the road corner beside Stewart's, which the aerial does not show clearly as stone. **Galesburg** is a 1943 brick army hospital now an office park, wanted as an institution, not a modernist building; its pin marks the complex. Red brick left `?` for Wasatch, Galesburg and Fogo (sources say brick, or a brick chimney, but give no colour and no picture was found); Higgins Hall `yes` from the chosen photograph. No build dates recorded: none of the sources gave a start and finish as such.

## Leads
Places you read about and could not finish. One row each; delete the example row. Leave the table header.

| Place | Where | What is known | What is missing |
|---|---|---|---|
| Mother Borromeo's chapel, Mercy Hospital grounds | Davenport, IA | MercyOne Genesis's history page: the founder, who died in 1874, was buried in a cemetery on the hospital grounds and a chapel was later built over her grave | Whether the chapel still stands, its position and date |
| Buffalo Zoo Reptile House | Buffalo, NY (300 Parkside Ave) | The zoo's page: opened 1942, listed on the National Register; Wikipedia gives 1942 | Whether it is a Brent/WPA design (the Entrance Court form says most of Brent's work is gone), a source on what is original after the 2018 remodel |

## Tips
- HMdb marker pages answered `page.py` again on December 4, 2026 (m.asp?m=290218), after weeks of 403s noted in the guide.
- For a building whose only picture caption gives its dates, a Commons caption is not a source: the text of `photo_find.py look` shows such captions (Higgins Hall's), which are worth chasing to the source they came from next time.
