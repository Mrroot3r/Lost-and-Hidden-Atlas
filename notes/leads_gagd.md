# leads_gagd: Leads settled: Terre Haute, Philadelphia, Albany and Nunda
state: Indiana, New York, Pennsylvania
region: alb, in, pae, wny
date: 2026-12-06
places: 4
file: data_leads_gagd.py

## What this batch is
A scheduled "leads" session took twelve leads from `leadq.py next 12` and settled all twelve: 4 added, 1 onmap, 2 gone, 0 dropped, 5 nosource, 0 later. No page failed in a way that left a lead open.

Added: the Emeline Fairbanks Memorial Library (Fairbanks Hall) at Terre Haute, from Wikipedia and Indiana State University's page on the building (dates of ground, cornerstone and dedication from a Waymarking page, recorded in `built_atpc.py`; the dedication date agrees with the university's page); the Penn Mutual buildings on Walnut Street in Philadelphia with Haviland's Egyptian Revival facade, from Wikipedia's Penn Mutual article and the HABS data pages for 508-510 Walnut Street (the article gives both 1913 and 1916 for the Seeler building, so `conf='mixed'`); Robert Weir's 1889 stone-fronted row on Clinton Avenue, Albany, from the 1988 district nomination as Living Places prints it (pin is the middle of the block, `prec='area'`; whether all eight houses stand was not checked); and Lock 45 of the Genesee Valley Canal at Nunda, uncovered in February 2024, from the Nunda Historical Society's Spring 2024 newsletter and HMdb's markers (on private land; seen from Route 436). Not checked: parking, interiors, brick for Penn Mutual and the Weir row (`?`). Pictures: Commons had nothing for Lock 45 and nothing of Fairbanks Hall from outside.

Closed without a place, and where I hesitated:
- Murdoch's bathhouse, Galveston: gone (destroyed by storms, last by Ike in 2008; the present one is a 2010 rebuild).
- Mason Block, Tacoma: gone (PCAD marks it demolished; no year).
- Pullman Hotel, Hot Springs: nosource; only a postcard caption read, the article is paywalled.
- Coe College men's dormitory: nosource; the building meant cannot be told.
- Asgaard Farm: nosource; private working farm, no road or farm store found, Register form not online.
- Gare de Sainte-Anne-de-la-Pérade: nosource; the address was found (below) but no source says it stands and the aerial did not settle it. Hesitated: a look on the ground or a recent photo would settle it.
- Lexington, MO (Masonic College earthworks and others): nosource; no source says earthworks survive, and the battlefield and Zion AME are already on the map.
- Lawrence, KS (three houses): closed as onmap with the Riggs House; the Benedict House is on the map too. The Shalor Eldridge House is not, and is carried forward below. Hesitated: the queue takes one id for a three-place lead.

## Leads
| Place | Where | What is known | What is missing |
|---|---|---|---|
| Shalor Eldridge House | Lawrence, KS | Named in an older lead as a Register house (Greek Revival); not in Wikipedia's Douglas County Register list | A source, its address and whether it is on the state register only |
| Gare de Sainte-Anne-de-la-Pérade | Sainte-Anne-de-la-Pérade, QC, rue Mgr-Laflèche at rue de la Fabrique (46.57525, -72.20224) | Canadian Register 6898: 1877 QMO&O station, heritage railway station 1993 | Whether it still stands: a recent photo or news item |
| Nunda canal warehouse (C. Rose warehouse) | Nunda, NY, west of the old canal by Second Street | Nunda Historical Society walking tour, stop 15: shown in a photo of about 1915 behind the Pennsylvania Railroad station | Whether it still stands, and its address |

## Tips
- `leadq.py done ... onmap` takes one place id; a lead that names three places can only be closed by one, so carry the rest to the note.
- `photo_find.py look` on two places took over two minutes without a Commons login; run it in the background as PROMPTS.md says.
