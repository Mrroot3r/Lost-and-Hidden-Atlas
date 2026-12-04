# nc_ktrb: North Carolina: Caswell County
state: North Carolina
region: nc
date: 2026-12-04
places: 12
file: data_nc_ktrb.py

## What this batch is
Twelve places in Caswell County, North Carolina (Yanceyville, Milton, Locust Hill, Leasburg, Prospect Hill, Semora, Frogsboro): the courthouse, Milton State Bank, Union Tavern (Thomas Day's studio), Moore House, Rose Hill, Brown-Graves House and Brown's Store, Garland-Buford House, Poteat House, Warren House and Store, Red House and Griers Presbyterian churches, and Woodside. Facts come from Wikipedia (wiki_raw.py), the Park Service's Register records (form.py) and the State Historic Preservation Office's copies of the forms at files.nc.gov/ncdcr/nr/CS00NN.pdf (Caswell County is CS; page.py reads them). Almost all are private houses and no owner page was found, so access is "look from the road", hours are not given and interior is not checked. Not checked on the ground: owners, parking, whether any is open. Pins: courthouse, Rose Hill, Brown-Graves, Warren, Red House, Garland-Buford and Union Tavern sit on a building on the aerial. Moore House, Poteat House and Griers are area pins (the Register point falls in woods or beside an unmatched building), Milton State Bank marks the area of the building, and Woodside uses a mapped "Woodside Inn" point not confirmed as the same house. Brick is "?" for several because no source or picture settled the colour; Milton State Bank and Union Tavern are red from pictures looked at. The county was also meant to give a wider scatter across the state; this batch stays in one county because that is where the tools said sources were readable.

## Leads
| Place | Where | What is known | What is missing |
|---|---|---|---|
| Bartlett Yancey House | Yanceyville (36.41606, -79.36254) | Register 73001310; Federal house of about 1810 with an 1856 Greek Revival front, law office, graveyard (Wikipedia, CS0005) | not in the gap list, so possibly skipped earlier; owner and access not read |
| Wildwood (Monroe Long House) | Semora (36.45556, -79.19639) | 1893 frame I-house, Queen Anne and Greek Revival, log tobacco barns (Wikipedia) | form not read |
| John Johnston House | Yanceyville (36.43556, -79.28306) | frame house about 1825, moved 150 yd about 1921 (Wikipedia) | form not read |
| Caswell County Training School | Yanceyville (36.39954, -79.33339) | Rosenwald school of 1924, listed 2018 (Wikipedia) | present condition and access |
| Longwood | Milton | Federal and Greek Revival house with Thomas Day woodwork; destroyed by fire December 26, 2013 (Wikipedia) | nothing left to see, left out |

Also unread: Melrose/Williamson House, Graves House (Dongola), Holderness, Malone, Thompson and Wemple-Shelton houses.

## Tips
- The State Historic Preservation Office's Caswell forms are files.nc.gov/ncdcr/nr/CS0001.pdf to about CS0030 and read with page.py --all -n 200000, but the text is badly OCR'd (use a sentence filter). CS0001 courthouse, CS0002 Garland-Buford, CS0003 Brown-Graves, CS0005 Bartlett Yancey, CS0007 Rose Hill, CS0008 Moore House, CS0009 Milton State Bank, CS0010 Longwood, CS0011 Union Tavern, CS0013 Poteat, CS0014 Yanceyville district.
- form.py has no North Carolina road to the state's copies; this address pattern would be one (CS for Caswell; other counties use their own two-letter codes, for example OR for Orange).
- geo.py's POI search found the Union Tavern exactly; osmnear.py returns no buildings in the rural parts of Caswell County.
- The Park Service point for Garland-Buford was 800 m off the house; Wikipedia's was on it.
