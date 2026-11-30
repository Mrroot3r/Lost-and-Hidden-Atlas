# sk_ptlv: Saskatchewan: Regina and Moose Jaw landmarks, court houses and a prairie trail
state: Saskatchewan
region: sk
date: 2026-11-30
places: 13
file: data_sk_ptlv.py

## What this batch is
The sixth Saskatchewan batch, picked because Saskatchewan had the fewest places on the map. Thirteen places: in Regina the 1911 Union Station (now Casino Regina), the 1909 Old Post Office and City Hall and the 1890 Territorial Administration Building; in Moose Jaw the old CPR station, City Hall, the 1913 public library and the 1920 comfort station moved to Crescent Park; the 1893 Prince Albert town hall and opera house; court houses at Assiniboia and Melfort; the Swift Current CPR station and the Battleford Trail wheel ruts; and the Indian Head experimental farm's cattle barn. Each was read in the Canadian Register of Historic Places (historicplaces.ca). Present use, owners and opening times came mostly from web search results and are marked "not checked" where nothing was found; the Moose Jaw library hours come from a directory quoted in a search result, not the library's own page. Pins: five (Moose Jaw CPR station, library, Melfort, Prince Albert, Swift Current station) were moved from the register's point; the barn at Indian Head, the Swift Current station, the ruts, the comfort station and Prince Albert are marked as area pins because the building could not be picked out on the aerial. Not checked on the ground: all of it. The Territorial Administration Building's present use is unclear (sources disagree: vacant since 1979, or government use).

## Leads
| Place | Where | What is known | What is missing |
|---|---|---|---|
| Regina Land Titles Building, Canada Life Assurance Building, Northern Crown Bank, Regina Armoury | Regina, SK (50.447, -104.613) | Provincial or federal heritage property, listed in the Register | Not read; pins and present use |
| Moose Jaw Land Titles Building, Fire Hall, Capitol Theatre, CNR Station | Moose Jaw, SK (50.393, -105.537) | Municipal heritage properties in the Register | Not read |
| Prince Albert Penitentiary towers, Diefenbaker House, Court House | Prince Albert, SK (53.20, -105.75) | Listed in the Register | Not read; the towers are inside a working prison |
| Biggar Railway Station (Grand Trunk Pacific) | Biggar, SK (52.067, -108.0) | Federal listing id 13347 | The register page did not open by that id |
| Stable, Building 15, Indian Head farm | Indian Head, SK (50.533, -103.654) | Joined to the cattle barn already added | Could be added with the barn if a source gives its own detail |

## Tips
- historicplaces.ca place pages opened one at a time with a 4-second pause (15 in a row, no reset); the Wikipedia `idm`/`idp` numbers are the place ids, and federal `idf` numbers read for the Indian Head and Union Station ones but not for Biggar.
- A Register page's own text does not give the present owner or address in the part page.py keeps; the Wikipedia list's address column and OpenStreetMap (osmnear.py buildings) did the work. Wikipedia's points for Moose Jaw and Melfort fell on streets; OpenStreetMap's building was 35 to 45 m away.
- The Moose Jaw library building is mapped in OpenStreetMap as the Moose Jaw Museum and Art Gallery, which shares it.
- Commons had pictures for only five of the thirteen. `photo_find.py set <id> none` on a place that has a Wikipedia article picture did nothing (it was refused), which is fine.
