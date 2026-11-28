# lafayette_slhp: Lafayette, Indiana: courthouse square, downtown and Purdue
state: Indiana
region: in
date: 2026-11-28
places: 10
file: data_lafayette_slhp.py

## What this batch is
The first Atlas places in Lafayette and West Lafayette, Indiana: ten standing buildings. Downtown: the Tippecanoe County Courthouse, the Lahr House, the Lafayette Life Building, the Lafayette Loan & Trust Building and the Fowler Hotel; St. Boniface Church and the Judge Cyrus Ball House nearby; on the Purdue campus the Memorial Union and Cary Quadrangle; and Commandant's Row at the old Indiana State Soldiers' Home north of town. The names came from one Old World Exploration video, worked as job 9 (record: `source/videos/20260327_PDndbLbL920.md`); the video was a tip only. Sources: Wikipedia articles (`wiki_raw.py`); National Register records and forms on NPGallery (`form.py`: courthouse, Ball House, Soldiers' Home, the Downtown Lafayette and Jefferson district forms); the Lafayette-West Lafayette visitors bureau's downtown architecture guide (a PDF that `page.py` reads in full) and its churches page; Purdue's Memorial Union history page and a 1999 Purdue News story; the Indiana Veterans' Home's own pages and walking-tour brochure. Not checked: anything on the ground; interiors; hours for the courthouse (the county's page was not found), St. Boniface (the parish site refuses), and the Memorial Union (its page lists hours that change day by day); who owns the Ball House now (the 1984 form says the family); which building is which at the Soldiers' Home (the aerial there is too coarse, so that pin marks the campus); the colour of the brick on the Ball House, the Lahr House, the Life Building, the Fowler Hotel and the Memorial Union (`brick='?'`).

## Leads
| Place | Where | What is known | What is missing |
|---|---|---|---|
| Wabash Valley Sanitarium | Lafayette, IN | Asylum Projects says demolished; a Tippecanoe County Historical Association article may say Ivy Tech uses a sanatorium building on Route 52 (not opened) | Which building, and whether anything stands |
| St. Elizabeth Hospital (old building) | Lafayette, IN (Franciscan Health Lafayette Central, 40.42747, -86.87945) | Wikipedia: opened 1876, enlarged 1885 and 1921; the building now holds offices and the nursing school | Whether any 1800s part survives |
| Ball Building | 527-533 Main Street, Lafayette, IN | Visitors bureau's guide: Second Empire, 1867, mansard roof and cast-iron window hoods, facade renovated 1994-95 | A picture to look at; an easy add from the same guide |
| Heath Block (McCord Candies) | 536 Main Street, Lafayette, IN | Visitors bureau's guide: Second Empire, 1867-1870; candy shop since 1912 | Shop hours from its own page |
| Mars Theatre (Long Center) | 111 North 6th Street, Lafayette, IN | National Register 81000030; the guide: 1920-21, Walter Scholer Sr. | Not named in the video; add from the form and the guide |
| Temple Israel | 17 South 7th Street, Lafayette, IN | Wikipedia: 1866-67 Rundbogenstil synagogue, one of the oldest synagogue buildings in the United States; National Register 1982 | Current owner and use (the Unitarian fellowship left in 2007) |
| St. Boniface German Catholic School | 211-215 North 10th Street, Lafayette, IN | Jefferson Historic District form: 1866 school on the foundation of the 1854 church, German plaque over the door | Current use; a picture |
| Eliza Fowler Hall (old) | Purdue campus | A search result quoted Purdue Archives: Memorial Center (Stewart Center), finished 1958, was built over the footprint of Fowler Hall, demolished shortly before | Open the Purdue Archives record to settle it as gone |

## Tips
- The Lafayette-West Lafayette visitors bureau's downtown architecture guide (assets.simpleviewinc.com/.../downtownarchitecture_...pdf) describes about 90 downtown buildings with dates, styles and often architects; `page.py --all -n 60000` reads it. The Downtown Lafayette Historic District form (80000067) on NPGallery is mostly photograph captions.
- `stbstlpastorate.org` (St. Boniface) and `k7kl7a.sites.ecatholic.com` refuse `page.py` and the web fetch tool (403).
- The National Register list's point for the Tippecanoe County Courthouse is about 400 m east of the building; the address point for 301 Main Street is right. The address point for the Indiana Veterans' Home (3851 North River Road) falls in a field east of the campus.
