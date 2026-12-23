# lpold_lfc: Oldest buildings, New Jersey and Maryland, the last ones
state: Maryland, New Jersey
region: md, njc, njn, njs
date: 2026-12-23
places: 7
file: data_lpold_lfc.py

## What this batch is
Seven places, the last ones missing from Wikipedia's lists of the oldest buildings of New Jersey and Maryland. Maryland (4): the Bayly House in Cambridge, and three houses of the Lower Deer Creek valley in Harford County (Cox-Davis-Barnes, Preacher, Hopkins-Hall). New Jersey (3): the Relief Fire Company with its first firehouse in Mount Holly, Garretson Forge and Farm in Fair Lawn, and the Spermaceti Cove lifeboat station of 1849, now at the Twin Lights. Of the 55 names handed out, 43 were on the Atlas already. Read: the National Register forms for the Deer Creek valley, Mount Holly and the Garretson house; the Maryland Historical Trust's files on the Cox-Davis-Barnes and Preacher houses; the tree-ring laboratory's Maryland page, the Harriet Tubman Byway, Visit Dorchester and a University of Maryland page for the Bayly House; Garretson's own page; Firehouse magazine and the Philadelphia Inquirer for Mount Holly; the U.S. Life-Saving Service Heritage Association and the state marker for the lifeboat station. Where dates disagree the story gives each. Every pin was looked at on the aerial. NOT checked: whether the three Harford County houses show from the road (judged from the aerial only); that the list's "Hopkins-Matthews House" is the form's Hopkins-Hall House (same family name, town and date of about 1730, but no source uses the first name); what the Bayly House is built of; whether visitors can see the Mount Holly history room; the Twin Lights' hours; who owns the Garretson farm and where to park; interiors; red brick, except where a form names brick.
## Leads
| Name | Town, State | What is known | What is missing |
|---|---|---|---|
| Deer Park | Ady Road, near Dublin and Forest Hill, MD | Frame house of the Wheeler family; a joist is dated 1741, larger part about 1770, outside remodelled about 1950; fluted pilasters and corner cupboard inside; Catholic services said to have been held there (state file HA-90, Register district 93001143) | Which roof it is: no house number; private, on a hill west of Ady Road |
| Bull-Barrow House | Bel Air (Kalmia), MD | Three-part log and frame house of about 1740 with fine panelling, empty since about 1936, no roof in 1983, "ruinous" in 1993 (state file HA-50) | Whether anything still stands; private, up a farm lane north of Thomas Run Road |
| Worthington House | Shure's Landing, Darlington, MD | gone: about 1740, an Underground Railroad stop under William Worthington; taken for the Conowingo Dam in 1927 and destroyed; foundations could be seen in 1993 (Register form 93001143) | Where the foundations are and whether a public trail passes them |
## Tips
- `python3 tools/page.py https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/93001143.pdf --all -n 400000` gives the whole Lower Deer Creek Valley form: more than a hundred old stone and frame houses, mills and schools, each with address, date and description. It takes about two minutes, so run it in the background.
- This batch settles three older leads: the "Hopkins-Matthews House" (in the lpold_mda note), the "Relief Fire Company's first firehouse" (lpold_njc) and the "1849 life-saving boathouse" (lpold_njb).
- Maryland's county files open through the web fetch tool at https://apps.mht.maryland.gov/medusa/PDF/<County>/<number>.pdf. The file numbered HA-147 holds both the Cox-Davis-Barnes kitchen and house.
- Judged before and left out again, because they are already in the notes: Araby, Kitterman-Buckey Farm and Brooke Place Manor.
- Esri's older "Clarity" aerial shows the Cox-Davis-Barnes roofs; trees hide them on the newest one.
