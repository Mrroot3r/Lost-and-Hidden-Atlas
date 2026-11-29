# qc_hvzt: Quebec City, Lévis, Lachine, the Richelieu and the Gaspé, Quebec
state: Quebec
region: qc
date: 2026-11-29
places: 8
file: data_qc_hvzt.py

## What this batch is
Eight places, the first in Old Quebec City and Lévis and the first at Saint-Ours and in the Gaspé: the Citadelle, Notre-Dame-des-Victoires, the Ursuline monastery, the Artillery Park of the Fortifications of Québec, Fort No. 1 at Lévis, the Fur Trade at Lachine warehouse, the Saint-Ours canal and the Hyman store at Grande-Grave (Forillon). Claimed with `choose.py --claim --thinnest` (it gave Quebec). Sources read: Parks Canada's own pages (history and 2026 hours) for four of the sites, the Citadelle's page, the Register statement for the Hyman House, Wikipedia as raw text. Short on purpose: much time went to hours pages that would not open. Not checked: the Citadelle's current hours (its page gave only 2024–25 seasons), hours of the Ursulines' museum and chapel, Notre-Dame-des-Victoires' visiting times and parish page, Hyman store hours, dates of the present Ursuline buildings, Artillery Park building dates; brick is `?` except where a source names the material. The Hyman pin is an address lookup (two street numbers are given by sources) and looked right on the aerial. Pictures: 7 chosen, Hyman none (Commons showed only a flower meadow and a harbour).

## Leads
| Place | Where | What is known | What is missing |
|---|---|---|---|
| Haskell Free Library and Opera House | Stanstead, QC / Derby Line, VT (45.00569, -72.09778) | Wikipedia: 1904 library and opera house straddling the border | Not added: needs a check against Vermont entries; operator hours |
| Martello towers of Quebec | Plains of Abraham, Quebec City | Wikipedia (Citadelle article): four towers survive, completed before 1812 | Own article/Parks Canada page and hours not read |
| Moulin du Petit-Pré | Château-Richer | (existing lead row) | still open |

## Tips
- `parks.canada.ca/lhn-nhs/qc/levis`, `/saintours`, `/lachine`, `/fortifications` and their `/visit/heures-hours` pages read with `page.py --all`; the slugs `forts-levis`, `saint-ours` and `forillon` give 404, so web-search for the right slug.
- `wiki_raw.py` titles that failed: "Fort No. 1 (Lévis)", "Saint-Ours Canal"; the Wikipedia article is "Lévis Forts".
- `photo_find.py look` on five places took longer than two minutes: start it in the background at once.
