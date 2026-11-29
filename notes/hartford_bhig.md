# hartford_bhig: Hartford, Connecticut: downtown, Coltsville and Trinity College
state: Connecticut
region: cthv
date: 2026-11-29
places: 16
file: data_hartford_bhig.py

## What this batch is
Sixteen standing buildings in Hartford, worked from the names in one Old World Exploration video ("Old World Hartford", record `source/videos/20230305_Azhd9YkBM9Q.md`; the video was a list of leads only). Downtown: the Soldiers and Sailors Memorial Arch, the Cheney Building, the Wadsworth Atheneum, the Municipal Building, the Elks Lodge, the State Arsenal and Armory, Union Station, the State Library and Supreme Court Building (Museum of Connecticut History), the Travelers Tower and Keney Tower. South of downtown: the Colt Armory, the Church of the Good Shepherd and Parish House, Temple Beth Israel (Charter Oak Cultural Center), the Institute of Living, and Trinity College's Long Walk and Chapel. Facts come from Wikipedia read as raw text and the National Register list for Hartford; access and hours from the managers' own pages where they opened (the Park Service's Coltsville hours page, goodshepherdhartford.org, museumofcthistory.org, bushnellpark.org, charteroakcenter.org through the web fetch tool) and, for the Wadsworth, a MetroHartford Alliance copy of the museum's March 2026 announcement (thewadsworth.org answered 403). Not checked: parking for any place, City Hall's hours (hartfordct.gov answered 403), whether the Travelers Tower observation deck or Trinity College's grounds and chapel take visitors, Union Station's hours, the Bushnell Park arch tour days, and red brick for seven places (left '?'). Pins: Colt Armory, Good Shepherd, Keney Tower, the Wadsworth, Travelers Tower and the Institute of Living were moved off Wikipedia coordinates that fell on lots, lawns or streets; all sixteen were looked at on the 2023 aerial.

## Leads
Places you read about and could not finish. One row each; delete the example row. Leave the table header.

| Place | Where | What is known | What is missing |
|---|---|---|---|
| Fuller Brush Company Factory Complex | Hartford, CT (41.8003, -72.6614, Register list point) | On the National Register (100011608) per Wikipedia's Hartford list | The Park Service has no record page or form for it yet; a description and whether it all stands |
| Children's Village of the Hartford Orphan Asylum | Hartford, CT (41.786389, -72.710278) | On the National Register (82004404) per Wikipedia's Hartford list | Not read; what stands and whether it can be seen |
| Coltsville worker houses and Armsmear | Hartford, CT (Huyshope and Van Block Avenues) | Wikipedia (Colt Armory) says 10 of Colt's 20 worker houses survive; Armsmear is Colt's mansion of 1856 | Separate entries; owners and access |

## Tips
- thewadsworth.org, charteroakcenter.org and hartfordct.gov answer 403 to page.py; the web fetch tool read charteroakcenter.org but returned an empty page for thewadsworth.org. A web search found the Wadsworth's hours in a MetroHartford Alliance press-release copy that page.py reads.
- In downtown Hartford, Wikipedia coordinates often fall on the street in front of the building (Wadsworth, Travelers Tower, Keney Tower); `nom.py` gave a point on the building each time except for the Church of the Good Shepherd, where `geo.py` with the street address did.
- form.py found nothing at all for a 2020s Register listing (Fuller Brush, 100011608): no record page, no form; the state's copy needs a name.
