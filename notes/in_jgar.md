# in_jgar: Indiana: Orange County
state: Indiana
region: in
date: 2026-12-29
places: 22
file: data_in_jgar.py

## What this batch is
First batch for Orange County (Paoli, French Lick, West Baden Springs, Orleans): every missing National Register listing with a
building to see, plus the state county survey (numbers 117-) and two old bridges and a tunnel. Read through tools/form.py, the
survey's report pages, the pages of the county historical society and the French Lick railway, and news and blog pages.
Every pin was looked at on the February 2025 leaf-off state aerial. Not checked: anything on the ground, the inside of
any building, current use of the Homestead, Dixie Garage, Mineral Springs Hotel and Beechwood, and train dates (the
railway page read was a stored copy showing 2025 dates). Ten places have no free picture.

## Leads
Places you read about and could not finish. One row each; delete the example row. Leave the table header.

| Place | Where | What is known | What is missing |
|---|---|---|---|
| First Baptist Church (stone, 1911) | West Baden Springs (38.56524, -86.61355) | Survey 117-226-23027: Romanesque stone church with a bell tower, Broadway and Poplar | A second source and a free picture |
| Orange County Bridge 31 over Lost River | 38.62377, -86.55899 | Iron truss, 1900, survey 117-226-10025; in the federal bridge inventory; seen standing on the 2025 aerial | Builder and history |
| Orange County Bridge 18 over Lost River | 38.61206, -86.59867 | Iron truss, about 1885 (inventory says 1894); seen standing | History |
| Wallace Farm | 6828 SR 337, Orleans (38.65657, -86.42362) | c. 1880 I-house with a rare latticework porch, survey 117-416-05028; standing | A ground picture |
| Orangeville School and Methodist Church | 38.6316, -86.5563 | Both c. 1910, survey 117-238-10019 and -10024; school has a belfry | A second source |
| Orleans Methodist Episcopal Church | 38.66186, -86.45434 | 1914 brick church with a tower, survey 117-416-06085, in the Orleans district | A second source |
| Mount Airie | 1082 Taggart Lane (38.57343, -86.63687) | 1929 brick mansion, survey 117-276-20030; standing | Who built it |
| French Lick Southern Railroad freight depot | 38.55671, -86.61771 | c. 1915 blond brick, survey 117-226-27004 | A look at whether it still stands |
| West Baden hotel outbuildings | 38.567, -86.618 | Garage and stable, powerhouse chimney, Hygeia and Apollo spring pavilions, survey 117-226-22009 to -22017 | Whether to add them beside the hotel entry |
| George Apple Log House | 38.4804, -86.50193 | Survey 117-249-45005 | Nothing there on the 2025 aerial: looks gone |

## Tips
- The survey's Burton Tunnel point is over the middle of the hill; the OpenStreetMap "Burton Tunnel" line gives both mouths.
- Two different First Baptist Churches stand 180 m apart in West Baden: the listed one (1920, frame) is at Elm and Sinclair.
- The Register point for Lynd School is in a field; the school is at 38.56722, -86.32724 on North Lynd Road.
- Nyttend's public domain Commons pictures cover most listings; the one of Newberry Meeting House carries a West Baden position, so
  photo_find.py does not offer it for that place (add it to research/photofind_<id>.json, then `set`).
- The county historical society (historicorangecounty.org) and frenchlick.com read well; equipmentworld.com answers 403.
