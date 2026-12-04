# nb_rmqj: North shore, Madawaska, Miramichi, Kent and Charlotte County, New Brunswick
state: New Brunswick
region: nb
date: 2026-12-04
places: 13
file: data_nb_rmqj.py

## What this batch is
Thirteen provincial, national and local historic places spread across New Brunswick, chosen for the ground the Atlas lacked (the region had 117 places, the thinnest): the north shore (Inch Arran Point lighthouse at Dalhousie, Big Shippagan Light, La Grande École at Saint-Quentin), the Madawaska and upper Saint John valleys (Edmundston's CPR station, Robert Connors Church, the Danish Immigrant Lot at New Denmark), the Miramichi (Augustine Mound, MacDonald Farm, the Opera House, the fish hatchery), Kent County (Richibucto Marine Hospital), Sussex (the ginger ale factory) and St. George (the 1790 Presbyterian Kirk). Each was read from its Canadian Register of Historic Places statement (historicplaces.ca, `page.py --all`); Wikipedia's county lists of historic places gave the Register ids and coordinates. Not checked: the interior of any building, owners, parking, and service or visiting hours. Hours for MacDonald Farm, the New Denmark museum and Metepenagiag Heritage Park came only from web-search snippets (a general season, undated) and are marked `?` or "from a search result". Five pins (Edmundston station, Augustine Mound, MacDonald Farm, Big Shippagan Light, Richibucto Marine Hospital) are `prec='area'`: the Register's point falls in woods, marsh or water on the aerial and nothing could be picked out. Green's Point Lighthouse was dropped because it was already on the map. Brick is `?` for the ginger ale factory and the Opera House (the Register names brick details; the main material is not stated). Left out on purpose: the Mont Saint-Joseph convent at Sainte-Anne-de-Madawaska (1959 International Modern) and Long Eddy Point lighthouse (1966 concrete).

## Leads
| Place | Where | What is known | What is missing |
|---|---|---|---|
| Holy Trinity Anglican Church | Lower Saint Marys, NB (Register id 2713) | 1846 cruciform Gothic Revival church, one of Bishop Medley's first; Register text read this session | A coordinate: no address point for Route 105 |
| Walker Trading Establishment | Youghall Point, Bathurst, NB (47.657, -65.6228) | Provincial protected archaeological site of Commodore George Walker's 1760s post and shipyard (Register 2544) | Anything to see above ground, and whether the public may go |
| Fort Carleton site and Krupp Cannon | Grand Falls, NB | Local Register listings (9627, 9609) | Not researched |
| Presbyterian Kirk and Fort Hill Cannons | St. George, NB | Register 10639 read; the cannons (10630) are 12-pounders in front of the Legion hall | Pictures, service times |

## Tips
- historicplaces.ca place pages read fully with `page.py --all -n 60000` when the id is right; the federal lighthouse listings carry two ids (Inch Arran is 21094, and 9684 is a different record that returns an empty page).
- Before adding a lighthouse, grep `tools/data_*.py` for its name: Green's Point was already on the map under "Letete Passage Light Tower".
- Parks Canada's NHS list on Wikipedia gives usable coordinates, but Register points for woods and marsh sites often fall off the structure; `pincheck` showed it for five here.
