# clinton_ia_adkx: Iowa: Clinton County
state: Iowa
region: ia
date: 2026-12-31
places: 24
file: data_clinton_ia_adkx.py

## What this batch is
The National Register listings in Clinton County that the Atlas did not have, read from the Park Service record and
nomination (tools/form.py), plus the old Clinton High School. Pins were set on aerial pictures of 2018 to 2025 and all
24 have a Wikimedia picture. Not checked: nothing on the ground, interiors, owners beyond what a source says, hours
(the Delmar depot museum gave none; St. Boniface "by appointment" comes from an old Travel Iowa listing). The Wilson
District 7 School was last seen on a 2020 aerial. The Grand Mound pictures are from 2018. No parking points: no mapped
lots near the rural and small-town places.
Skipped: City Hotel, Wheatland (07001031), lawn and sheds where it stood in pictures of 2024 and earlier releases.

## Leads
| Place | Where | What is known | What is missing |
|---|---|---|---|
| Henry and Elizabeth Guenther House | Wheatland (41.8333, -90.8432) | National Register 100012699; house visible 2024 | No record page or form read |
| Iowa Mutual Insurance Company Home Office | DeWitt, 509 9th Street | National Register 100010667 | No record page or form read |
| Ames Creek Bridge | 300th Street near DeWitt (41.8503, -90.5100) | National Register 98000802, 1912 | Aerial does not show it is still the old bridge |
| Helvig-Olson Farm | 2008 260th Street, Grand Mound | National Register 00000924, barn 1937 | Left out as plain; write if wanted |
| Eagle Point Park stone lookout tower and footbridge | Clinton (41.89405, -90.17368) | Iowa survey: 1937, stone; tower seen on 2025 aerial | A source that describes them |
| Shaff Stone Barn | Shaffton (41.75590, -90.33779) | Iowa survey 23-00196: stone, 1840 | No barn seen at the survey point |
| Stone barns and smoke houses | near Low Moor, Welton, Goose Lake | Iowa survey 23-00192, 00195, 00212, 00213, 00233 | A source beyond the survey; aerial check |
| Elk Run (Haun) Mill | Hauntown (42.00087, -90.19795) | Iowa survey: 1874, frame | Aerial shows a roof in trees; needs a source and picture |
| DeWitt Opera House; old county jail | DeWitt (41.82234, -90.53888; 41.82616, -90.53630) | Iowa survey: 1878; 1855 | Sources, aerial check |
| Stiers Opera House | Grand Mound, 512 Smith Street | Iowa survey: 1891 | A source |
| Walter E. Bort Stone Tower Studio | Clinton, 722 S 12th Street | Iowa survey: 1923, stone | A source and picture |
| W. J. Young Company Machine Works | Clinton, near S 1st Street | Delisted National Register 76000754 | Whether anything stands |

## Tips
- tools/gaps.py left out 12000792 (Clinton High School and Public Library), probably a same-name match elsewhere.
- The Wikipedia county list names a Commons picture for almost every listing here.
- The Iowa survey has exact points (county prefix 23- for Clinton); several fixed Register points that were far off.
- Wikimedia refused many preview downloads (429); photo_find.py look on several places at once can run past 10 minutes.
