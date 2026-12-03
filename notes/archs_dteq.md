# Architects run, December 3, 2026 (archs_dteq)

Scheduled architects job (job 11). 30 places were handed out by `archs.py next 30` and all 30 were looked at. None of the 30 had a write-up that names anybody, so every answer comes from the place's own sources read with page.py (Wikipedia, the Canadian Register, Manitoba's heritage pages, HMdb, NPS, MnDOT, Mechanicville's city historian) and, for three Register listings, form.py.

- Got a name: 7.
  - An architect (4): palace-theater-hilo (Davis & Fishbourne), worcester-market (Oreste Ziroli; built by J. W. Bishop), gallupville-lutheran-church (Jacob Wolford, from the Park Service's record 02001652), jasper-cnr-station (G. C. Briggs, from the Canadian Register).
  - A builder only (3): captain-meriwether-lewis-dredge (Marietta Manufacturing Company), claverack-reformed-dutch-church (Solomon Strong, "a local builder"), burt-stark-mansion (Cubic, an enslaved master carpenter who oversaw the building).
- Recorded as looked, nobody named: 23 (sutro-tunnel-nv, gateway-trail-iron-bridge, diamond-head-fire-control-station, grand-theatre-cartersville, midway-congregational-church, saratoga-race-course, strathcona-cpr-station, storer-college-harpers-ferry, frelsis-lutheran-church-grund, hopsewee-plantation, masonic-temple-cheyenne-wy, fendall-hall-eufaula, beersheba-springs-resort, sycamore-cottage-cambridge, new-scotland-presbyterian-church, denver-dry-goods-building, smoke-house-hill-farm, twin-falls-tea-house, old-st-lukes-mechanicville, woodland-ferry, green-gables-cavendish, freeman-school-beatrice, monon-high-bridge-delphi).

Places where I hesitated:
- gateway-trail-iron-bridge: Wikipedia's side box gives "Minnesota Highway Department" as architect, but the span dates from 1873 and the department moved it in 1937; not recorded.
- fendall-hall-eufaula and burt-stark-mansion: Wikipedia's side boxes (from the Register) name the owners, Edward Brown Young and David Lesley, as architects; the text says they had the houses built. Owners not recorded; for Burt-Stark the enslaved carpenter Cubic, whom the article says oversaw the work, is recorded as builder.
- gallupville-lutheran-church: the Register record lists Jacob Wolford under Architects; no text says whether he designed it or built it. Recorded as architect, as the record has it.
- twin-falls-tea-house: built "by either the Canadian Pacific Railway or an outfitter"; not settled, so looked.
- grand-theatre-cartersville and masonic-temple-cheyenne-wy: the nomination forms say Builder/Architect unknown.
- denver-dry-goods-building: Wikipedia names nobody; the Register nomination was not opened (no reference number among the place's sources). A later session could look.

Not checked: the "looked" rows for places with only Wikipedia as a source rest on that one page.

Tips for the next session: the Canadian Register's "Architect / Designer" value is on the page but page.py's -g filter shows only the label; `page.py --all <url> | grep -o 'Architect / Designer.\{0,120\}'` shows the value (G.C. Briggs for Jasper; n/a for 5061 and 5439).
