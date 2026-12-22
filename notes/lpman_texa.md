# lpman_texa: Historic mansions, Texas, Oklahoma, Nebraska and the Dakotas
state: Nebraska, North Dakota, Oklahoma, South Dakota, Texas
region: nd, ne, ok, sd, tx
date: 2026-12-22
places: 14
file: data_lpman_texa.py

## What this batch is

Fourteen historic mansions of the Plains, taken from Wikipedia's list of historic mansions: Nebraska 1, Oklahoma 2, Texas 3, North Dakota 5 and South Dakota 3. All are standing. Eleven of the twelve with a Wikipedia article were also read in the National Register record, and the Register form was read for ten (Storz, Drummond, Kelly, Beare, Carr, Coghlan, Brandt, Karcher-Sahr, Baker, Waddel); the two San Antonio houses have no article and rest on the San Antonio house registry, the Texas Historical Commission marker record, SAH Archipedia and Texas Tech's image library. Also read: the Handbook of Texas, the Texas Classroom Teachers Association, the Philbrook Museum, the Oklahoma Historical Society, North Dakota Tourism, the North Dakota Geological Survey and the Minot Daily News. Every pin was looked at on the satellite view. Not checked: present condition from any picture or visit; whether the Kelly House still takes guests as Lord Byron's Bed and Breakfast; the Dakotah Rose's own page (its listing on the state tourism site was read); whether the Baker House shows from Highway 48; whether the 1898 gazebo is still in the Storz garden. The Karcher-Sahr House and the Waddel Mansion were placed by street number and not matched to a picture. No source read names mutules, guttae or triglyphs on any of them. Sources disagree on four points, and each entry gives both: the architect of the Storz House (Thomas R. Kimball in the Register form, Fisher and Lawrie in SAH Archipedia); the architect of the Edward Steves Jr. House (Alfred Giles in two San Antonio sources, James Wahrenberger in Wikipedia's list); the years of Coghlan Castle (1906 to 1909, or 1902 to 1904 in SAH Archipedia); and the year of the Karcher-Sahr House (1911 in the form, 1910 in Wikipedia).

## Leads

| Name | Town, State | What is known | What is missing |
|---|---|---|---|
| John H. Houghton House | Austin, TX | gone, 1973 (Wikipedia's list of historic mansions, which spells it Hounghton). 307 West 12th Street, by James Wahrenberger (University of Texas Libraries picture record) | Nothing; not wanted as a place. The Austin History Center's "lost" page on it no longer opens |

## Tips

- SAH Archipedia, the San Antonio house registry (sahouseregistry.com, one page per house number, with a coordinate) and the Oklahoma Historical Society open with the web fetch tool. The registry covers most of King William Street and would do for more houses there.
- When form.py returns only photographs, the Park Service's `<reference number>_text` file held the form itself for the Brandt, Kelly, Coghlan and Baker houses. page.py needs `--all -n 60000` to print a whole form.
- Wikipedia's points for the Brandt House in Bismarck and the Waddel Mansion in Webster are both more than a kilometre off, and the one for the Karcher-Sahr House in Pierre is about 250 m off. Look before trusting them.
- The Philbrook's visit page shows this week's holiday hours above its regular ones; the regular ones are in its questions and answers.
