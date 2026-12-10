# leads_qrgw: Leads finished: Walla Walla, Denver, Indianapolis, Heber Springs
state: Arkansas, Colorado, Indiana, Washington
region: ar, co, in, wa
date: 2026-12-10
places: 4
file: data_leads_qrgw.py

## What this batch is
A scheduled leads session (job 3, `leadq.py next 16`). Sixteen leads were handed out and all sixteen were settled: 4 added, 3 onmap, 2 gone, 2 dropped, 3 nosource, 2 later, 0 not reached. Added: the Third National Bank building at 2 West Main Street, Walla Walla (a 2012 local-history blog post and the Society of Paper Money Collectors' charter record; brick not checked, no picture fits); the Cheesman Memorial Pavilion, Denver (Wikipedia as raw text, History Colorado's Register page, Denver Parks); The Ambassador, Indianapolis (Register record and form, Wikipedia, Downtown Indy); and the Cleburne County Farm Cemetery, Heber Springs (Register form, Wikipedia). Pages were read with `page.py`, `wiki_raw.py` and `form.py`; candidate pages were found with web search. Not checked: park hours at Cheesman Park; whether the Mountainair subdivision streets round the Heber Springs cemetery are public (OpenStreetMap maps them as plain residential streets); what the CCC remains near the cemetery are; any interior. The cemetery pin was moved about 35 m off a road junction into the wooded corner the form names. Onmap: Banks' Arcade (banks-arcade-new-orleans), Chretien Point (chretien-point-plantation), Columbia Phonograph (columbia-graphophone-factory-bridgeport). Gone: Queen's Hall, Montreal (fire 1899, Canadian Encyclopedia); the Tower/Pantages theatre, Kansas City (razed 1960, Cinema Treasures). Dropped: the Talihina Indian Hospital (its row says it was left out under the reservation-land rule); North Wales, Warrenton (private estate, nothing says it can be seen). Nosource: the Real Estate Trust Building, Philadelphia (two buildings of that name; which one the video meant and whether the 1899 one stands could not be settled); St. John's Church, Hot Springs (the video names no denomination; the Catholic parish pages give no building history); Scott Grain Elevator 22 (the Register page is empty). Later: Coe College chapel and the San Diego telephone building/YWCA (pages failed: see below).

Where I hesitated: the Third National Bank rests on one local historian's blog for the building's story (the charter record only confirms the bank's dates). The Ambassador is an apartment block, kept for its Sullivanesque terra cotta front the Register form describes; its form calls it "Thomas A. Moynahan's" building without saying whether he was the architect or the builder, so no name was recorded. The Philadelphia lead could have been closed by adding the 1946-47 Real Estate Trust Company building at 15th and Sansom (Philadelphia Register nomination, October 2026), but the video most likely meant the older one, so it was left.

## Leads
| Place | Where | What is known | What is missing |
|---|---|---|---|
| Real Estate Trust Company building (1946-47) | 124-34 S. 15th Street, Philadelphia, PA | Colonial Revival red brick and marble bank, now Ocean Prime; Philadelphia Register nomination, October 2026 (phila.gov) | Whether the nomination was approved; a pin; whether it is worth a stop |
| Real Estate Trust Co. building (1899) | SE corner of Broad and Chestnut, Philadelphia, PA | Edgar V. Seeler, 1899 (American Architects and Buildings); kept and much altered by Western Saving Fund Society after 1945 (same nomination) | Whether any of it stands today |

## Tips
- Pages that failed: archipediavm.upress.virginia.edu (connection reset; the Coe chapel), sohosandiego.org (connection reset) and gaslampfoundation.org (403) for the San Diego telephone building, libwww.freelibrary.org item pages (403).
- historicplaces.ca pages for federal (FHBRO) ids still load empty; the Treasury Board property directory pages for research farms are drawn by script and give nothing.
- The Society of Paper Money Collectors' bank lookup (banklookup.spmc.org/bank/<charter>) reads well with `page.py` and gives a national bank's charter and liquidation dates.
