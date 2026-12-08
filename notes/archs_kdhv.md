# Architects run, December 8, 2026 (archs_kdhv)

Scheduled architects job (job 11). 30 places were handed out by `archs.py next 30` and all 30 were looked at, from their own sources (Wikipedia, the Park Service's records and nominations through form.py, the Canadian Register, HMdb, university, church and museum pages).

- Got a name: 8. Six name an architect (Hill Hotel, Omaha: John McDonald and Alan McDonald; Strand Theatre, Plattsburgh: William H. Vaughan; New Castle Ice Piers: United States Army Corps of Engineers; Helvetia Village: Rudolph Zumbach; Kinzua Bridge: Octave Chanute and C. R. Grimm, built by Phoenix Iron Works and Elmira Bridge Company; Lyman Hall, Syracuse: Frederick W. Revels and Earl Hallenbeck). Two name only a builder (Feeder Canal coal silos: Griffin Lumber Co.; St. Paul's Lutheran, Berne: John Wolford and John McDonald).
- Recorded as looked, nobody named: 19.
- Later (a page would not open): 3.
  - legler-barn-museum-lenexa: the City of Lenexa page answered HTTP 403; it is the only source.
  - marlette-carnegie-library: the Michigan historical marker PDF (dnr.state.mi.us) answered 404; the other two sources were read and name nobody.
  - parlin-orendorff-oliver-plow-building-kc: its only source is Clio, which the shell cannot reach; the web fetch tool was not used (it asks for approval).

## Where I hesitated

- bradford-house-kingston-ma: Wikipedia's information box gives George Francis Dow as architect, but he directed the 1921 restoration, not the building of the house (about 1714); the Park Service's record says Unknown. Recorded as looked.
- munger-house-cowtown-wichita: the Kansas Historical Society lists Darius Sales Munger as architect, but he was the owner, who built it as his own house. Recorded as looked under the rule that the owner is not a name; a person may decide otherwise.
- horton-house-jekyll: the Park Service's record gives "Horton, Maj. William" as architect; he was the owner, who built it with indentured servants. Recorded as looked for the same reason.
- new-castle-ice-piers: the Park Service's record says "US Army" and the nomination the U.S. Army Corps of Engineers, recorded under the spelling already on the map ("United States Army Corps of Engineers") as the architect. The nomination also names the Majors who oversaw the piers in turn (Babcock, Delafield, Sanders); they are not recorded as architects.
- feeder-coal-silos: the marker says "Built by Griffin Lumber Co.", which was probably also the owner; recorded as builder because the marker says built by.
- kinzua-bridge: both bridges are recorded (1882 by Chanute and Phoenix Iron Works; 1900 by Grimm and Elmira Bridge Company), because the place covers 1882 to 2003.
- mary-queen-world-cathedral-montreal: Wikipedia says Victor Bourgeau turned the project down and names no architect of the church as built, so it is recorded as looked. Another source (the Quebec heritage register) may name somebody.
- garland-county-courthouse-hot-springs: the form names the architects of the 1974 addition and 1978 renovation, not of the 1905 courthouse (Unknown), so it is recorded as looked.

## Tips

- `archs.py none` takes the word "refused" in the reason as a page failure; say "turned down" when a source says an architect declined a job.
