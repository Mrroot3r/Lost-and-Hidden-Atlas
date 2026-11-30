# qc_wmtd: Quebec: twelve more places across nine regions
state: Quebec
region: qc
date: 2026-11-30
places: 12
file: data_qc_wmtd.py

## What this batch is
Twelve places in Estrie, Centre-du-Québec, Chaudière-Appalaches, Côte-Nord, Bas-Saint-Laurent, Lanaudière, Laurentides and the Capitale-Nationale, taken with `choose.py --thinnest` (Quebec had 85). Each comes from its Canadian Register of Historic Places statement (read with `page.py`; the Quebec-listed ones are in French) plus the Wikipedia "List of historic places in <region>" pages for ids and coordinates, and Wikipedia for the Quebec Bridge and Charlesbourg-Royal. Brick is recorded `no` from the Register's own words (stone, or wood clapboard). Photos from Wikimedia Commons by `photo_find.py` (`pics_hhyz.py`). Not checked: anything on the ground, hours and owners (operators' pages mostly did not open from here; guessed addresses 404ed or refused the connection), whether the interiors of the churches, mills and lighthouse are open, and where the public can see the Quebec Bridge. Pins: the Register's point for Saint-André-de-Kamouraska fell in the river (it is the village centre) and was replaced with OpenStreetMap's church; Warwick and Saint-Eustache were moved onto the building on the aerial; Charlesbourg-Royal is `area` (the excavated forts could not be told apart on the aerial), Grondines and the Île Verte lighthouse are as the Register gives them. A thirteenth place, the Haskell Free Library at Stanstead, was dropped because `data_vtn_gflc.py` already has it (as `haskell-free-library-opera-house`, on the Vermont side of the same building).

## Leads
| Place | Where | What is known | What is missing |
|---|---|---|---|
| Moulin Michel | Bécancour (46.4129, -72.2473) | Register id 7679, listed in the Centre-du-Québec list | not read |
| Site du Moulin-de-Beaumont | Beaumont (46.8543, -70.9509) | Register id 11456 | not read |
| Moulin du Domaine-de-Lotbinière and Moulin du Portage | Lotbinière (46.6449, -71.8923; 46.5549, -71.9693) | Register ids 6865 and 5283 | not read |
| Manoir Taschereau and Church of Sainte-Marie NHS | Sainte-Marie, Beauce (46.4441, -71.0339; 46.4376, -71.0224) | Register ids 4450 and 12128 | not read |
| Calvaire d'Oka and the Oka heritage site | Oka (45.482, -74.0649) | Register ids 4863 and 15484 | not read |
| Chapelle Cuthbert | Berthierville (46.0899, -73.1777) | Register id 9816 | not read |
| Pont couvert de la Frontière and Grange ronde Stanley-Holmes | Potton and Barnston-Ouest, Estrie | Register ids 14803 and 9671 | not read; a round barn already exists at Mansonville |
| Carillon Barracks | Carillon (45.5686, -74.3765) | federal Register id 11123 | not read; the canal is already on the map |
| Montreal, Gaspésie and Outaouais lists | | not worked: the Montreal list did not parse with the row script used here | needs its own pass |

## Tips
- `wiki_raw.py --rows` does not read Canadian lists (they use `{{HPC row` templates, not NRHP rows). Splitting the cached wikitext on `{{HPC row` and reading `name`, `municipality`, `lat`, `lon`, `idf`, `idp`, `idm` gave every Register id at once; the page is `historicplaces.ca/en/rep-reg/place-lieu.aspx?id=<idf, else idp or idm>`.
- The Register's coordinate for a village church can be the municipality's centre (Saint-André-de-Kamouraska was in the river); look at the aerial before trusting it, and `nom.py` gives OpenStreetMap's point.
- Check `start.py` for a bordering building first: the Haskell library was already on the map under Vermont.
- Guessed operator-page addresses mostly failed; use a search result's address instead.
