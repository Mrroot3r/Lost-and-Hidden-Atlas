# buf_bldg_wced: Buffalo churches, landmarks and old houses, New York
state: New York
region: wny
date: 2026-12-17
places: 15
file: data_buf_bldg_wced.py

## What this batch is
Fifteen standing places in Buffalo and its edge that the Atlas did not have: Our Lady of Victory Basilica in Lackawanna; the Michigan Street Baptist Church, the Nash House Museum and the Colored Musicians Club on the Michigan Street corridor; Forest Lawn Cemetery; Trinity Episcopal Church (the La Farge and Tiffany windows) and the William Dorsheimer house (H. H. Richardson's first Buffalo building) on Delaware Avenue; the Buffalo History Museum, the one permanent building left from the 1901 Pan-American Exposition; the Ansley Wilcox house, where Theodore Roosevelt took the oath of office; Frank Lloyd Wright's Darwin D. Martin House complex (Prairie style); Corpus Christi and Sts. Peter and Paul Orthodox on the East Side; Hayes Hall, the old Erie County Almshouse building now at the heart of the University at Buffalo's South Campus; the 1853 Maria Hilf chapel in Cheektowaga; and the castle armory in the city of Tonawanda. Sources: Wikipedia (read with wiki_raw.py), the National Register records for all fifteen and the nomination forms for the Colored Musicians Club, Sts. Peter and Paul, Hayes Hall and the Pan-American building; the pages of the National Park Service, the Buffalo History Museum, the Martin House, Forest Lawn, the Michigan Street African American Heritage Corridor Commission, the Colored Musicians Club, Corpus Christi parish, Trinity Church, the New York State Military Museum, Clio and Buffalo Toronto Public Media. Not checked: hours and Mass times for Our Lady of Victory (its site would not answer), the Maria Hilf chapel (parish site would not answer), Trinity, Corpus Christi and Sts. Peter and Paul (no service times on the pages read); whether the Colored Musicians Club is open now (the corridor commission says closed for construction until 2027, the club's own undated page gives museum hours); brick colour for most of the churches; the Underground Railroad claim for the Michigan Street church, which sources dispute; the stone of Corpus Christi (parish: Medina sandstone over Onondaga limestone, finished 1909; Wikipedia: Hummelstown brownstone, completed 1907).

## Leads
| Place | Where | What is known | What is missing |
|---|---|---|---|
| Engine House No. 28 | 1170 Lovejoy Street, Buffalo | Queen Anne firehouse of 1897 by Frederick Watson Mohr and McGuinness (Register record 01000554) | Present use and a description; form not digitized |
| Engine House No. 2 and Hook and Ladder No. 9 | Lower West Side, Buffalo (42.9022, -78.8864) | Register listing 11000272 | Everything but the name; not read |
| Richmond Avenue Methodist-Episcopal Church | 525 W. Ferry Street, Buffalo | Medina sandstone church 1885–1898 by Metzger and Greenfield, now the Upper West Side Arts Center (Register 08001143 and list) | A description and access from the arts center |
| Delaware Avenue M.E. Church | Delaware Avenue, Buffalo | Built 1871–1876, now Righteous Babe Records (Register list, 03001149) | Not read |
| St. Stephen's R.C. Church | The Valley, Buffalo | Late Victorian Gothic church of 1882 (Register list, 100002738) | Not read |
| St. John Kanty R.C. Church Complex | Broadway-Fillmore, Buffalo | Register 100007100 | Not read |
| St. Andrew's Evangelical Lutheran Church Complex | Broadway-Fillmore, Buffalo | Former church, parish house and school, 1859–1892 (Register list, 83001674) | Not read |
| Durham Memorial A.M.E. Zion Church | Near East Side, Buffalo | Brick church of 1920 (Register list, 83001670) | Not read; could join the Michigan Street places |
| Graycliff | Derby | Wright's summer estate for the Martins, 1926–31 (Register 98001222) | Not read; owner to judge whether it fits beside the Martin House |
| Concordia Cemetery; Stone Farmhouse; Former Reformed Mennonite Church; Albright-Knox 1905 building | Buffalo and Amherst | Register list rows | Not read for lack of time |

## Tips
- From this workspace's shell page.py could not connect to nps.gov, buffalohistory.org, martinhouse.org, ourladyofvictory.org, btpm.org or the National Archives' S3 copies of Register forms (403); the web fetch tool read the first three. ourladyofvictory.org and ourladyhelpofchristians.org refused the web fetch tool too (robots.txt not readable).
- The Register list coordinate for the Tonawanda armory (43.0442, -78.8728) is about 3 km north of the building; OpenStreetMap's "Tonawanda Castle" on Delaware Street is right. nom.py found the right building for most Buffalo churches in one call.
- The Michigan Street African American Heritage Corridor Commission's visit page (michiganstreetbuffalo.org/visit) gives opening for the church, the Nash House and the Colored Musicians Club in one place.
- The Hayes Hall nomination (16000394) has a long history of the Erie County Almshouse and its insane department, useful for the poor-farm theme.
