# sanat_swst_mtfk: Tuberculosis sanatoriums, Colorado, New Mexico and Arizona
state: Arizona, Colorado, New Mexico
region: az, co, nm
date: 2026-12-08
places: 10
file: data_sanat_swst_mtfk.py

## What this batch is

Ten tuberculosis places in Colorado, New Mexico and Arizona, none on the Atlas before: in Colorado, Cragmor Sanatorium (Main Hall at UCCS, which kept only its front wall in the 2002 renovation), the Modern Woodmen Sanatorium at Mount St. Francis (entered for its restored tent-cottage), the Glockner Sanatorium's restored hut beside Penrose Hospital, Red Crags in Manitou Springs (now a bed and breakfast) and the Jewish Consumptives' Relief Society campus in Lakewood (now Rocky Mountain College of Art and Design); in New Mexico, the Valmora Sanatorium historic district and the 1930 building of St. Joseph Hospital in Albuquerque; in Arizona, the Desert Sanatorium buildings at Tucson Medical Center, the Tubercular Cabin of the Desmont Sanitarium at the Cave Creek Museum, and the Whipple tuberculosis hospital at Prescott (Fort Whipple Museum). Sources: Wikipedia as raw text (`wiki_raw.py`, and `--rows` on 40 county Register lists in the five states), the National Register records and forms read by `form.py` (JCRS 80000905 and the Tubercular Cabin 01001172 read as text; Valmora 95000286 is a scan with no usable text; St. Joseph 82003316 holds only photo captions), UCCS Scribe, the Colorado Springs Gazette (2012), Mental Floss, History Colorado, the Sisters of St. Francis's history page and KGUN 9 (2024), all read with the web fetch tool. Every pin was looked at on the Esri aerial; Valmora's was moved onto the quadrangle building and St. Joseph's onto the Y-shaped building. Not checked: Utah and Nevada gave no candidate (no county Register list in either state names a sanatorium or TB hospital, and the web search budget was spent before they could be searched); which Modern Woodmen buildings stand at Mount St. Francis; Valmora's present owner and use; which Whipple buildings date from the TB years; red brick everywhere (no source gave a colour, except St. Joseph's brown brick); hours for the Cave Creek Museum, the Fort Whipple Museum and Red Crags (no page read gave any).

## Leads

| Place | Where | What is known | What is missing |
|---|---|---|---|
| Fitzsimons Army Hospital, Building 500 | Aurora, Colorado, Anschutz Medical Campus (about 39.7452, -104.8376) | Army TB hospital from 1918, largest TB hospital in the US by the mid-1920s; Building 500 built 1939–41 under L. M. Leisenring of blended face brick, Texas sandstone, Yule marble; Eisenhower's 1955 suite restored (Wikipedia) | Left out: Wikipedia calls its style "Modernistic" Art Deco, which may fall under the rule against modernist buildings; the owner should judge |
| Sunmount Sanatorium | Santa Fe, New Mexico | John Gaw Meem and Carlos Vierra were patients; Meem opened his practice in one of its spare buildings in 1924 (Wikipedia, John Gaw Meem and Carlos Vierra) | What stands, where, and who owns it now |
| Southwest Presbyterian Sanatorium | Albuquerque, New Mexico | Founded 1908 by a Presbyterian pastor named Cooper; one of the two largest on TB Row; now Presbyterian Hospital (Wikipedia, History of Albuquerque and Presbyterian Healthcare Services) | Whether any sanatorium building survives |
| National Jewish Hospital for Consumptives | Denver, Colorado | Cornerstone October 9, 1892, opened December 10, 1899 (Wikipedia, National Jewish Health) | Whether the first building or other early buildings stand |
| Agnes Phipps Memorial Sanatorium | Denver, Colorado (Lowry, 520 Rampart Way) | Opened 1904 by Lawrence C. Phipps; 17 buildings by Gove and Walsh by the 1930s; bought by Denver 1935 for Lowry Field; main building became the post headquarters (Wikipedia, Lowry Air Force Base) | Whether the main building still stands |
| Woodcroft Sanatorium | Pueblo, Colorado | National Register 85003101 | No Park Service record or form could be read; whether it treated tuberculosis at all |
| Rock Ledge Ranch tuberculosis hut | Colorado Springs, 3202 Chambers Way | One hut made into a small visitor centre (Gazette, 2012) | Which sanatorium it came from |
| Tucson Veterans Administration Hospital | Tucson, Arizona | Register district 12000548, Mission/Spanish Colonial Revival, period of significance 1925–1974 (Register record) | The form read here does not mention tuberculosis; whether it was a TB hospital |

## Tips

- The shell could not connect to tucsonsentinel.com, scribe.uccs.edu, cpr.org, asylumprojects.org, sharlot.org or cavecreekmuseum.org; the web fetch tool read scribe.uccs.edu, cpr.org, gazette.com, mentalfloss.com, historycolorado.org, stfrancis.org, kgun9.com and cavecreekmuseum.org, but failed with a client error on tucsonsentinel.com and sharlot.org.
- The source URLs listed in a Wikipedia article's raw wikitext (`grep -o 'url=[^ |]*' research/wikiraw/<title>.txt`) are a good list of pages for the web fetch tool when web search is not available.
- `form.py` read the Tucson VA district record (12000548) with a wrong location (Florida, Duval County) in the Park Service record; the form itself is the Tucson one.
