# roc_mon_vrxi: Monroe County towns, New York
state: New York
region: wny
date: 2026-12-17
places: 16
file: data_roc_mon_vrxi.py

## What this batch is
Sixteen National Register places in Monroe County outside Rochester, where the Atlas had nothing: canal-era inns (Richardson's Tavern at Bushnell's Basin, the Phoenix in Pittsford, the Spring House), the Daisy Flour Mill and the Lower Mill at Honeoye Falls, the rammed-earth Mud House in Penfield, cobblestone buildings (Tinker farmstead, Isaac Cox farmstead, Mendon Academy), the Dayton's Corners and North Star one-room schools, Webster Grange No. 436, Windom Hall in Scottsville, the Soldiers' Memorial Tower near Brockport and the 1930 Tall Maples miniature golf course. Read from Wikipedia (wiki_raw.py), the Park Service records (form.py), the Park Service forms for Webster Grange and North Star School (form.py), the National Archives copies of the Lower Mill and Mendon Academy forms (web fetch tool), the Cobblestone Society's catalogue, the towns of Penfield, Perinton, Pittsford and Henrietta, the Village of Scottsville, the Rochester library's pages and news articles linked in each entry. Not checked: brick on Richardson's, Riga Academy, the Phoenix, the Spring House, North Star (local brick of unstated colour) and Windom Hall; the Spring House's present use; the hours of the brewery in the Daisy mill, Richardson's, the Lower Mill tenants, the mini golf and the library (none read from the operator's own page); the Mud House's exact building (OpenStreetMap and the address point are 80 m apart, pin kept to the site).

## Leads
| Place | Where | What is known | What is missing |
|---|---|---|---|
| Whiteside, Barnett and Co. Agricultural Works | 60 Clinton St., Brockport | 1850-52 brownstone canal-front reaper works, last of Brockport's reaper industry; Wikipedia says demolished in 2024 after a storm collapsed the roof | Whether anything is left to see (likely gone) |
| Chili Mills Conservation Area | Off Stuart Rd. along Black Creek, about 1 mi SW of West Chili | Register district (1975): 6 buildings, 2 sites, 2 structures, Greek Revival | Any description, owner and access; the Register form is not digitized and the location is restricted |
| Chase Cobblestone Farmhouse | 1191 Manitou Rd., Hilton (Parma) | About 1836 vernacular Greek Revival, small cobbles, Isaac Chase named in the record | A look and access (private) |
| Hiram Sibley Homestead | Sibleyville, Mendon | About 1827 frame Federal house built by Hiram Sibley, site of his first milling and manufacturing ventures, moved to the creek bank in 1928 | Location is restricted in the Register; position and access |
| Penfield's second earthen house | Qualtro Road, Penfield | A 2005 CITY magazine article describes a clapboarded earthen house of 1834-36 on a private road | Not on the Register; private; nothing visible of the earth walls |

## Tips
- The National Archives' copies of New York Register forms (s3.amazonaws.com/NARAprodstorage/lz/electronic-records/rg-079/NPS_NY/<ref>.pdf) answer 403 to the shell, and the web fetch tool reads one only when a web search has listed that exact address first (it read 73001200 and 96001395, refused the others). Search for the listing's name and "National Register" and look for that address in the results.
- The Cobblestone Society's catalogue (cobblestonemuseum.org/CobblestoneStructuresCatalog/...) has a page per cobblestone building with dates, stone, owner of record and current use; the shell cannot reach it, the web fetch tool can.
- livingplaces.com and parks.ny.gov are refused by the network here, so form.py's steps 3 and 4 fail quietly for New York.
- OpenStreetMap (nom.py) had the right point where the Wikipedia point missed for Richardson's, the Isaac Cox farm, Windom Hall, the mini golf and the Soldiers' Memorial Tower (tagged in "Mount Olivet Cemetery").
