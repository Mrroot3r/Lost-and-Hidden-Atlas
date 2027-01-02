# woodford_ky_vcqa: Kentucky: Woodford County
state: Kentucky
region: ky
date: 2027-01-02
places: 19
file: data_woodford_ky_vcqa.py

## What this batch is
Nineteen places in Woodford County, Kentucky (Versailles, Midway, Pisgah, Millville, Keene, Troy, Tyrone), twelve with pictures. Found with gaps.py; facts from the Park Service forms (the 1983 stone-building forms are handwritten scans, read as pictures), the managing bodies' own pages for hours, Wikipedia and abandonedonline.net. The state survey was used only to find the spots. Pins were set on dated aerials and, for Guyn's Mill, the Kentucky leaf-off aerial. Not checked: anything on the ground, which private houses can be seen from the road (Oakland only, from its 1982 survey), and the present state of Guyn's Mill's outbuildings and Old Crow's derelict buildings.

## Leads
| Place | Where | What is known | What is missing |
|---|---|---|---|
| McCrackin Distillery and Mill (83002903) | Glenns Creek off KY 1659 (38.09202, -84.78808) | 1983 form: arched stone building, partly gone, used as a tobacco barn; stone mill of about 1800 across the creek with a house on top | The spot shows a modern house group; which roof is which is not known |
| Weisenberger Mill | Weisenberger Mill Road, Midway | Listed for Scott and Woodford counties | Left for the Scott County batch |
| Lucas Broadhead House (93001524) | Midway Pike at Aiken Road (38.09579, -84.72357) | 1903 Colonial Revival, form reads; large house on the April 2025 aerial | Not written up |
| Cooper House (93001526) | Leestown Road east of Midway (38.15158, -84.66292) | Queen Anne and Colonial Revival, form reads; house on the 2022 aerial | Not written up |
| Wyndehurst, Pleasant Lawn, Moss Side | South and north of Versailles | Houses show on the 2025 aerial; Moss Side form reads | Wyndehurst and Pleasant Lawn files are photograph captions only |
| Leavy Tobacco Barn (93001528) | Georgetown Road north of Midway (38.16789, -84.65807) | Form reads; barn on a 2019 aerial | Newer view |
| Heartland (100004004), Lewis Payne House (82002750) | West of Versailles; east of Midway | Listed | Nothing at the point looked at; find the right spot |
| Alexander Plantation, John Allen, Blackburn, Cole, Robert Guyn Jr., Ezra Hammon, A. Muldrow quarters, Hogan and Humphries quarters, the other stone houses | County roads | Forms read with form.py (short, many handwritten) | Not written up |
| Versailles churches and districts (Morgan Street, Rose Hill, South Main, downtown) and Midway churches | Versailles, Midway | District forms read | Separate entries not written |

## Tips
- Kentucky's leaf-off aerial answers at kyraster.ky.gov, ImageServices/Ky_KYAPED_Phase3_3IN_WGS84WM/ImageServer/exportImage; ortho.py has no Kentucky yet.
- The 1983 Woodford stone-building forms have no text layer: render with pdftoppm and read them; box 7 says whether the house shows from the road.
- The state survey layer (SiteNo LIKE 'WD%') put pins on roofs where Register points missed.
- setup.sh stopped with "Argument list too long" at the topo copy; a temporary copy outside the repository using find got past it.
