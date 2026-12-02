# nm_fhtq: New Mexico: Colfax and Dona Ana counties, ovens, mansions, missions and a timber bridge
state: New Mexico
region: nm
date: 2026-12-02
places: 12
file: data_nm_fhtq.py

## What this batch is
Twelve places in two New Mexico counties, picked from the National Register listings the Atlas lacked (tools/gaps.py): in Colfax County the Catskill charcoal ovens, the Dorsey Mansion, three buildings in Springer (the Mills House, the Cowan livery stable and the old courthouse, now the Santa Fe Trail Museum), Villa Philmonte near Cimarron and Eagle Nest Dam; in Dona Ana County the Rio Grande Theatre in Las Cruces, the adobe churches at Dona Ana and La Mesa, the timber bridge at Radium Springs and the Bentley store in Organ. Facts come from the Park Service's records and nomination forms (tools/form.py), Wikipedia (tools/wiki_raw.py) and the Rio Grande Theatre's own page. Pins were checked on the aerial and the LiDAR sheet with the pin check.

Not checked: anything on the ground; present condition of the Catskill ovens, the Dorsey Mansion and the bridge; owners of most places; parking for all; hours for the Springer museum and Villa Philmonte (their pages gave 404 or could not be read, so both say hours are not known); Mass times for both churches; interiors. The Dorsey Mansion pin and the Springer courthouse pin mark an area or a block (the courthouse's Register and Wikipedia points are 15 km north of Springer, an error; the street-address point lands on the road). Red brick: Catskill ovens recorded as red from the aerial and Wikipedia's word "brick"; the two churches left "?" because their brick (arch trim, parapet coping) has no stated colour.

## Leads
| Place | Where | What is known | What is missing |
|---|---|---|---|
| Raton Armory, Kearny, Columbian, Longfellow schools and Raton Junior-Senior High | Raton, NM (36.895, -104.443) | National Register records 96000259 to 96000263 (1996) | Forms read; styles not checked (some may be modernist), and no source for access |
| Original Townsite and Downtown Historic Districts | Raton, NM (36.899, -104.439) | Register 08000230 and 77000923 | A building-by-building source for the best of the street |
| Maxwell-Abreu and Martinez Houses; Casa del Gavilan; The Ring Place | Cimarron, NM area | Register 93000253, 100001882, 88001054 | Forms not opened |
| Point of Rocks Historic District | near Springer, NM (36.423, -104.156) | Register 94000328 | Form not opened; Santa Fe Trail landmark |
| Immanuel Lutheran Church; St. John's Methodist Episcopal Church | Springer and Raton | Register 15000026 and 78001814 | Forms not opened |
| Mesilla Plaza, La Mesilla Historic District, Armijo House, Hadley-Ludwick House, Branigan Library, Green Bridge | Las Cruces and Mesilla, NM | Register records on tools/gaps.py nm "Dona Ana"; the Green Bridge is a 1902 truss moved to the Farm and Ranch Heritage Museum (Wikipedia) | Forms not opened |

## Tips
- tools/form.py's "Does it still stand?" line is generic: it says nothing about demolition. Only the aerial told me.
- Register coordinates can be badly wrong: the Springer courthouse's is 15 km north of the town. Compare with tools/geo.py for the street address before trusting one.
- philmontscoutranch.org and springernm.com page guesses gave 404; a web search for the page would be the next try.
