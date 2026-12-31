# effingham_il_gtpv: Illinois: Effingham and Jasper Counties
state: Illinois
region: il
date: 2026-12-31
places: 19
file: data_effingham_il_gtpv.py

## What this batch is
Nineteen places: thirteen in Effingham County (Altamont, Teutopolis, Effingham) and six in Jasper County (Newton, Sainte Marie,
Island Grove, Gila). Sources: the three National Register listings the Atlas lacked, the state survey (HARGIS records, its 1970s
photos and scanned cards, read with tesseract), Teutopolis village pages, Wikipedia, Cinema Treasures and the pages linked in each
entry. Pins were looked at on the Illinois 2025 leaf-off aerial (IL_Blk3_East_2025; Blk4_East for Sainte Marie). Not checked:
nothing was seen on the ground; for most buildings the front today was not seen (only roofs on the 2025 aerial and the 1970s
photo); owners, present use, parking and service times; whether the Embarras River Bridge is open (a photograph shows it gated
and signed Bridge Out, and trail work began in 2014). Four places have a picture. Only the Wright House, St. Francis, the Heart
Theatre and the bridge have their brick answered; the rest are "not checked" because the survey photos are black and white.

## Leads
| Place | Where | What is known | What is missing |
|---|---|---|---|
| St. Valentine Church | near Sainte Marie, IL (38.92164, -87.97874) | Survey card: a mission church built 1891 with a tower | The 2025 aerial shows a plain roof and no steeple; a ground photo saying it is the same building |
| Altamont Railroad Depot | 16 N 4th St, Altamont, IL (39.0599, -88.7509) | HARGIS record with a photo of a wooden depot | A source or picture saying the building there now is the depot |
| St. John's Lutheran Church | 901 W Jefferson, Effingham, IL | HARGIS: brick Gothic church with a square tower | The aerial shows a much enlarged, newer-looking roof; a current photo |
| Ehlers House | 107 E Jackson, Altamont, IL (39.0659, -88.7458) | Survey card: 1870, one of the oldest houses in town; stands on the 2025 aerial | Nothing; a plain house left for a second batch |
| IOOF building | 102 N 3rd St, Altamont, IL | HARGIS 1893; roof stands | Nothing; left for a second batch |
| Mason: Masonic lodge (1880) and Goddard Hotel (1866) | Main St, Mason, IL | Survey cards with photos | An aerial or photo showing they stand (no 2025 state aerial block opened for Mason) |

## Tips
- Effingham and Jasper: many surveyed buildings are gone (Teutopolis seminary, convent, mill and Society Hall; Effingham depot, Central School and Willenborg house; Newton's Faller's Mill, depot, First Christian and Presbyterian churches).
- HARGIS points in Newton and Teutopolis were good to the building or the street; tools/geo.py address points settled the rest.
- Jasper County Courthouse was already on the Atlas; gaps.py shows only one Jasper listing, so run tools/start.py "Newton, Illinois" first.
