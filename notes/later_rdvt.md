# later_rdvt: the later pile, read through the owner's Chrome (December 23, 2026)

A scheduled "later" session (PROMPTS.md, job 13). No new places, no pins, no place text. One tab of its own, read only, closed at the end. 18 places: 12 from `built.py next --tried`, 6 from `archs.py next --tried`. Files: `tools/built_rdvt.py`, `tools/archs_zcmf.py`, `tools/facts_yfax.py`.

Result: 2 places got a date, 6 dates and 1 architect recorded as looked, 4 dates and 5 architects recorded as later. No architect was found.

## Pages tried

| Place | Page | Opened? | Recorded |
|---|---|---|---|
| mille-lacs-county-courthouse-milaca | en.wikipedia.org Mille_Lacs_County_Courthouse | yes | |
| | mncourts.gov courthouse history (403 from the shell before) | yes | |
| | courthouses.co Mille Lacs County | yes | looked: years only (1923; "constructed in 1922 to 1923"). Facts: cost $150,000; limestone over concrete |
| howe-covered-bridge-tunbridge | en.wikipedia.org Howe_Covered_Bridge | yes ("built about 1879; its builder is unknown") | |
| | npgallery.nps.gov AssetDetail/NRIS/74000241 | no, did not finish loading | later |
| henry-county-courthouse-napoleon | en.wikipedia.org Henry_County_Courthouse_(Ohio) | yes | |
| | npgallery.nps.gov AssetDetail/NRIS/73001477 | yes | looked: years 1880, 1882 only. Fact: cost $95,000 |
| hippodrome-theatre-baltimore | en.wikipedia.org Hippodrome_Theatre_(Baltimore) | yes | |
| | npgallery.nps.gov AssetDetail/NRIS/99001670 | yes | looked: 1914 only. Facts: the hotel on the site burned May 25, 1912; brick and terra cotta |
| avery-homestead-ledyard | en.wikipedia.org Avery_Homestead | yes | |
| | npgallery.nps.gov AssetDetail/NRIS/92001641 | yes | looked: "circa 1696" only |
| south-side-masonic-lodge-fort-worth | en.wikipedia.org South_Side_Masonic_Lodge_No._1114 | yes | **begun 1924** ("In 1924, Southside Lodge began construction"); no finish. Facts: 3 floors, a lodge |
| kalahikiola-church | en.wikipedia.org Bond_District | yes | **dedicated October 11, 1855**. Fact: stone |
| wiley-hall-forker-house-kings-point | npgallery.nps.gov GetAsset/7dbe888e-… | not opened: a PDF download | later |
| dent-county-courthouse-salem-mo | extension.missouri.edu/publications/ued6032 | the site's own "page can't be found" notice: the page is gone | |
| | npgallery.nps.gov AssetDetail/NRIS/72000711 | yes | looked: years 1870, 1890 only |
| richthofen-castle-denver | en.wikipedia.org Richthofen_Castle | yes | |
| | sah-archipedia.org CO-01-DV155 | yes | |
| | npgallery.nps.gov AssetDetail/NRIS/75000511 | no, did not finish loading | later (the read pages give only 1887) |
| ymca-evansville | yahoo.com WEHT story | yes, no dates | |
| | npgallery.nps.gov AssetDetail/NRIS/82000128 | no: 504 Gateway Time-out | later |
| hilo-masonic-temple-bishop-trust | npgallery.nps.gov AssetDetail/NRIS/94000383 | no: did not load (the site was answering 504) | later |
| newberg-carnegie-library-or | newbergoregon.gov carnegie_libraries.php | yes | |
| | en.wikipedia.org Newberg_Public_Library | yes | |
| | oregonencyclopedia.org carnegie_libraries_in_oregon | yes | |
| | en.wikipedia.org List_of_Carnegie_libraries_in_Oregon | yes | looked: nobody named (the passport PDF not read) |
| pennsylvania-state-arsenal-harrisburg | fortwiki.com Pennsylvania_State_Arsenal | **robot check** ("Performing security verification"); left alone | later |
| northern-maine-sanatorium-presque-isle-me | rebuild.observer-me.com/?p=266943 | no: ended without a page, as last time | |
| | en.wikipedia.org Maine_State_Route_210 | yes, names nobody | later |
| tiffin-carnegie-library-courts | tiffinseneca.sb10.oplin.org/history | no, did not finish loading | later |
| georgia-state-tb-sanatorium-alto-ga | dlg.usg.edu record nge_ngen_m-10693 | yes, names nobody | |
| | gainesvilletimes.com Vardeman column | two sentences, then a wall asking the reader to register; left alone | later |
| fairlawn-mansion-superior | superiorpublicmuseums.org/fairlawn-mansion | no: Chrome's "Privacy error" page (a certificate fault) | later |

22 pages opened and were read and 1 more opened only to say the page is gone; 9 did not open (4 at NPGallery, 1 robot check, 1 registration wall, 1 certificate fault, 2 that never loaded), and 1 PDF was not tried.

## What was not checked

- Nothing was checked against a second source: each row says what one page says.
- "constructed in 1922 to 1923" (Mille Lacs) and "Opened 1914" (Hippodrome) were left as looked, not recorded as dates: a bare year or pair of years with no word of when work began adds nothing to the years already on the place.

## Tips for the next session

- **fortwiki.com shows a Cloudflare robot check** in the owner's Chrome. No run of this job can read it.
- **NPGallery was unsteady** this hour: the first address after another site often did not finish loading, and later ones answered 504. Its record pages, when they open, give only "Significant Years" and architects, never a day or a month, so they seldom settle a date.
- A `GetAsset` address at NPGallery is a PDF download and a newbergoregon.gov `fileattachments` address is a PDF: this job does not open either.
- The MU Extension address `publications/ued6032` (Missouri Courthouses) is gone after that site's redesign; the place's link is dead.
- gainesvilletimes.com shows two sentences and asks for registration; rebuild.observer-me.com and tiffinseneca.sb10.oplin.org do not load at all; superiorpublicmuseums.org has a certificate fault.
- No page read told the reader to do anything.
