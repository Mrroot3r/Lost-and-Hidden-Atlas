# rock_txla: Carved rocks & caves with a history: Texas, Oklahoma, Louisiana & Arkansas

## What this batch is

Carved rocks, caves and rock formations that people used, carved or told stories about, in Texas (7), Oklahoma (5), Arkansas (6) and Louisiana (1): 19 places. All are `cat='rock'`. Every place was written from pages opened for it: park and forest agencies, National Register forms, state encyclopedias, historical markers, newspapers and Wikipedia.

What was not checked, or is loose:

- Autograph Rock: the Register keeps its address restricted and the owner takes visitors only through the Cimarron Heritage Center, so the pin is on the Heritage Center and the text says so.
- Scenic Mountain: the pin is the middle of the park; no source gives a position for any one carving.
- Rock Mary and Wonderland Cave: no source says how well either shows from the road.
- Wolf Rock Cave: the visitor's reading fell in the creek bottom; the pin was moved about 60 yards onto the steep bank in the LiDAR. Someone on the ground could settle it.
- Robbers Cave: the outcrop is certain, which crack is the cave is not. No 1 m LiDAR there.
- Old Spanish Treasure Cave: opening days only on third-party pages, so hours are "?".
- Enchanted Rock: the state's page gives the Summit Trail as 0.8 mile and does not say one way or round trip, so `trail_way` is not set.
- Alabaster Caverns, Longhorn Cavern and Old Spanish Treasure Cave: tour prices not read. Heavener Runestone: the museum's exact hours (Mar-Sep 10-6, Oct-Feb 9-5) are for the gift shop; the park is open 8 a.m. to dark.

## Leads

| Name | Town, State | What is known | What is missing |
|---|---|---|---|
| Home Valley Bluff prayer rock | Nail, AR | "Gloria Patri Et Filio Et Spiritui Sancto" cut in the back of a boulder in a large bluff shelter; undated; blamed on de Soto's men, 1820s farmers or a Civil War soldier (Arkansas Democrat-Gazette, February 15, 2021) | Who owns the land, whether visitors are welcome, a position. No second source found |
| Mystic Caverns | Newton County, AR | "Adam Kolbe Wilcockson April 16, 1919" cut on a formation; about 36.11961,-93.12666; closed since 2021 | Whether it will reopen; more of its story |
| Pivot Rock and Natural Bridge | Eureka Springs, AR | Roadside attraction for over a century; upside-down pyramid of rock; Jesse James legend probably made up for trade; GNIS 36.43147,-93.74937; Atlas Obscura | Whether it is open now; a source better than Atlas Obscura |
| Bull Shoals Caverns | Bull Shoals, AR | Saltpetre and moonshine by Wikipedia; 36.37959,-92.58401 | A second source; hours |
| Cascade Caverns | Boerne, TX | Hermit legend and an 1878 novel, tours from 1875, dance hall of the 1930s now the gift shop; 226 Cascade Caverns Road; Wikipedia 29.764,-98.681 | Hours, the owner's page |
| Balanced Rock | Fredericksburg, TX | GNIS 30.3277,-98.85644; remembered as blown up by vandals in 1986 | Any source for the story |
| Castle Rock | Kenton, OK | GNIS 36.91864,-102.82882; private; a Coronado inscription is talked of | Any source for the inscription; access |
| Red Rock Canyon | Hinton, OK | California Road stop with wagon ruts; privately run park; Wikipedia 35.44922,-98.352 | Hours, a source for where the ruts are |
| Murrell's caves | Kisatchie National Forest, LA | Outlaw John Murrell's hideouts in story, "waybills" carved on trees and rocks, dynamited by the Forest Service about 1942 (Stephen F. Austin State University) | A position; whether anything is left |

## Tips

- The shell cannot reach the state park, Forest Service, NPS or Encyclopedia of Arkansas pages; the web fetch tool reads them in a session with a person present. National Register forms open from the shell.
- `tools/parking.py` had the lots for nearly every park here, by name ("Main Tracksite Parking").
- Overpass answered nothing useful from this machine on the day. GNIS through carto.nationalmap.gov was slow but worked for named rocks.
- For arches, naturalarches.org gives UTM readings that agree with GNIS.
- Pages of show caves often leave out the old uses (stills, dance halls, gunpowder); the Texas Speleological Survey and state highway magazines have them.
