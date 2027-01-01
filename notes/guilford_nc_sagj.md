# Guilford County, North Carolina (guilford_nc_sagj): paused mid-batch, January 1, 2027

## What this batch is
Unfinished: no places written yet. County claimed on the claims branch as nc "Guilford" (keep the claim).
Batch file comes from `tools/new_batch.py nc "Guilford"` (key guilford_nc_sagj). Next: write entries, photos and stars, built.py dates, pincheck, smoke test, pull request.

20 chosen, with pins. All but magnolia looked at on 2025-26 aerials and standing (magnolia needs its own pincheck; guilfordmill, enterprise and palmer pins were moved onto the building):
- mcculloch 35.96157,-79.92769 McCulloch Gold Mill / Castle McCulloch. 1832 granite engine house; ruin restored and rebuilt in the 1980s (WRAL story 19713323); event venue, owner kept it in 2025 (yesweekly); acc ask. NR 79001717.
- jeffstd 36.07283,-79.79057 Jefferson Standard Building, 1922-23, Charles C. Hartmann, terra cotta and granite, 374 ft (Wikipedia). NR 76001326.
- westmkt 36.07294,-79.79288 West Market Street Methodist, 1893-98, S. W. Foulk, Richardsonian Romanesque, windows from the 1893 German pavilion (Wikipedia).
- foust 36.06718,-79.80790 Julius I. Foust Building, UNCG, 1891, Epps & Hackett, builder Thomas Woodroffe (Wikipedia).
- fire 36.07613,-79.79105 Central Fire Station, 1925-26, Hartmann, tower gone early 1950s (Wikipedia); survey says "overbuilt".
- revolution 36.09901,-79.77859 Revolution Cotton Mills, 1900 on, closed 1982, reused (Wikipedia "Revolution Cotton Mills").
- preyer 36.07318,-79.79361 Preyer Federal Building, begun Dec 1931, dedicated July 6, 1933, Murphy & Olmsted, builder George H. Rommel, Art Deco (Wikipedia).
- guilfordmill 36.160575,-79.977945 Old Mill of Guilford, Beaver Creek; 1767 (america250.nc.gov blog) vs 1822 (Wikipedia); 24-ft red wheel. Its own site answers 403: leave it. Visit Greensboro lists daily 9-5.
- haley 35.97961,-79.99170 John Haley House, 1786 (Wikipedia, record) vs 1768 (dncr.nc.gov marker J-58), Flemish bond brick. Historical Park Saturdays (ncfieldfamily, not the owner's page).
- mendenhall 35.99275,-79.94876 Mendenhall Homeplace, 1811, bank barn; tours by appointment only (mendenhallhomeplace.com).
- bumpas 36.07242,-79.80308 Bumpas-Troy House, 1847 Greek Revival brick, two-story portico; inn 1992-2016 (Wikipedia).
- deepriver 36.03087,-79.96515 Deep River Friends Meeting, brick, 1874-75 (Wikipedia, marker J-49), 1830 "uppin' blocks".
- buffalo 36.10938,-79.77983 Buffalo Presbyterian, 1827 brick made on the property (marker J-33), 1920 additions by Harry Barton, graves from 1775.
- hillside 36.08448,-79.79248 Julian Price House, 1929, Hartmann, Tudor, private; view only.
- stadium 36.07933,-79.77816 War Memorial Stadium, dedicated Nov 11, 1926, triple-arched entrance; Leonard White Jr. and Harry Barton (record).
- enterprise 35.95922,-80.00753 Enterprise Building, 305 N Main, High Point, 1935, third floor 1945, Art Deco cast stone, Tyson Ferree, R. K. Stewart & Son.
- gardner 35.98517,-79.89490 Gardner House, 1827 brick, arch-linked double chimney, gold mine site; private.
- palmer 36.06790,-79.62424 Charlotte Hawkins Brown Museum (Palmer Memorial Institute, 1902-1970s); Tue-Sat 9-5, free (historicsites.nc.gov).
- hillsdale 36.20030,-79.84452 Hillsdale Brick Store, c. 1860 two-story brick (state survey GF0035); Wikipedia has an article, not read yet.
- magnolia 36.06648,-79.78360 Magnolia House, 442 Gorrell St, 1889, Green Book hotel (Wikipedia "Magnolia House"); lunch three days a week.

## Leads
| lead | why not done |
|---|---|
| Low House, Whitsett (NR 78001957), 36.05066,-79.57089 | spare; 1820s brick, house seen on aerial |
| Thomas Scott House (NR 84002328), 36.16975,-79.79199 | spare; c. 1821 brick, seen on aerial |
| Oak Ridge Military Academy, Alumni Hall (1914, C. Will Armfield), 36.17521,-79.98673 | spare |

## Tips
- The state survey (ArcGIS layer in state-surveys.md, where County='Guilford', 7,733 records) gave good pins; name the fields, never owner names.
- files.nc.gov answers 403 to the shell, and the Park Service has no NC forms scanned: use Wikipedia, dncr.nc.gov marker pages and the survey.
- ncpedia.org and oldmillofguilford.com answer 403: left alone. Wikipedia's API answered 429; tools/wiki_raw.py worked.
