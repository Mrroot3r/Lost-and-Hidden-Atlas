# sc_pdhk: South Carolina: Chester, Horry and Richland counties
state: South Carolina
region: sc
date: 2026-12-01
places: 13
file: data_sc_pdhk.py

## What this batch is
Thirteen places in South Carolina (99 before, 112 after; the state had the fewest places of any, claimed with choose.py --thinnest): in Chester County a c.1750 log inn, a stagecoach inn, a c.1828 planter's house, the 1842 Catholic Presbyterian church, the Great Falls depot and mill theatre and the one-room Lowrys library; in Horry County Buck's Upper Mill Farm with its sawmill stack, Kingston Presbyterian Church and the Conway depot; in Columbia the Robert Mills House, the Richland Cotton Mill and the State Museum in the first all-electric textile mill. Facts come from each place's Register record and nomination form (tools/form.py), Wikipedia raw text, and web search summaries for hours (Historic Columbia, the State Museum). Not checked: anything on the ground, owners now, parking (except the State Museum lot), the interiors, and service times of the two churches (no page of their own was found). Historic Columbia's own pages disagree on tour times; both are in the entry. Pins: the Kingston church's Register point was 5 km off in a housing area, so it uses OpenStreetMap's point; Buck's Upper Mill Farm's point falls on trees by the river and the buildings were not found on the aerial (prec area). Pictures from Commons for four places; none fitted the Conway depot.

## Leads
| Place | Where | What is known | What is missing |
|---|---|---|---|
| Chester Historic District and City Hall and Opera House | Chester, SC | Register listings 72001203 and 73001704; the 1973 form is a scan with no readable text | A readable source for the opera house's dates and use |
| Galivants Ferry Historic District | Horry County, SC | Register 2001; 28 tobacco-farm buildings, a grist mill and a c.1922 filling station (Wikipedia) | A source for what the public can see and the store's hours |
| Confederate Printing Plant | Columbia, SC (33.99806, -81.04472) | 1864 Greek Revival brick, burned by Sherman's army in 1865 and rebuilt, now a grocery and condominiums (Wikipedia) | Pin check and a source for what is visible |
| Conway Residential Historic District, Burroughs School | Conway, SC | Register listings 10000166, 84002047 | Forms not read |

## Tips
- tools/start.py "Columbia, South Carolina" lists vanished places and clay pits but few buildings; tools/gaps.py sc "<County>" with form.py gave the batch quickly.
- Register forms from the 1970s (Chester City Hall, Hampton-Preston, Columbia Mills) are scans with only a few hundred characters of text: use Wikipedia for those.
- The State Museum's plan-your-visit address 404s; a web search limited to scmuseum.org returned the hours page.
