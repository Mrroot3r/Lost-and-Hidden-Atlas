# boyle_ky_abyp: Kentucky: Boyle County
state: Kentucky
region: ky
date: 2027-01-02
places: 20
file: data_boyle_ky_abyp.py

## What this batch is
A first full county batch for Boyle County (Danville, Perryville, Junction City and the country round them): churches,
houses, a roofless stone house, a school, a camp meeting ground, a stone bridge and Danville's Main Street. Sources are
the National Register forms and Kentucky survey forms (read with tools/form.py), the Advocate-Messenger for the William
Crow House, and Wikipedia for Elmwood and the county list. Pins were looked at on dated aerials. NOT checked: anything on
the ground, owners today, service times and parking. Churches are marked to be seen from the street.

## Leads
| Place | Where | What is known | What is missing |
|---|---|---|---|
| William Thompson House | near Perryville (37.6838, -84.9173 from the form's grid) | 1982 form: stone house of about 1800, a hospital in the 1862 battle, not visible from the road | No house at the converted point |
| Caldwell House | Caldwell Road, east of the Salt River (37.6372, -84.8535) | 1982 form: stone house of the 1830s or 1840s, stuccoed, seen from the road | No house at the converted point |
| Spring Hill (Thomas Lillard House) | US 150 south of Danville | Register form: brick house of 1858 to 1860, portico added 1940 | The Register point is in trees |
| Tank Pond Railroad Underpass | Tank Pond Road, near Mitchellsburg | Register form: sandstone arch with a 1915 date stone | Could not find it on a map or aerial |
| Cincinnati Southern culvert | west of Buster Road (37.6985, -84.7800) | Register form: rusticated limestone arch of 1876, in farm fields | Hidden by trees; may not be seen from a road |
| Clifton Road Culvert | beside Clifton Road (37.6422, -84.6955) | Register form: dry-laid culvert with a pointed arch, mid 1800s | Cannot be seen from the air |
| Helm-Gentry House and Warrenwood | US 127 north of Danville; south of Danville | The other two Gothic villas (1852 and 1856) of the same nomination as Mound Cottage | Addresses and pins |
| Forest Hill, Pleasant Vale, Melrose, Roselawn, Cambus-Kenneth | country north and east of Danville | Early brick mansions with typed Register forms | Pins and a look from the road |

## Tips
- tools/form.py prints "THIS FILE BEGINS WITH THE LISTING'S REMOVAL" on ordinary 10-900 forms here, probably because of the "removed from the National Register" check box. Read the first page before believing it.
- Boyle's 1980s Kentucky forms are handwritten but neat, and give grid references. Render pages 1 and 2 to read them.
- USDA aerials to May 2024 (planetarycomputer naip) showed the William Crow House better than Esri did.
- The Register list's point for the Junction City Municipal Building falls on house lots; it is at Shelby and Lucas Streets.
