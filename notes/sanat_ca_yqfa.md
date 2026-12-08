# sanat_ca_yqfa: Tuberculosis sanatoriums, California
state: California
region: ca
date: 2026-12-08
places: 6
file: data_sanat_ca_yqfa.py

## What this batch is

Six California places of the tuberculosis sanatorium pass: the Barlow Sanatorium in Elysian Park, Los Angeles (now the Barlow Respiratory Hospital, its 1927 hospital building standing); the ruins of San Francisco's Hassler Health Farm (rock walls and steps in the Pulgas Ridge Open Space Preserve, San Carlos); the Tri-County Tuberculosis Sanatorium at Ahwahnee (Madera, Merced and Stanislaus counties; now Ahwahnee Hills Regional Park); Kern County's Stony Brook Retreat at Keene (Nuestra Señora Reina de La Paz, the César E. Chávez National Monument, with the 1929 children's preventorium restored as a conference center); Camp Bothin near Fairfax (Manor House of the Bothin convalescent home, on the land of the Arequipa Sanatorium); and the burying ground of the Weimar Joint Sanatorium (Weimar Cemetery, Placer County). Sources read: Wikipedia (Barlow Respiratory Hospital, Hassler Health Farm, Ahwahnee, Arequipa Pottery, Bothin, Scouting in California, Weimar University, Weimar, César E. Chávez National Monument, List of sanatoria in the United States); the National Register record and form for La Paz (11000576); the Park Service's plan-your-visit pages for the monument; the Barlow hospital's history and rebuilding pages; the Midpeninsula Regional Open Space District's Pulgas Ridge page; the Friends of Ahwahnee Hills Regional Park's home and history pages; Genealogy Trails' Weimar cemetery history; Walking Redwood City (2018); Marin Magazine on Camp Bothin. Not checked: which other old buildings stand at Barlow; whether any Arequipa Sanatorium building survives at Camp Bothin and where Manor House is on the ground; what (if anything) of the Weimar sanatorium stands on the Weimar University campus, and whether the Weimar cemetery may be visited; the monument's visitor center hours (the Park Service pages read gave none); brick for every place (all '?'). Web search was not available to this session (the turn's search budget was spent), and the shell could reach almost no site but Wikipedia and the Park Service's NPGallery, so every other page was read with the web fetch tool.

## Leads

| Place | Where | What is known | What is missing |
|---|---|---|---|
| Arroyo del Valle Sanitarium (Del Valle Preventorium, Del Valle Farm) | Livermore, CA (Wikipedia 37.67432, -121.75441) | Wikipedia: Alameda County's TB sanitarium, opened as a preventorium in 1918; buildings by architect Henry H. Meyers of San Francisco; opened in 1918 with 280 beds, run by Alameda County from 1925; closed about 1960; demolished in the 1990s; now Camp Arroyo, run by the East Bay Regional Park District | Whether anything old is left at Camp Arroyo; the park district's access rules |
| Weimar Joint Sanatorium buildings | Weimar University, Weimar, CA (39.03682, -120.97639) | Genealogy Trails: opened November 17, 1919; rebuilt in concrete by H. H. Weeks after the June 19, 1921 fire; 24 buildings and 550 patients in 1948; closed 1972 | Which buildings stand on the campus and whether visitors are welcome (weimar.edu and newstart.com pages failed through the fetch tool) |
| Pottenger Sanatorium | Monrovia, CA | Wikipedia (Francis M. Pottenger Jr.): founded by Francis M. Pottenger Sr.; in 1940 the son bought some of its cottages for his own hospital, which closed in 1960; a 2011 Monrovia Patch article (Jim Wigton) is cited by the List of sanatoria | Any surviving cottage, its address and a source on what stands |
| Maryknoll Sanatorium | Monrovia, CA | Wikipedia (Maryknoll Sisters): bought in 1930 to treat Asian tuberculosis patients; replaced by a modern hospital in the 1950s | Whether anything old is left |
| La Viña Sanitarium | Altadena, CA | The List of sanatoria in the United States gives 1909 | Any source on what is left (the area burned in the January 2025 Eaton fire) |
| Mother Cabrini's preventorium | Burbank, CA (Woodbury University site) | Wikipedia (St. Robert Bellarmine Church, Burbank): Cabrini built a school, chapel and preventorium for girls on 475 acres in the Verdugo Mountains | What survives (chapel?) and where |
| Idyllwild Sanatorium | Idyllwild, CA | Wikipedia (Idyllwild, Pine Cove, and Fern Valley): built 1901 for tuberculosis patients, soon remodelled as the resort Idyllwild Among the Pines | Whether the building stands |
| Olive View Sanatorium | Sylmar, Los Angeles, CA | Wikipedia: founded 1920; the 1970 hospital collapsed in the 1971 earthquake and was imploded in 1973; present hospital 1987 | Whether any 1920s building is left (probably none; the present buildings are modern) |
| Sample Sanitarium; El Sausal Sanitarium | Fresno; Salinas, CA | Named (1913; 1922?) in the List of sanatoria in the United States, no article | Everything |
| Sierra Madre Villa; Las Encinas Sanitarium | Pasadena, CA | Named (1887; 1904) in the List of sanatoria | Whether either was a TB sanatorium and what is left |
| City of Hope (Los Angeles Sanatorium) | Duarte, CA | Wikipedia: Jewish Consumptive Relief Association sanatorium opened January 11, 1914 in two canvas cottages; over 30 buildings by the 1920s | Whether any sanatorium-era building survives on the medical center campus |

## Tips

- The shell's network reached Wikipedia (raw text and the search page, `index.php?search=...&fulltext=1`) and NPGallery, and nothing else tried: asylumprojects.org, nps.gov, openspace.org, ahwahneepark.org, sierranewsonline.com, livingnewdeal.org, walkingredwoodcity.com and laparks.org all failed to connect with `page.py`; the web fetch tool read most of them. The Wikipedia API (`api.php`) and repeated search pages answered 429.
- Wikipedia's search page (`page.py --all` on `https://en.wikipedia.org/w/index.php?search=<words>&fulltext=1&limit=100&ns0=1`) found most of California's sanatorium articles in one request when web search was unavailable; the "List of sanatoria in the United States" has a California section.
- The Belgum Sanitarium ruins in Wildcat Canyon Regional Park (Richmond) are a sanitarium for "nervous disorders", not tuberculosis; Rockhaven in Glendale was likewise not a TB sanatorium. Left out of this pass.
