# daviess_ky_rccw: Kentucky: Daviess County
state: Kentucky
region: ky
date: 2027-01-02
places: 22
file: data_daviess_ky_rccw.py

## What this batch is
Twenty-two standing buildings in Daviess County: twenty National Register listings around Owensboro (houses, downtown buildings, a synagogue, the old Trinity church, the station, Mount Saint Joseph at Maple Mount) and Third Baptist Church, with a picture for each. Register forms were read through `form.py`, plus pages from Clio, Owensboro Living, the Owensboro Times, Visit Owensboro, the Kentucky Historical Society and the Ursuline Sisters. Pins were checked on Kentucky leaf-off imagery. Not checked: anything on the ground, most present uses and interiors, parking except at Maple Mount, visiting hours, and the builder or architect for most.

## Leads

| Place | Where | What is known | What is missing |
|---|---|---|---|
| Settle Memorial UMC | 201 E 4th St, Owensboro | Gothic church with a tall tower, standing; Commons has a photo | A source with its date or history |
| Yewell House | 630 Clay St, Owensboro | NRHP 86000762, brick Queen Anne of 1894 | Only not written up |
| Stinnett House | 10184 KY 54, Whitesville | NRHP 100004830, Queen Anne with a turret, about 1900 | A view newer than the 2021 aerial |
| Krahwinkel farmhouse | 10501 US 60 W, Owensboro | NRHP 13000556, brick, about 1915 | Only not written up |
| Alexander-Ford farmhouse | Thruston | NRHP 100012240 | form.py got no form text |
| Blackford Creek bridge, South Fork Panther Creek bridge | 37.8705,-86.9022 and 37.6462,-87.0013 | State survey: old bridges found eligible; a road crossing shows on the aerial | What kind of bridge, and a source |
| Utica village, Curdsville and St. Alphonsus churches, Bethlehem UMC, McFarland and McCreery houses | county | State survey points | A source for each |
| First Christian Church, Zion UCC | Owensboro | Commons photos | A source |
| Ken-Rad lamp plant, Phillip's Court, J. Z. Moore, Doctors' Row districts | Owensboro | NRHP | Not looked at closely |

## Tips
- Willow Hill (NRHP 82004621): the newest aerial shows a large new house on the spot; Esri releases up to December 2024 still show the old long one. `standing.py --older 4` showed it.
- The state survey (`SiteNo LIKE 'DA%'`, towns `DAOB`) marks demolished buildings: St. Joseph Church (gone 1989) is still on the Register.
- Nyttend's public-domain Commons photos cover nearly every Owensboro listing.
- `cat` for a depot is `rail`: `depot` passes the place list but stops `all.sh` at `export.py`.
