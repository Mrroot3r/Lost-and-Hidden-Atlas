# Architects run, December 1, 2026 (archs_fhew)

Scheduled architects job (job 11). 30 places were handed out by `archs.py next 30` and all 30 were looked at. Sources read with page.py (Wikipedia, HMdb, Clio, the Canadian Register, the Wisconsin Architecture and History Inventory, the Texas Historical Commission atlas, the Historic Districts Council, the Hurley walking-tour brochure, National Register nominations) and form.py for every place with a Register number (the Park Service record's Architects field).

- Got a name: 10.
  - An architect (8): littlefield-building-austin (C. H. Page Jr.), nypl-yorkville-library (James Brown Lord; built by Isaac Hopper & Son), ohio-statehouse (William Russell West; J. O. Sawyer; Nathan Kelley; Isaiah Rogers), snells-bush-church (Lewis Perrine), spofford-home-for-children-kc (Harry Foster Almon), old-main-uw-superior (Van Ryn & DeGelleke), bakers-island-light (F. P. Seldon & Son), calais-observatory-meridian-park (U.S. Coast and Geodetic Survey).
  - A builder only (2): union-pacific-depot-manhattan (Union Pacific Railroad Bridge and Building Department), mount-riga (Luther Holley; Joseph Pettee; Seneca Pettee).
- Recorded as looked, nobody named: 20 (epiphany-church-new-iberia, riggs-house-lawrence-ks, james-ransom-house-ottawa-ks, argyle-courthouse-tusket, hotel-wolf-saratoga, perkins-building-tacoma, hawkwood-anchor-diamond-park, warrensburg-mills-district, hartwick-seminary-church, lynn-haywood-branch-carnegie, greene-mansion-amsterdam, fort-clinch, schifferstadt-frederick, hamilton-house-south-berwick, thorne-memorial-school-millbrook, fort-montgomery-highlands, clifton-park-hotel, van-deusen-house-hurley, overland-park-state-bank-building-ks, charter-oak-mine-mill).

Places where I hesitated:
- ohio-statehouse: built over 24 years by several hands. Recorded the four the Wikipedia article calls the appointed or supervising architects (West and Sawyer from 1848, Kelley for the interiors, Rogers for the final stages). Left out Alexander Jackson Davis (his composite design was rejected), the competition entrants, and Samuel Hannaford (the later Senate annex).
- bakers-island-light: the Park Service record's "Architects" field says "Seldon, F.P. & Son". That field is the Register's combined architect/builder box and the light station has buildings of several dates; recorded as architect because that is how the record labels it.
- calais-observatory-meridian-park: the record names a government agency (U.S. Coast and Geodetic Survey), recorded as the name.
- union-pacific-depot-manhattan: Clio says the depot "was erected by" the railroad's Bridge and Building Department, so recorded as builder. An earlier run (archs_abpv) recorded croton-north-station, where only the railroad's engineering department was named, as looked; whoever tidies may want one rule for railroad departments.
- mount-riga: Wikipedia's side box (from the Register) "Built by: Holley, Luther; Pettee, Joseph and Seneca" — they were the ironmasters/owners; recorded as builders because the source's word is "built by".
- thorne-memorial-school-millbrook: Wikipedia's side box gives William J. Beardsley, but its text says there is no hard documentation and he was only "likely" the architect (Mead and Taft likely the builders). Hedged, so recorded as looked.
- van-deusen-house-hurley: the Hurley walking-tour brochure says "built circa 1744 by Jan Roosa", who reads as the first owner; not recorded.
- warrensburg-mills-district: only one bridge in the district has a builder (Croton Bridge Builders); not recorded for the district.

Not checked: the Canadian Register's Architect / Designer field for argyle-courthouse-tusket read empty in the page text; the kept copy was not opened by hand.

Tips for the next session: the Wisconsin Architecture and History Inventory property pages (wisconsinhistory.org/Records/Property/HI…) carry an "Architect" field; `page.py --all` shows it where `-g` does not match the label.
