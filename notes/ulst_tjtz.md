# ulst_tjtz: Ulster County, New York
state: New York
region: cat, hud, midh
date: 2026-12-17
places: 16
file: data_ulst_tjtz.py

## What this batch is

Sixteen standing places in Ulster County, New York, outside the city of Kingston, where the Atlas had almost nothing beyond the Rosendale mine and trestle, the High Falls locks and a thin Opus 40 pin. Saugerties: Opus 40 (a full entry that replaces `lm-opus-40`), the Saugerties Lighthouse, the Saugerties and New York Steamboat Company warehouses, the Loerzel Beer Hall, Trinity Episcopal Church (William Morris window) and the Wynkoop House (datestone "1740"). Rosendale and Rifton: All Saints' Chapel, now the Rosendale Library (rubble walls coated in Rosendale cement), and Perrine's covered bridge. High Falls: the Lock Tender's House and canal store ruin at D&H Lock 20 (`apart=` from `high-falls-dh`). New Paltz: Historic Huguenot Street and Mohonk Mountain House. Wawarsing and Ellenville: the abandoned O&W station at Port Ben and the stone post office FDR ordered. Also Slabsides (John Burroughs's cabin) at West Park, Esopus Meadows Lighthouse and the Reformed Church of Shawangunk (1752–55). Sources: Wikipedia through `wiki_raw.py`; the National Register records through `form.py` (the only form with a text layer was the steamboat warehouses', 100001812); and, through the web fetch tool, the visit pages of the Saugerties Lighthouse Conservancy, Opus 40, Historic Huguenot Street and Mohonk, the Rosendale Library, the Reformed Church of Shawangunk, the Village of Saugerties' church list, the New York State Covered Bridge Society, Scenic Hudson's Lighthouse Park page and Mid-Hudson News. Not checked: post office hours; the John Burroughs Association's current Slabsides open days (they come from Wikipedia); Mohonk's daily hours; who owns the Port Ben station and Perrine's Bridge; the colour of brick at the lighthouse, Loerzel hall, Trinity's parish hall, All Saints' window surrounds and the Port Ben chimney (all '?'); and any interior that is not described. Perrine's Bridge's date is disputed (1835, 1844 or the late 1840s), and so is its length. That entry and All Saints' (1876 or 1877) are `conf='mixed'`.

## Leads

| Place | Where | What is known | What is missing |
|---|---|---|---|
| Klyne Esopus Museum (Reformed Protestant Dutch Church of Klyne Esopus) | 764 US 9W, Ulster Park, Esopus (41.8538, -73.9693) | Wikipedia: built 1827, closed 1965, saved from demolition, now the Klyne Esopus Historical Society Museum; NR 02001321. Museum site: April 1 to October 31, Monday, Friday, Saturday and Sunday 12 to 5, free | A source for the building (material, interior); pin not checked |
| Snyder Estate Natural Cement Historic District | Rosendale (41.8472, -74.0956), NR 92000695 | 275 acres of cement kilns, mines and works; on the Atlas only through `widow-jane-mine` | Decide whether the kilns along the road get their own entry; the Century House Historical Society's hours |
| D&H Canal hamlets: Alligerville (NR 15000370) and Accord (NR 100004909) | Town of Rochester | Wikipedia's list calls both well-preserved canal towns | What can be seen from public roads; no source read |
| Ontario and Western passenger station, Napanoch | Napanoch (41.74, -74.3658), NR 99000086 | Wikipedia's list: intact 1903 station next to the D&H canal bed | Present use and owner |
| Hoornbeek Store Complex | Napanoch (41.7411, -74.3742), NR 84003229 | Early 19th-century store complex, Federal to Greek Revival | Any source beyond the list line |
| Dubois-Sarles Octagon | Marlboro (41.6006, -73.9742), NR 02001322 | Wikipedia's list: an 1850s octagon house, Second Empire, modified 1872 | Its article not read |
| Tuthilltown Gristmill | Gardiner (41.6867, -74.1756), NR 82003409 | Wikipedia's list: the oldest continuously operating gristmill in the state until the early 2000s | Present state and access |
| Byrdcliffe Historic District | Woodstock (42.0539, -74.1381), NR 79001643 | Utopian arts colony | Not read |

## Tips

- From this session's shell, `page.py` could not reach saugertieslighthouse.com, opus40.org, huguenotstreet.org, johnburroughsassociation.org, nycoveredbridges.org, clerk.ulstercountyny.gov or livingplaces.com (the proxy refused them). The web fetch tool read all of them except the county clerk's brochure, which was not tried.
- `form.py` found no form text for any Ulster County listing older than about 2010. The state's copy exists only for recent nominations; 100001812 (the steamboat warehouses) has a full text layer.
- The John Burroughs Association's home page shows only link labels. Its Slabsides visit page was not found, and jbnhs.org's event pages are old (2017).
- `lm-opus-40` still has rows in `hours_dgks.py` and `pics_fwcg.py`. When `opus-40-saugerties` replaces it, rename or move those rows (GUIDE.md section 4, "One place, one entry").
