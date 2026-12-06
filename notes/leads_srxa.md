# leads_srxa: Leads: a marble railroad station in Bennington and two stone and brick houses in New York
state: New York, Vermont
region: nny, sch, vt
date: 2026-12-06
places: 3
file: data_leads_srxa.py

## What this batch is
Twelve leads from the queue (`leadq.py next 12`), settled as: 3 added, 2 onmap, 3 gone, 1 dropped, 2 nosource, 1 later.
Added: the Bennington Railroad Station (National Register record and nomination, Wikipedia), the Robert Sanders House at
43–45 Washington Avenue, Schenectady (Schenectady Digital History Archive copy of the 1925 Mohawk Valley history, the city's
HistoryForge record, the 1932 marker on HMdb), and the Vincent LeRay House in Cape Vincent (Wikipedia, Register record, the
1932 marker on HMdb). Onmap: Father Pandosy Mission (pandosy-mission-kelowna) and the Blackhand Gorge tunnel and Deep Cut,
which the entry blackhand-gorge-canal-lock already describes. Gone: the old Denver County Jail (razed 1963), the Jackson,
Michigan county infirmary/poor farm (burned 1967 while being torn down) and the Calgary Land Titles Office (demolished 1970).
Dropped: the Atlantic City bus terminal (opened 1997). Nosource: Fort Covington Presbyterian Church, Farmers Savings Bank in
Walla Walla. Later: the Omaha YMCA (a Nebraska Memories page reset the connection).

Not checked: the inside of all three; the Bennington station's present use (its restaurant closed in 2018); who owns the
Stone House in Cape Vincent. All three are view-only from the street. The Stone House pin is the Wikipedia coordinate at
'area' precision: the house could not be picked out on the aerial, though the Commons picture chosen for it was taken at that
point. The Sanders house has two dates (1750 on the marker and in the 1925 history; 1785–1791 in HistoryForge), both given.
Red brick: the station is marble (no), the Stone House stone (no), the Sanders house is brick laid in Flemish bond but its
colour was not seen ('?').

Where I hesitated:
- Blackhand Gorge: closed as onmap because the existing entry already tells the tunnel and the Deep Cut; their own positions
  are still unknown (the lead's missing part), so they are not separately pinned.
- Jackson County infirmary: taken to be the county poor farm/infirmary on County Farm Road; the video only said "county
  infirmary".
- Denver County Jail: gone, but the 1920 West Side Court Building beside it was kept and may be what the video showed.
- Farmers Savings Bank, Walla Walla: the bank owned the Paine Building (2 East Main Street, 1878) from 1919 to 1928 only;
  nothing ties the video's name to one building.

## Leads
Places you read about and could not finish. One row each.

| Place | Where | What is known | What is missing |
|---|---|---|---|
| Paine Building (2 East Main Street) | Walla Walla, WA | Three-story brick building begun 1878 for Paine Brothers; banks in it for most of its life (Walla Walla 2020 building history, ww2020.net/2-e-main/) | A pin, a look at the building, present use |
| West Side Court Building | Denver, CO (Santa Fe Drive and W. Colfax Ave.) | Built 1920 beside the old county jail and kept when the jail was razed in 1963 (Across the Creek, Lincoln Park history, 2015) | Whether it stands today, a pin and a second source |

## Tips
- `leadq.py done ... nosource` is refused when any page read in the session failed, even one off to the side (a Nebraska
  Memories photograph record for the Omaha YMCA); `later` is the honest record then.
- `photo_find.py look` on three places took over two minutes: run it in the background from the start.
