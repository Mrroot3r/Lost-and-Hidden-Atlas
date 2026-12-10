# leads_yryx: Leads: Culp House, Kents Hill School, Andover iron works and others
state: Maine, New Jersey, South Carolina, Virginia
region: mec, njn, njs, sc, va
date: 2026-12-10
places: 5
file: data_leads_yryx.py

## What this batch is
A scheduled leads run: sixteen leads from `tools/leadq.py next 16`. Outcomes (in `tools/lead_yryx.py`): 5 added, 2 onmap, 3 gone, 4 nosource, 2 later, 0 dropped; none left untouched.

Added: the Culp House in Union, South Carolina (Register record, whose form is photographs only; Wikipedia; HMdb marker 13542; Roots and Recall); Atlantic City Fire Station No. 4 (New Jersey Historic Trust page and a Firehouse.com story giving 2700 Atlantic Avenue; no build year was found, so `years` is empty and `conf='mixed'`); the Kents Hill School Historic District at Readfield, Maine (the 1979 Register form, read in full); the ironmaster's house and Andover Iron Works site in Andover, New Jersey (three HMdb markers and the Revolutionary War New Jersey site; the markers disagree on the house's age, about 1700 against works begun in 1760, and both are given); and the 1911 Benedictine school building at 304 North Sheppard Street, Richmond, now Cristo Rey Richmond High School (SAH Archipedia read with the web fetch tool, Richmond BizSense). Red brick was settled from Wikimedia Commons photographs for the Culp House, the fire station and the Benedictine building; the Kents Hill and Andover answers are `?`. Pins checked on the aerial; the Andover pin was moved about 20 m off the road edge onto the house. Not checked: interiors, parking, whether the fire station still houses a working company, and the owner of the Culp House.

Onmap: the Masonic Widows and Orphans Home in Louisville (`masonic-widows-orphans-home-louisville`) and Wittenberg's campus (its oldest building, `recitation-hall-wittenberg`, was already added from the same video). Gone: the Grand Opera House in Evansville (razed 1962), Corse Payton's Lee Avenue Theater in Williamsburg (its corner rebuilt as the Roebling Theater in 1918-19, now Congregation Adas Yereim at 27 Lee Avenue), and the Imperial Bathhouse in Hot Springs (razed for the Grand Promenade, no year). Nosource: the Green Island railroad shops (nothing read says whether the water tower stands), Cambridge State Hospital in Minnesota (wikis only, no owner page), and two video names where the building meant could not be told (an Odd Fellows hall in Victoria; a normal-school dormitory in Superior). Later: Hunter's Ironworks in Stafford County (Encyclopedia Virginia answered 403; nothing read says who owns the foundations or whether they may be visited) and the Patterson Building in Denver (the Denver Public Library records answered 405).

Where I hesitated: the Wittenberg lead was a whole campus and was closed as onmap against Recitation Hall; the Lee Avenue Theater is closed as gone, though the 1919 Roebling Theater on its corner stands and could be a place of its own; the Benedictine building's "1911" was not recorded as a build date, because the source gives only the year.

## Leads
| Place | Where | What is known | What is missing |
|---|---|---|---|
| Roebling Theater (Wilson Theater), now Congregation Adas Yereim | 27 Lee Avenue, Williamsburg, Brooklyn, NY | Brownstoner: a 1,000-seat movie theatre of 1919 by Groenberg and Leuchtag, Renaissance Revival, on the site of the Lee Avenue Theater | A second source and a pin |
| Odd Fellows Hall, Wharf and Fort Streets | Victoria, BC (48.4252, -123.3695, Wikipedia) | Wikipedia stub: built 1862, now The Keg restaurant | Any fuller source (the University of Victoria pages read empty) |

## Tips
- SAH Archipedia's Buildings of Virginia (`archipediavm.upress.virginia.edu`) resets the shell's connection; the web fetch tool read it.
- The pictures tool's `look` on three places ran past two minutes; start it in the background as PROMPTS.md says.
