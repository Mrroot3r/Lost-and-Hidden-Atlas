# md_jmmz: Downtown Baltimore, Maryland: towers, theatres, hotels and the 1904 fire line
state: Maryland
region: md
date: 2026-11-29
places: 14
file: data_md_jmmz.py

## What this batch is
Fourteen standing buildings in downtown and central Baltimore, the first batch for the city beyond its Carnegie libraries, the Shot Tower and the asylums: the Emerson Bromo-Seltzer Tower, the Lyric, the Hippodrome, City Hall, the Clarence M. Mitchell Jr. Courthouse, the Fidelity and Garrett buildings, the Belvedere and Kernan hotels, the 1891 Odd Fellows Hall, Mount Royal Station, the Pratt Street Power Plant, Eastern Female High School and the domed front of Johns Hopkins Hospital. The names came from the video "Old World Baltimore" (record in source/videos/20230203_7ciipS6b2eE.md); every fact is from the Park Service's Register records and forms (form.py) and Wikipedia read as raw text. Hours were read only for the Bromo Seltzer Arts Tower (its own page and the city arts office's page); the Lyric and Hippodrome are marked open with hours not found. Not checked: present use of Hotel Kernan and Eastern Female High School (Wikipedia says the school stood empty in 2019), the brick colour of the Hippodrome, Kernan, Power Plant, Eastern Female and Hopkins buildings, parking, and anything on the ground. Pins are ArcGIS PointAddress points, each looked at on the aerial; the Hopkins pin was read off the aerial onto the domed building behind the oval drive on Broadway.

## Leads
| Place | Where | What is known | What is missing |
|---|---|---|---|
| Western High School, old building | Baltimore, MD | Named in the video; Eastern's twin school, founded 1844 (Wikipedia) | which old building stands and where |
| Rawlings Conservatory, Druid Hill Park | Baltimore, MD | Named in the video as the Druid Hill Park building | Wikipedia title not found under the names tried; city's page not read |
| Scottish Rite Temple | Baltimore, MD | Named in the video | Wikipedia title not found under the names tried |
| Bonnie Blink, Maryland Masonic Homes | Cockeysville area, Baltimore County, MD | Named in the video | no source read |
| American Brewery | East Baltimore, MD | A candidate for the brewery in the video | Wikipedia title not found under the names tried |

## Tips
- The Register list for the city is split: "National Register of Historic Places listings in Central Baltimore" and "... in South and Southeast Baltimore" answer with `wiki_raw.py --rows`; "East", "North", "Northwest" and "Northeast" Baltimore titles do not exist.
- The Johns Hopkins Hospital Wikipedia coordinate falls about 190 m east of the historic domed building, on a modern tower.
