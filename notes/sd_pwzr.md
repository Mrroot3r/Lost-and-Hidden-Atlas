# sd_pwzr: Yankton County, South Dakota: Czech log and stone farms, country churches and a 1912 arch bridge
state: South Dakota
region: sd
date: 2026-11-30
places: 10
file: data_sd_pwzr.py

## What this batch is
Ten places in Yankton County, South Dakota, taken from the National Register listings the Atlas lacked (Yankton, Utica, Mission Hill, Tabor): a bishop's rectory, a 1905 depot, a 1912 concrete arch bridge, two country churches, a town fire and city hall, an eight-sided machine shed, a Czech log house and two Czech rubblestone barns. Facts come from the Park Service records and the Register forms (tools/form.py) and from Wikipedia. Not checked: anything on the ground, whether the buildings still stand as described (the forms date from 1974 to 2003), service times and hours for both churches, who owns the farms now, whether the Utica fire carts are still inside. The pins for the log house, the polygonal barn and the Merkwan, Svatos and rectory entries could not be matched to a building on the aerial; each is area or site precision and the pin note says why. Red brick: only the Yankton depot is recorded yes (a Commons picture shows red brick); the rectory and St. Agnes are brick of unstated colour, so '?'. Pictures: the depot and the bridge have Commons photographs; the others have none.

## Leads
| Place | Where | What is known | What is missing |
|---|---|---|---|
| Walshtown School (80003779) | Walshtown, Yankton County, SD (43.03935, -97.31999) | One-room clapboard school of 1915 with an open bell tower, Register 1980 | The Register point is a bare crossroads field on the aerial; the school may have been moved or lost. Find where it is now |
| Utica Depot (80003755) | Moved to Pioneer Acres, Menno, SD (about 43.24, -97.57) | Milwaukee Road depot of the 1890s; Wikipedia says it was moved to a museum in Menno | Pioneer Acres' own pages for visiting hours and the depot's spot; the site's inner pages were 404 |
| Excelsior Flour Mill (76001757) | 2nd and Capital, Yankton, SD (42.86773, -97.39015) | Park Service record: 1872 to 1923, architect William Gabriel Bordeno | No Wikipedia article and no readable form; needs a local history source |
| Lewis Olson Log House, Zion Lutheran Church (Volin), Martin's Evangelical Church, Volin School, Old Catholic Church | Yankton County, SD | Register records only; their forms are photograph captions with no description | A description and condition from a local or state source |
| Pennington House, Scottish Rite Temple, Ellerman House and other Yankton houses | Yankton, SD | Register records; forms are scans | Text from the form or the city's walking-tour guide |

## Tips
- The Register forms for the Northern and Central Townships of Yankton County (1977) are short, one-paragraph descriptions for some places and photograph captions only for others; form.py shows which at once.
- Register list points for Czech farm barns are "address restricted" on Wikipedia but the Park Service list still gives a point; on the aerial a stone barn cannot be told from the other outbuildings, so use site precision.
- Wikipedia's Register list row names a depot that was moved (Utica Depot, now at Menno); check the "Moved" note before taking a Register point.
- photo_find.py look takes several minutes for five places when Commons login fails (the bot password was not accepted this session); start it in the background.
