# towns_qbvm: New Jersey town centres: Hope, Lambertville, Ledgewood
state: New Jersey
region: njc, njn
date: 2026-12-22
places: 3
file: data_towns_qbvm.py

## What this batch is
Three New Jersey town centres, each one entry of kind town, drawn from the National Register's list of districts the Atlas lacked (`gaps.py nj --districts`; 12 shown, 230 left in the state, 100 of them town centres): Hope (Warren County, the Moravian village of 1769 to 1808), Lambertville (Hunterdon County) and Ledgewood (Morris County). Sources: the Park Service record and nomination form of each (read with `form.py`) and the Wikipedia article for each (`wiki_raw.py`); the nominations of Hope (1973) and Lambertville (1983) are old scans whose text layer has OCR slips, so only dates and names that read cleanly were used, and a wagonmaker's shop date in the Hope form that read as 1737 was left out. Not checked: what stands today (the Hope entry rests on the 1973 nomination), opening hours of the King Store and Homestead museums in Ledgewood (none found), owners, and parking (only the Lambertville lot by the river bridge was seen on the aerial; Hope and Ledgewood have no parking point). Brick: Hope is `some` because the nomination says red brick arches and chimneys typify its buildings; Lambertville and Ledgewood are `?` because their forms say brick or brick stacks without a colour. Districts looked at and set aside as nosource (their forms are photograph captions only and Wikipedia had no building years): Wallpack Center, Marshallville, East Millstone, Middletown Village and Rancocas Historic Village. No picture was added.

## Leads
| Place | Where | What is known | What is missing |
|---|---|---|---|
| Rancocas Historic Village | Rancocas, Westampton Township, Burlington County, NJ (40.01046, -74.86650) | Wikipedia: Quaker meeting house of 1772 with Flemish bond brickwork, Friends school of 1822, 46 contributing buildings; the form's photo captions name the Ezra Haines House, Henry Hallowell Leeds House, David Woolman House, a blacksmith shop and the fire company | A source with a description of the village; the 1975 form is photographs only |
| Middletown Village (Kings Highway) Historic District | Middletown, Monmouth County, NJ (40.39334, -74.11271) | Form photo captions name Marlpit Hall, the Taylor houses, Bowne House (Rising Sun Tavern) and the Reformed and Christ churches | The form's description text did not read; a second source with building years |
| East Millstone Historic District | East Millstone, Franklin Township, Somerset County, NJ (40.50138, -74.58017) | Canal and railway village, independent borough 1873 to 1949 (Wikipedia); the form names the Laurie rubber factory, Chester and Sons store and the Dutch Reformed church | Building years; the form is captions only |
| Wallpack Center Historic District | Wallpack Center, Sussex County, NJ (41.15673, -74.87805) | Eight contributing buildings; Methodist church of 1871 in Italianate style (Wikipedia); inside Delaware Water Gap National Recreation Area | The Park Service's own page (nps.gov did not answer from here) |
| Marshallville Historic District | Marshallville, Upper Township, Cape May County, NJ (39.31007, -74.77724) | Form captions name a shipyard site, glass works site, the site of Steelman Tavern and the Mill Creek bridge | Any text about the village |

## Tips
- For a district listed in the 1970s or 80s, `form.py` may return only the photograph pages (Rancocas, Wallpack Center, Marshallville, East Millstone, Middletown Village all did): check with `wc -c research/forms/<number>.txt` and a grep for "Significance" before spending time on it. Forms from the 2010s (Ledgewood) are long and full.
- nps.gov answered `page.py` with a timeout in this run; the nps.gov/places pages could not be read.
