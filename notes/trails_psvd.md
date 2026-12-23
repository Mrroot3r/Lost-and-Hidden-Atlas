# trails_psvd: trail lengths, a scheduled run through the owner's Chrome (December 23, 2026)

Job 15, "trails". `facts.py hikes 10` handed out ten hikes. No trail length was found; two were recorded as looked and eight as later. Everything is in `tools/facts_psvd.py` as `trail_look`. No place list, pin or text was changed.

## Pages tried

| Place | Page | Opened? | Recorded |
|---|---|---|---|
| crow-creek-mine-girdwood | https://www.crowcreekmine.com/ (the mine's own home page) | yes | Looked: it says "Enjoy hiking trails and stunning natural landscapes around the mine" and names no trail and gives no length. Its Tours and Contact pages were not opened. |
| prudence-island-naval-magazine | https://nbnerr.org/visit/ (the Reserve's own page) | yes | Looked: lists "Hiking (trail map)"; no trail name or length in the page's text. |
| prudence-island-naval-magazine | https://coast.noaa.gov/data/docs/nerrs/Handout-Narragansett.pdf | opened, but a PDF the browser gave no text for | nothing from it |
| prudence-island-naval-magazine | https://www.recreation.gov/gateways/3091 | yes | lists Hiking; no trail name or length |

Four pages tried; three gave text, one (the PDF) gave none. No site showed a robot check, a sign-in wall or a permission request. No page told the reader to do anything.

## Not opened: no manager's page among the links (recorded "Later")

These eight have only Wikipedia, the National Register record, the USGS map viewer or a lighthouse directory as links, none of them a page of whoever manages the land, so nothing was opened:

redstone-quarry, lidar-savoy-mountain-tyler-swamp-pit, lidar-gates-hill-pits, sand-island-light-wisconsin, minnesota-point-light-ruin, ahole-holua-slide-miloli, fe-gold-dredge-5-dome-creek, rausch-gap.

Their "how it is known" says the owner's browser like the others; for these eight no page was read at all.

## What was not checked

- The Reserve's trail map for Prudence Island (linked from nbnerr.org/visit/) was not opened: its address was not in the page's text. It is the likeliest place for a length, for a session with a person present.
- The smoke test was not run in this session; the change is one facts file whose rows are never shown.

## Tips for the next session

- All ten of these had "no parking point yet", and eight had no manager's link. Such hikes cannot be settled by this job as it stands: a session with a person present would first have to find the manager's page (Apostle Islands National Lakeshore for Sand Island Light; Savoy Mountain State Forest; Stony Valley / State Game Lands 211 for Rausch Gap) and add it to the place's links.
- The same ten should not come round again: `facts.py hikes --looked` lists them.
- Two ruins on one trail with different parking points: none seen in this batch (none of the ten has a parking point).
