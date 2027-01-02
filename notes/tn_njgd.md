# tn_njgd: Tennessee: Meigs and Van Buren Counties
state: Tennessee
region: tn
date: 2027-01-01
places: 21
file: data_meigsandvanburen_tn_njgd.py

## What this batch is
Seventeen places in Meigs County (Decatur, Ten Mile, Big Spring) and four in Van Buren County (Spencer), one batch for two thin counties. Meigs comes from the Register's 1980-81 county survey forms (tools/form.py), Van Buren from the state survey of old buildings, the county's history page, two Register forms and Commons photographs. Every pin was set on the state's leaf-off aerial and checked with pincheck. Nine places have pictures. NOT checked: nothing was visited; whether most private houses are lived in; hours (museum, Burritt library); whether the old Highway 30 bridge is open to cars; the James R. Gettys House, Smith law office and bank buildings are matched by position, and only the last two by photograph.

## Leads
Places you read about and could not finish. One row each; delete the example row. Leave the table header.

| Place | Where | What is known | What is missing |
|---|---|---|---|
| Big Sewee Creek Bridge | north Meigs County, TN (35.59373, -84.71268 listing point) | NRHP 82003995, Champion through truss of 1914; a 2013 visitor says closed 1985 and still standing | Not visible on the aerial at the listing point; a position |
| Surprise Truss Bridge | Ten Mile, TN (35.64756, -84.63262) | NRHP 82004031, Champion bedstead truss of 1917 | The road now crosses on another bridge; whether the truss stands |
| Hutsell Truss Bridge | Ten Mile, TN (35.61363, -84.68761) | NRHP 82004024, Champion truss of 1910, "deteriorated" in 1981 | Only trees on the aerial |
| Gunstocker Creek Bridge | Georgetown, TN (35.30249, -84.94331) | State survey MG-276, Champion bedstead truss | Only trees on the aerial |
| James R. Gettys Mill | Sewee, Meigs County, TN (35.59218, -84.67830) | NRHP 82004021, the county's only standing mill in 1981 | Nothing shows on the aerial |
| James Cowan House | Big Spring, TN (35.37662, -84.93345) | NRHP 82003994, about 1840, two-story frame and log; stands on the aerial; behind a gate in 2013 | Held back as not seen from a public road |
| Ewing House | Ten Mile, TN (35.66768, -84.72702) | NRHP 82004018, Queen Anne of 1905, stands on the aerial | Held back as plainer |
| Jim Godsey House; James Turk Griffith House | Meigs County, TN (35.52520, -84.85157; 35.64855, -84.68814) | NRHP 82003999 (1910 I-house), 82004022 (about 1850 log dogtrot, covered) | Plainer; both stand on the aerial |
| G. W. Shiflett Barn; H. C. Shiflett Barn | Georgetown, TN (35.31027, -84.91481; 35.34461, -84.91932) | NRHP 82004013 and 82004014, cantilever barns of the 1860s-80s; a 2013 blog photographed both | Which barn at the G. W. point is the log one; the H. C. point is woods |
| Scott Hooper Garage; McKenzie Windmill | Georgetown, TN (35.35622, -84.91557; 35.35647, -84.91526) | NRHP 82004010 (stone garage 1928), 82004011 (Aermotor windmill 1931) | Whether the metal-roofed building is the stone garage; windmill not seen |
| John M. Black Cabin; Andy Wood Log House | Meigs County, TN | NRHP 82004016, 82004015 | Cabin not told apart from the house at the point; Wood point is woods |
| Rocky River Crossing and Road | Van Buren County, TN (35.59471, -85.52100) | NRHP 06001038, a fifth of a mile of roadbed and ford used on the Trail of Tears; private land | Any public way to see it |
| Clark House and old post office | Spencer, TN (east side of the square) | State survey VB-119 (1907, ornate chimney), VB-120 (1917) | A picture; whether the post office still stands |
| Camp Clements | Caney Fork, Van Buren County, TN (35.79759, -85.52105) | State survey VB-29, county history: vocational camp of 1927-28 | Which building is the old lodge |
| Welchland School; Highland church | Van Buren County, TN (35.64244, -85.50518; 35.69013, -85.54441) | State survey VB-80 (1930), VB-66 (1920) | A second source or a picture |
| Indian Springs Covered Bridge | Fall Creek Falls, TN | Lead already in LEADS.md | Still not checked |

## Tips
- Meigs County's Register forms carry UTM points and full descriptions; form.py reads them all. Its state survey points are close.
- The state's leaf-off export (tnmap.tn.gov BASEMAPS/IMAGERY_WEB_MERCATOR/MapServer/export) settled every pin; Esri's newest there is 2020-2023.
- Brian Stansberry's Commons files ("...-tn1.jpg") cover several places; photo_find look --words "Meigs County Tennessee tn1" or "Burritt College" finds ones it says it lacks.
- Buchanan House (82003996), Feezell Barn (82004019) and MacPherson House (82004027) do not show on the aerial and were skipped as gone.
