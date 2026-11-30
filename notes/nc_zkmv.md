# nc_zkmv: North Carolina: Granville and Vance counties
state: North Carolina
region: nc
date: 2026-11-30
places: 13
file: data_nc_zkmv.py

## What this batch is
Thirteen places in Granville and Vance counties, on the Virginia line: the Granville County Courthouse and the old county jail at Oxford, the Central Orphanage (Cheatham Building), Salem Methodist Church, Brassfield Baptist Church and Red Hill in Granville; St. John's Episcopal Church at Williamsboro (1773), Burnside, Ashland, the 1908 fire station and the old courthouse at Henderson, St. James at Kittrell and West End School in Vance. North Carolina had 91 places, the fewest of any state or province, and these two counties were the ones the tools named. Facts come from the State Historic Preservation Office's copies of the National Register forms (files.nc.gov/ncdcr/nr/GV and VN numbers, read with page.py; the Park Service copies were only placeholders), Wikipedia (wiki_raw.py) and the State's historical-marker pages. Not checked: nothing on the ground; parking.py was not run, so no parking points; hours (only the county museum's 2023 notice was found, and it is not tied to the old jail); owners; interiors. Pins checked on the aerial: the geocoder put the courthouse 40 m off, and Wikipedia's points for Salem church, the orphanage and Red Hill were moved onto the buildings. The Granville historical-museum photograph on Commons shows a different building, so the jail has no picture.

## Leads
Not finished: the other Granville and Vance listings (Hill Airy, Abrams Plains, Rose Hill, Brookland, Edgewood, Pool Rock, LaGrange, Belvidere, Machpelah, Pleasant Hill/Hawkins House, Zollicoffer's Law Office, Mistletoe Villa, Maria Parham Hospital, Henderson Institute library, the Henderson business district itself, Oxford Historic District). Their forms are on files.nc.gov; most are private farms.

| Place | Where | What is known | What is missing |
|---|---|---|---|
| Granville County Museum | Oxford, NC (36.3118, -78.5877) | County notice (granvillecounty.org/?p=37845): open Tue-Thu 10-4 at 1 Museum Lane and 110 Court Street | Which building is the old jail and which the museum; hours confirmed |
| Zollicoffer's Law Office | Henderson, NC (36.3283, -78.4014) | Built 1881 per the Henderson district form VN0017 | A description and where it stands |

## Tips
- files.nc.gov/ncdcr/nr/<county letters><four digits>.pdf (GV Granville, VN Vance) reads with page.py where the Park Service form is a placeholder; a web search for "files.nc.gov ncdcr nr <name>" finds the number, and the numbers are not in listing order (many guesses are 404).
- A scheduled run of photo_find.py look on five places took over ten minutes in the foreground and was killed; start it with nohup and read the log.
- check.py refuses archw text that says "likely"; put the hedge in the story, not the source line.
