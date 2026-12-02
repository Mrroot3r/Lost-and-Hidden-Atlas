# qc_ntzr: Outaouais, Lanaudière, Montérégie, Eastern Townships, Chaudière-Appalaches, Bas-Saint-Laurent and Lac-Saint-Jean, Quebec
state: Quebec
region: qc
date: 2026-12-01
places: 13
file: data_qc_ntzr.py

## What this batch is
Thirteen standing national historic sites in parts of Quebec the map had little of: Symmes Hotel (Aylmer, Gatineau), Joliette Court House, Trestler House (Vaudreuil-Dorion), Governors' Cottage (Sorel), Havelock Township Hall, Powerscourt Covered Bridge (Elgin), L'Isle-Verte Court House, Étienne-Paschal Taché House (Montmagny), Joly de Lotbinière Estate (Sainte-Croix), Joffre Roundhouse (Charny), the Saint-Joseph-de-Beauce institutional ensemble, Roberval Town Hall and Bolton-Est Town Hall. Claimed with `choose.py --claim --thinnest` (Quebec, 97 places before). Facts come from each place's statement on historicplaces.ca (read with page.py from the cached HTML), coordinates from Wikipedia's list of national historic sites in Quebec as raw text, and the Domaine Joly front page. Not checked: hours and owners for all but the ones the statements give (Trestler Foundation, town of Sorel, public ownership of the Joly estate); parking; interiors; brick colour (no source or picture opened, so brick is "no" only where the statement describes wood or stone, otherwise "?"). Pins were looked at on the aerial: all sit on or beside the building named; the Joly pin is in the grounds, not on the house. Pictures: twelve from Commons, none fit Trestler House.

## Leads
| Place | Where | What is known | What is missing |
|---|---|---|---|
| Magog Textile Mill | Magog, QC (45.2625, -72.1411, Wikipedia) | National historic site, 1883, the only 19th-century cotton mill in Canada doing the whole process | The Register id on Wikipedia's list did not open; no statement read |
| Arvida Historic District | Saguenay, QC (48.4333, -71.1833) | Company town for aluminium, 1925 | Register id from the list was wrong; no statement read |
| Beauharnois Power Development | Beauharnois, QC (45.3142, -73.9103) | Hydro plant begun 1930 | Statement not read; check style before adding (Art Deco is fine, modernist is not wanted) |
| Granada Theatre | Sherbrooke, QC (45.4022, -71.8911) | 1929 Spanish Revival atmospheric theatre | Statement not read |
| Fort Richelieu, Fort Crevier, Acton Vale and Berthier stations, Chicoutimi trading post, Macdonald summer residence | Quebec | On Wikipedia's national-sites list | Register ids on the list were wrong for these; search historicplaces.ca by name |

## Tips
- Wikipedia's list of national historic sites in Quebec gives the Register id in each row, but several ids are wrong (they open a search page): about half of the rows I tried worked. Search historicplaces.ca by name for the rest.
- `page.py` prints only the matching sentences of a Register page; the cached HTML in research/pages/ holds the full statement and was easy to read with a few lines of Python.
- Most operators' own sites (Trestler, Symmes, Bolton-Est) could not be reached from the shell, so hours stay "not checked".
- The Auberge Symmes in Aylmer is run as a museum (Commons calls it the Symmes Inn Museum); a later session could look up its hours.
