# nc_hqwz: North Carolina: Orange, Cabarrus and Richmond counties
state: North Carolina
region: nc
date: 2026-11-29
places: 16
file: data_nc_hqwz.py

## What this batch is
Sixteen places from the three counties the tools named as having the most National Register listings still missing: Orange (Burwell School, Ayr Mount, Moorefields, Eno Cotton Mill, Bellevue mill, Faucett Mill in Hillsborough; Chapel of the Cross, Playmakers Theatre and Old Chapel Hill Cemetery in Chapel Hill), Cabarrus (McCurdy Log House, Coleman-Franklin-Cannon Mill, Bethel Church Arbor, Lentz Hotel, Rocky River Presbyterian Church) and Richmond (Ellerbe Springs Hotel, Covington Plantation House). Facts come from Wikipedia (`wiki_raw.py`) and from the State Historic Preservation Office's own copies of the Register forms (`https://files.nc.gov/ncdcr/nr/<code>.pdf`, read with `page.py`). Not checked: hours for every place (Ayr Mount's site showed "under construction", Burwell School's showed almost no text, the Hillsborough town site gave 403, the first Chapel of the Cross site that turned up was a different, Lutheran, church), owners and parking, and whether most of these can be seen from a public road. Two pins (McCurdy Log House, Rocky River church) fall in dense tree canopy on the leaf-on aerial and are marked as area pins. Faucett Mill and the Coleman mill pins were moved onto the buildings. Brick is `?` where no source or picture settled it. Covington Plantation House and Ellerbe Springs Hotel: Wikipedia files both under Randolph County in its categories but the Park Service lists them in Richmond County; the text says so for Covington. Bellevue mill: the form describes it before the 2016 fire; present condition not checked.

## Leads
| Place | Where | What is known | What is missing |
|---|---|---|---|
| Rigsbee's Rock House | Hillsborough, NC (36.05944, -79.06694) | 1929 white flint rubble Tudor Revival house with garage, pump house and pool, all of flint (Wikipedia) | Register form (OR0302) not read; ownership and any view from a road |
| Hannah Pickett Mill No. 1 | Rockingham, NC (34.91722, -79.76111) | Wikipedia says the 1906–08 mill with Italianate tower was demolished | Nothing left to add unless a remnant is found |
| Mill Hill | near Concord, NC (35.47667, -80.69972) | 1821 house by the craftsman Jacob Stirewalt, Federal and Greek Revival, Register 1974 (Wikipedia) | Form CA code not read; ownership and access |
| Bost Mill Historic District | Georgeville, NC (35.32556, -80.50222) | Roller mill, John Bost House (about 1811), tenant house, St. Paul's Methodist church and cotton gin; form says condition fair (CA0838) | Pin check, owner (form names a private owner), whether any of it can be seen from Highway 200 |

## Tips
- The state's own copies of Register forms are at `https://files.nc.gov/ncdcr/nr/<county code><number>.pdf` (OR = Orange, CA = Cabarrus, RH = Richmond); the code is in the "NRHP nomination" reference of the place's Wikipedia article (`grep -o 'files.nc.gov/ncdcr/nr/[A-Z]*[0-9]*.pdf' research/wikiraw/<article>.txt`). `form.py` has no road to them for North Carolina yet (`state_copy()`), and says "not yet digitized" for the Park Service form, so the state copy is the way to read the form.
- `tools/pincheck.py` aerial for Cabarrus in leaf-on season shows only canopy for houses in woods; use `--lidar` next time.
