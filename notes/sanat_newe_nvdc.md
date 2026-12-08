# sanat_newe_nvdc: Tuberculosis sanatoriums, Connecticut, Rhode Island, Massachusetts, Vermont, New Hampshire
state: Connecticut, Massachusetts, New Hampshire, Rhode Island, Vermont
region: bos, cte, nhw, nshore, riprov, vtc
date: 2026-12-08
places: 7
file: data_sanat_newe_nvdc.py

## What this batch is

Seven New England tuberculosis sanatoriums with something left to see, none on the Atlas before: the Seaside Sanatorium at Waterford, Connecticut (Cass Gilbert's children's heliotherapy hospital, empty in Seaside State Park); the Rhode Island State Sanatorium at Wallum Lake (Zambarano unit of the Eleanor Slater Hospital); in Massachusetts the Boston Consumptives Hospital in Mattapan (now Mattapan Heights housing), Bancroft's Castle on Gibbet Hill in Groton (a stone ruin that was a private TB rest hospital in the 1920s), and the Sharon Sanatorium (later the Kendall Whaling Museum, now the Trustees' archives); the Vermont Sanatorium at Pittsford (Vermont Police Academy); and the New Hampshire State Sanatorium at Glencliff (Glencliff Home). Maine has none: the one candidate building found (the 1955 Young Surgical Building at Fairfield, listed in the Register) could not be checked for style, and the rest are leads. Sources: Wikipedia; the Register records and forms for The Seaside (95001007) and the Boston Consumptives Hospital (01001557); CT DEEP's Seaside planning page and CT Mirror (2024); SAH Archipedia (the Foley; the Vermont Sanatorium); Trinity Financial and the Boston Preservation Alliance on Mattapan Heights; Groton Trails and Atlas Obscura on Bancroft's Castle; the Trustees and Buildings of New England on Sharon; Rhode Island's survey of state-owned historic property, the state facilities office, NRI Now and the Living New Deal on Wallum Lake; the Vermont Criminal Justice Council and a 2018 legislative fact sheet on Pittsford; Cow Hampshire and Dartmouth Medicine (2003) on Glencliff. Every pin was looked at on the state aerials (Seaside moved onto the hospital, Boston onto the main building). Not checked: whether any Seaside building has been pulled down since the state's 2025 update; which Wallum Lake buildings in the state survey still stand, and which block at Glencliff and at Mattapan is the original; red brick everywhere (sources say "brick" without a colour, except the Boston power house); park hours at Seaside and Gibbet Hill; whether the Sharon building is the 1891 sanatorium or the 1916 children's pavilion (sources differ, both given).

## Leads

| Place | Where | What is known | What is missing |
|---|---|---|---|
| Young Surgical Building, Central Maine Sanatorium | Fairfield, ME (Register 100006674; list point 44.6063, -69.5997) | Built 1955, the only building Maine put up solely for TB surgery; listed with the boiler house; the sanatorium ran 1935–1970 (opened as Chase Memorial about 1910); part later the Pleasant Heights nursing home, closed 2001 | Style (may be mid-century modern), materials, owner, which building on the aerial |
| Western Maine Sanatorium | Hebron, ME (Greenwood Mountain) | Opened 1904, last patient June 24, 1959; Sun Journal: crumbling buildings, foundations, a water tower and the ball field clearing remain, the state owns most of the land, the superintendent's house was restored privately | Position, which state agency owns it, whether the public may walk there |
| Northern Maine Sanatorium | Presque Isle, ME (Reach Road) | Founded 1919, opened October 1920, closed June 30, 1961; the Observer says its buildings are now apartments; a UMPI page calls a 1919–1960 hospital building Presque Isle City Hall | Which buildings, a position; the two sources may describe different buildings |
| Undercliff Sanatorium | Meriden, CT | 1910 children's sanatorium, later Undercliff State Hospital; partly demolished from 2013; Wikipedia says the public is barred from the grounds | Whether anything can be seen from a public road |
| Plymouth County Hospital annex (Cranberry Specialty Hospital) | 266 High Street, Hanson, MA | Dedicated May 31, 1919; main building demolished 2016–March 2017; the annex (by 1922) is used by the Hanson Food Pantry and the county beekeepers | Which building on the aerial is the annex |
| Westfield State Sanatorium (Western Massachusetts Hospital) | 91 East Mountain Road, Westfield, MA | Opened 1908 (Asylum Projects: established 1908, opened 1910); new PWA building 1936–37, cost $1,002,217; TB care ended 1974 (Clio) or 1962 (Asylum Projects) | Style of the 1937 building, whether the original building survives |
| Lakeville State Sanatorium | Lakeville, MA | Opened 1910, closed 1993, site sold 2002; VHB reports a warehouse redevelopment | Whether anything old is left |
| Caverly Preventorium | Pittsford, VT, just west of the Vermont Sanatorium | Built 1922 by the Proctor family and others; SAH Archipedia says abandoned after the war | Whether it stands |
| Middlesex County Sanatorium | Waltham/Lexington, MA | County TB hospital from the 1930s to 2001, redeveloped as condominiums (Wikipedia) | Whether old buildings were kept |
| Barnstable County Sanatorium | Pocasset (Bourne), MA | Opened 1918; many buildings demolished in 2003 for assisted living (Wikipedia) | Whether any 1918 building remains |

## Tips

- From this workspace the shell could not connect to portal.ct.gov, grotontrails.org or preservation.ri.gov (page.py "Max retries exceeded"); the web fetch tool read all three (portal.ct.gov redirects to ctparks.com).
- tools/built.py and tools/facts.py write to the workspace's own letters (here built_ywtb.py and facts_ekwh.py), not the batch's; a helper given other letters has to rename the files afterwards, and helpers sharing one workspace would all write the same file.
- Rhode Island's survey of state-owned historic property (preservation.ri.gov, survey_pdfs/state_owned.pdf) describes each building at state institutions with dates and architects: useful for the Pastore and Zambarano campuses.
- Wikipedia's "List of sanatoria in the United States" gives exact article titles (Boston Consumptives Hospital redirects to Boston Sanatorium; Lakeville State Hospital to Lakeville Hospital; Seaside is "The Seaside (Waterford, Connecticut)").
