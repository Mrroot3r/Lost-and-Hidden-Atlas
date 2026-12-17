# tioga_iixi: Owego and Tioga County, New York
state: New York
region: cny
date: 2026-12-17
places: 17
file: data_tioga_iixi.py

## What this batch is
Seventeen places in Tioga County, New York, the first on the Atlas in the county, all standing. Owego: the 1872 Tioga County Courthouse (four corner towers, red-pink brick), the Owego Central Historic District (area pin on the Front Street row that backs onto the Susquehanna), Evergreen Cemetery with SaSaNa Loft's 1855 marble obelisk, St. Paul's Episcopal Church (bluestone, orange brick and terra cotta by William Halsey Wood) and Vesper Cliff (A. J. Davis temple front, private). Waverly: the village hall, Glenwood Cemetery's 1923 marble-lined mausoleum, and the 1937 post office with Musa McKim's mural. Newark Valley: the Bement-Billings Farmstead museum, the Silk Street lenticular truss bridge (Berlin Iron Bridge Company) and Hope Cemetery's concrete mausoleum. Also the First Congregational Church in Berkshire, the First Presbyterian Church in Spencer, the GAR hall at Halsey Valley, the Platt-Cady Mansion (Cady Library) in Nichols, Riverside Cemetery at Apalachin and the Tioga Centre General Store. Sources: Wikipedia, the National Register records (form.py), the Register forms for Glenwood (16000064) and Riverside (13001093), the Village of Owego's 2020 Evergreen Cemetery landscape survey, HMdb markers, the Newark Valley and Tioga County historical societies' own pages, the Town of Nichols page and a 2026 news item on the Cady Library grant. Not checked: interiors; service times of the churches; post office and Cady Library hours; whether Waverly's village offices still use the hall; whether the Tioga Centre store still trades; which building at Halsey Valley and at Tioga Center is the listed one (pins are site); Vesper Cliff was not picked out on the aerial and may not be visible from a public road. Brick colour is '?' where sources say "brick" without a colour.

## Leads
| Place | Where | What is known | What is missing |
|---|---|---|---|
| Newark Valley Depot museum | Depot Street, Newark Valley (OpenStreetMap 42.22548,-76.18568) | Southern Central (later Lehigh Valley) station; first freight train March 8, 1870; restored to its 1910 look; caboose and HO layout of the line (Newark Valley Historical Society, WSKG) | The depot's build year and regular opening hours |
| Newark Valley Municipal Building and Tappan-Spaulding Memorial Library | Newark Valley (Register 06000971) | 1887 brick Union Free School, wing 1904, municipal use from 1931; 1908 cruciform brick library with red tile roof and tower (Wikipedia) | Library hours, pin check |
| Tioga County Historical Society museum building | 110 Front Street, Owego | Open Tuesday to Saturday 10 to 4, free (its own page) | What the building was built as and when |
| Nichols High School | Nichols (Register 96000553) | 1911-1912 Tudor Revival brick school by T. I. Lacey & Son, last a school 1958 (Wikipedia) | Present use and owner |
| Waits Methodist Episcopal Church and Cemetery | Waits, town of Owego (Register 00001290) | 1853 Greek Revival church of white pine, interior of 1866 intact (Wikipedia) | Owner, access, pin check |
| West Newark Congregational Church and Cemetery | Newark Valley (Register 98000165) | 1848 Greek Revival frame church with tower, 1820s cemetery (Wikipedia) | Present use, pin check |
| Grace Episcopal Church | 445 Park Avenue, Waverly (Register 00000878) | 1854 Gothic Revival frame church (Wikipedia) | Present use, pin |
| Tioga Theatre | Main Street, Owego | Cinema Treasures has a page | Not read (cinematreasures.org refused by the shell; not tried with the fetch tool) |

## Tips
- Older Tioga County Register forms are placeholders on NPGallery; the 2014 (Riverside Cemetery) and 2016 (Glenwood Cemetery) forms read in full with form.py.
- The shell cannot connect to livingplaces.com, parks.ny.gov, webgen1files.revize.com (Village of Owego documents), nvhistory.org, townofnicholsny.gov, literock973.com, historicbridges.org or cinematreasures.org; the web fetch tool read the first four that were tried with it (revize, nvhistory, townofnicholsny, literock973). HMdb answers 403 to page.py and reads with the web fetch tool.
- The Village of Owego's "Evergreen Cemetery Cultural Landscape Survey-2020" PDF is the best source for that cemetery (founding, chapel, gate, SaSaNa monument, Civil War section).
