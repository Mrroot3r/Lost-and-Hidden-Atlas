# cdga_uryo: Canandaigua and Clifton Springs, New York
state: New York
region: wny
date: 2026-12-17
places: 16
file: data_cdga_uryo.py

## What this batch is

Sixteen places in Canandaigua and Clifton Springs, Ontario County, New York, where the Atlas had only Brigham Hall. Canandaigua: Sonnenberg Gardens and Mansion (open, hours from the park's own visit page), the Granger Homestead and Carriage Museum (open by tour; its page said the 2026 season had ended), the Main Street historic district, the Ontario County Courthouse (Susan B. Anthony's 1873 trial), the 1910 to 1912 post office (now the YMCA), Woodlawn Cemetery with Mary Clark Thompson's 1909 chapel, the 1932 veterans hospital (outside view only), the Miller Corsets factory (being turned into apartments in December 2026), the Adelaide Avenue and Saltonstall Street ward schools, and the Chapin, Benham, Cobblestone Manor and Gorham (Oak Hill) houses. Clifton Springs: the 1892 sanitarium building of Dr. Henry Foster's water cure (Spa Apartments, with a Tiffany Last Supper mosaic in its chapel) and Foster Cottage, the historical society's museum (hours from its own page). Sources: Wikipedia (raw text), the National Register records through form.py, the Woodlawn Cemetery nomination (NPGallery text) and the Gorham House nomination (New York State copy, read with the web fetch tool), sonnenberg.org, grangerhomestead.org, fostercottage.org, Finger Lakes 1 news (2025 and 2026), the Wood Library audio tour and Exploring Upstate. Not checked: red brick on any brick building (the sources say "brick" or "polychrome brick" without a colour), the present use of the two ward schools, the courthouse's opening to visitors, Woodlawn's gate hours, and when the corset factory was built (no Register form or record could be read for it).

## Leads

| Place | Where | What is known | What is missing |
|---|---|---|---|
| Oliver Warner Farmstead | NY 88, towns of Hopewell and Phelps, south of Clifton Springs | 203-acre farm listed 1988 (88002189): cobblestone farmhouse about 1840, barn, wagon house; Register record names Oliver Warner as builder | The farmhouse's position: the Wikipedia point (42.91417, -77.13083) falls in an open field, and no address was found |
| Clifton Springs Sanitarium Historic District, other buildings | East Main Street, Clifton Springs | Foster Block (1865), YMCA (1879), the 1896 sanitarium, Maxwell Hall (1926), Woodbury Building (1927), per Wikipedia | Which building is which on the ground, present uses; mentioned in the sanitarium entry only |
| Francis Granger House; Granger Cottage | 426 North Main Street; 60 Granger Street, Canandaigua | Register listings 84002867 (1817, extensively altered Federal) and 84002865 (1850s Gothic Revival, moved 1907) | Left out as private houses with little to see; could be added beside the Granger Homestead |
| Marshall House; Building at 426 South Main Street | Canandaigua | Register listings 84002869 (1844 brick) and 84002850 (1880 brick house and barn) | Left out as ordinary private houses |
| Canandaigua treaty boulder | Southwest corner of the courthouse grounds | A boulder marks the Canandaigua Treaty; the Wood Library tour gives 1798 | A second source for the treaty year, the marker's words and exact spot; folded into the courthouse entry |

## Tips

- parks.ny.gov, hmdb.org, history.nycourts.gov, fingerlakesdailynews.com and blogspot answered the shell with connect refused (403 at the proxy); the web fetch tool read the parks.ny.gov nomination PDF (Gorham House) and the blogspot audio tour.
- The parks.ny.gov press release page found by search for Miller Corsets (release.aspx?r=1585) did not mention it; Finger Lakes 1 (fingerlakes1.com) news ties 10 Chapin Street to the Miller Corset factory and Labelon.
- form.py returned no Park Service record for the 2020s listings 100005473 (Miller Corsets) and 100010386 (Gorham House); the record link is given all the same.
- The geocoder's point for 9 East Main Street, Clifton Springs, fell on the sanitarium; OpenStreetMap's Foster Cottage Museum point (nom.py) is the right building.
