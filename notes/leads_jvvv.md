# leads_jvvv: Leads settled: a Flagg library, a Louisville vaudeville house, a Brooklyn church, a prairie grotto and a Tory fort
state: Kentucky, New Hampshire, New York, South Dakota
region: cat, ky, nhs, nyc, sd
date: 2026-12-12
places: 5
file: data_leads_jvvv.py

## What this batch is
A scheduled leads run (`leadq.py next 16`). Sixteen leads handed out, all sixteen settled: 5 added, 2 onmap, 4 gone, 0 dropped, 5 nosource, 0 later, none left untouched. Added: Sheldon Library at St. Paul's School, Concord NH (the school's own pages); the Walnut Street Theater (Scoop Theatre), Louisville (the 1978 Register form via `form.py`, Cinema Treasures, Wikipedia's list of Louisville theatres); Union United Methodist Church, Crown Heights, Brooklyn (Historic Districts Council's Six to Celebrate, Brownstoner); St. Martin's Catholic Church and Grotto, Oelrichs SD (the Register nomination text and Wikipedia); the Old Tory Fort site on Kaaterskill High Peak (John P. O'Grady's 2018 essay quoting the Beers county history and a 1976 survey map, and Catskill Mountaineer's route page). Onmap: Fort Mears / Dutch Harbor and the Storz brewery (chimney entry). Gone: Fort Qu'Appelle Indian Hospital (Wikipedia: demolished, no year), the Bannister Federal Complex (NNSA and OSHA pages: all 76 buildings demolished; the aerial shows new warehouses), the Oklahoma Club in Oklahoma City (Retro Metro OKC: Tivoli Inn, demolished 1979), Captain John Young's "cottage" in Atlantic City (taken to be his house on the Million Dollar Pier, demolished 1953 per Wikipedia's ACX1 Studios article). Nosource: Cordray's Opera House, Portland (only "opened 1889"); the Manhattan, Kansas college dairy building (cannot tell which building); the Shepherd and Teague real estate office, Fresno (nothing found); the Bailey Family Farm, Lee's Summit (nomination read, but the aerial shows the tract graded and nothing says what survives); St. John's Academy, Wichita (nothing found). Not checked: service times at Union UMC (the UMC.org listing answers 403); any interior; Forest Preserve rules for the Tory Fort (no DEC page read); the present state of St. Martin's since its 2005 listing; which building on the Oelrichs corner is the church (pin is Wikipedia's point, `prec='site'`). The Tory Fort pin is OpenStreetMap's mapped ruin, unseen under trees; its trailhead point is the DEC lot Catskill Mountaineer gives. Walnut Street Theater is `conf='mixed'` because sources differ on when it turned to films (1913 trade notice vs. Wikipedia's 1930) and on Eberson as architect (neither confirms; left out of `arch`).

## Leads
| Place | Where | What is known | What is missing |
|---|---|---|---|
| Bailey Family Farm Historic District | SW corner of Bailey and Ranson Rds, Lee's Summit, MO (38.8945, -94.3410) | Nomination (mostateparks.com 2025 PDF, via `form.py 06000537`): 1914-15 Prairie School house, 19th-c. corn barn and granary, 1940s dairy barn | Whether anything survives the grading the aerial shows; someone on the ground |

## Tips
- `leadq.py done ... gone --lost` refuses a value with no year ("demolished"): leave `--lost` off when the source gives no year rather than estimating one.
- campushistory.sps.edu (St. Paul's School) cannot be reached from the shell; the school's main site sps.edu reads fine with `page.py` and its strategic-plan pages carry building histories.
- Retro Metro OKC (`retrometrookc.org/downtown-hotels/`) reads in full and gives the fate of many lost downtown Oklahoma City buildings.
