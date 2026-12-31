# stclair_il_rqzc: Illinois: St. Clair County
state: Illinois
region: il
date: 2026-12-31
places: 24
file: data_stclair_il_rqzc.py

## What this batch is
24 places in St. Clair County, Illinois (East St. Louis, Belleville, Cahokia, Millstadt, O'Fallon, Mascoutah, Lebanon, Freeburg, New Athens, St. Libory). Sources: National Register nomination forms, the state's HARGIS survey cards, Wikipedia and a few news and parish pages. Each pin was looked at on an aerial (mostly 2025 or 2026; McKendree's is 2022). Not checked: anything on the ground, most present uses, museum hours, whether the Bothwell Chapel spire still stands, and who owns the two parking lots given. 14 places have a picture chosen.

## Leads
| Place | Where | What is known | What is missing |
|---|---|---|---|
| Marissa Academy | Marissa, IL | Register listing 94001267 | No building seen at the address on 2023 to 2025 aerials; a museum fire is hinted |
| St. John Evangelical Church, First Presbyterian, St. George Episcopal | Belleville, IL | HARGIS survey records | A look at the aerial and a dated source |
| Holy Childhood Church and First National Bank | Mascoutah, IL | HARGIS survey records | The same |
| West Side Engine House, 30 N 12th St | Belleville, IL | Stands on the aerial | A source for its date |
| Haun & Menges building, 518 Missouri Ave | East St. Louis, IL | Survey record | Not confirmed standing |
| Mt. Hope Cemetery tombs; the water purification plant | Belleville; East St. Louis, IL | Survey records | Sources |

## Tips
- Many 1970s survey buildings are gone, above all in East St. Louis (Scottish Rite Temple, St. Regis, St. Henry's, First Baptist, First National Bank) and Belleville (Harrison Mills, the smelting furnace, the depot at 730 Scheel).
- HARGIS points often sit on street corners; tools/geo.py address points settle them.
- A second batch is worth it (Belleville, Lebanon and Mascoutah churches and downtown blocks, and the Register districts).
- tools/export.py stops with an AttributeError on a place that has th= and no thn=. Give both until the tool is fixed.
