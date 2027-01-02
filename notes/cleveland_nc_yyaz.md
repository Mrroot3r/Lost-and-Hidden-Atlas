# cleveland_nc_yyaz: North Carolina: Cleveland County
state: North Carolina
region: nc
date: 2027-01-02
places: 23
file: data_cleveland_nc_yyaz.py

## What this batch is
23 places in Cleveland County: Shelby, Kings Mountain, Boiling Springs and the county around them. Sources: National Register records and the state's nomination files (files.nc.gov, which download by shell and have a text layer), the state architectural survey layer for points, the Central Shelby, West Warren Street and Central School district nominations, and a few pages of owners and managers. 16 have a Commons picture; none for Central Methodist, the Royster Building, the Shelby freight depot, Ascension Lutheran, Seven Gables, the Kings Mountain depot or the Summers House (stars for those rest on the description). The Commons photo of First Baptist is geotagged about 500 m off; it was matched to the church by its three towers on the aerial. Not checked: anything on the ground, ownership of the two depots, what can be seen from the road at the country houses and Seven Gables, parking (no trailhead points), service times, library hours, and the present use of Double Shoals mill and the Kings Mountain depot. Most house descriptions come from nominations written around 1980.

## Leads
Places you read about and could not finish. One row each; delete the example row. Leave the table header.

| Place | Where | What is known | What is missing |
|---|---|---|---|
| Stamey Company Store | Fallston, NC (35.42821, -81.50175) | 1927 two-story brick store, Register listed. Aerials from 2023 on show most of it roofless with clutter inside; the front still looks roofed | What happened and whether the walls stand: a ground photo |
| Cleveland County Training School | Shelby, NC (35.29940, -81.53329) | Register listing 16000220; a 1935 brick wing beside mostly 1951 and 1960 buildings | A call on whether the 1935 wing is enough |
| King Street and Southern Railway overhead bridges | Kings Mountain, NC (35.24092, -81.34457) | Concrete bridges of 1938 and 1919, both Register listed | Left out as plain |
| Sunset Drive-In | near Lattimore, NC (35.29241, -81.65112) | State survey: about 1940 Art Moderne building | A source that says it still stands and whose it is |
| El Bethel Methodist Church | east of Kings Mountain road, NC (35.2352, -81.39678) | State survey: 1912 Gothic Revival | A second source and a picture |
| St. Mary's Catholic Church | Shelby, NC (35.28881, -81.52816) | State survey: 1937 Neo-Gothic | A source with detail, a picture |
| Margrace Mill village, store and clubhouse | Kings Mountain, NC (35.2233, -81.3651) | Register district CL0350; 1933 stone clubhouse | Not read |
| Shiloh Presbyterian Church Cemetery | near Grover, NC (35.16799, -81.43401) | Register listed, gravestones 1780 to 1916 | Not written up |

Davidson Elementary School (Kings Mountain, 1954, Modern) was left out under the modernist rule.

## Tips
- The survey layer's `LinkPath` gives every Cleveland nomination; all download by shell with text. `https://hpo.nc.gov/nr-nominations//CL1731/open` works for a recent listing that `form.py` cannot read.
- nconemap `Orthoimagery_Latest` (leaf-off) showed the Stamey store roofless where leafy pictures were unclear.
