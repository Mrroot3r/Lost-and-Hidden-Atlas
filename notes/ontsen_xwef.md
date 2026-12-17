# ontsen_xwef: Ontario and Seneca county towns, New York
state: New York
region: cny, wny
date: 2026-12-17
places: 16
file: data_ontsen_xwef.py

## What this batch is
Sixteen National Register listings in the smaller towns of Ontario County (Victor, Fishers, East Victor, Naples, Phelps, Bloomfield, West Bloomfield, Cheshire) and of Seneca County outside Seneca Falls and Waterloo (Tyre, Fayette, Lodi, Interlaken), none of which the Atlas had: Valentown Hall, the Fishers cobblestone railroad pumphouse, the Felt cobblestone store, the Morgan Hook and Ladder building and the Memorial Town Hall in Naples, Phelps Town Hall, St. John's in Phelps, the Harmon cobblestone farmhouse and smokehouse, the Ontario and Livingston Mutual Insurance office, St. Bridget's and St. Peter's in Bloomfield, the Knights of the Maccabees hall in Cheshire, Queen's Castle (Camp Fossenvue) on Seneca Lake, the Hiram Lay cobblestone farmhouse, Christ Evangelical and Reformed Church in Fayette and the First Baptist Church of Interlaken. All standing. Read: Wikipedia (wiki_raw.py), the Park Service records (form.py), the Cobblestone Museum's catalogue of cobblestone structures, the National Archives copies of two nominations (Phelps Town Hall, Queen's Castle), the Naples Historical Society, the Historic Valentown Museum, the Forest Service's Caywood Point page, the Freethought Trail, Owl Light News, the Interlaken church's page and a transcribed 1862 newspaper item. Not checked: wall material and brick colour for Valentown, St. John's, St. Bridget's, Christ Church, the Interlaken church and Naples hall (brick='?'); the interiors of most; service times for the four churches; office and event hours at Phelps and Naples town halls, the Cheshire hall and the Phelps Arts Center. The Fayette and Interlaken pins are on the right block (the Fayette pin on the churchyard), not on a building confirmed as the church.

## Leads
| Place | Where | What is known | What is missing |
|---|---|---|---|
| Junius cobblestone farmhouses (1027 and 1111 Stone Church Road, 1229 Birdsey Road, John Graves house at 1370 Route 318) | Junius, Seneca County (Register 07001017, 07001018, 08000772, 08000107) | Register records: Greek Revival and Federal cobblestone houses of about 1830 to 1840; Cobblestone Museum catalogue codes Jun-4, Jun-5, Jun-8, Jun-9 | A description of each (catalogue pages not read); all private homes |
| Simon Ritter Cobblestone Farmhouse | 5102 Route 89, Varick (08001081) | Register: Greek Revival, 1830, 1860, 1900; catalogue Var-1 | Description and pin |
| William Huffman Cobblestone House | 1064 Townline Road, Phelps (02001647) | Register: Greek Revival, 1845; the Cobblestone Museum files it under Wayne County (Phe-6) | Description and pin |
| David and Mary Kinne Farmstead | 6858 Kinne Road, Ovid (07000865) | Wikipedia: Greek Revival house about 1850 and seven outbuildings; family tradition of an Underground Railroad stop | A source beyond tradition; private |
| South Bristol Grange Hall 1107 | 6457 Route 64, Bristol Springs (97001528) | Wikipedia: large 1923 frame Grange hall | Present use and access |
| Covert Historic District | Route 96, Covert (80002766) | Wikipedia: 21 properties, 1810 to 1920, a tavern, town hall, Baptist church and cemetery, schoolhouse, Grange hall | Which building stands out; the LEADS.md row "Covert Historic District and First Baptist Church of Interlaken" can lose its Interlaken half |
| Wilder Cemetery | Route 64, South Bristol (03000130) | Register: settlement-era burying ground, 1801 to 1900 | A description |
| First Baptist Church of Phelps | 40 Church Street, Phelps (92000554) | Register: Greek Revival, 1845, John Skinner and Stephen Trumbull; catalogue Phe-2 (cobblestone) | Description |

## Tips
- The Cobblestone Museum's catalogue (cobblestonemuseum.org/CobblestoneStructuresCatalog/, one page per building, codes like Vic-3 and Tyr-4; the "NRHP Index" page lists the codes for every listed cobblestone building) gives builders, dates, stone, owner of record in 2019 and Google Earth coordinates. The shell cannot connect to it; the web fetch tool reads it.
- The web fetch tool read the National Archives' copies of two New York nominations at s3.amazonaws.com/NARAprodstorage/lz/electronic-records/rg-079/NPS_NY/<ref>.pdf when a web search had listed them, but refused the same pattern for listings no search had shown (Valentown, St. Bridget's, Fayette, Interlaken, Naples). A web search naming the building and "s3" or its reference number may surface more.
- Wikipedia's coordinates for Queen's Castle and Christ Church in Fayette were wrong (in the lake; in a field 900 m off). OpenStreetMap has a building named Queen's Castle and the Fayette Church Cemetery.
- The Naples Historical Society's blog posts are long, dated building histories with names of builders and brickmakers.
