# knox_tn_jgsx: Tennessee: Knox County
state: Tennessee
region: tn
date: 2027-01-01
places: 20
file: data_knox_tn_jgsx.py

## What this batch is
Twenty National Register places in Knox County the Atlas did not have, written from their Park Service nominations
(read with tools/form.py), with current use from owner, city guide and encyclopedia pages linked on each place. Pins
were checked on dated aerials. 18 have Commons pictures (none shows the Westmoreland wheelhouse or Statesview). Not
checked: anything on the ground, interiors, service times at St. John's, post office hours, visiting at Westwood and
the Gibbs house, and parking.

## Leads
About 80 listings are still missing, many of them districts, so the county has a good second batch.

| Place | Where | What is known | What is missing |
|---|---|---|---|
| Airplane Service Station (04000198) | Powell, TN | The 1930 filling station shaped like an airplane, with a readable form | Left out as a roadside novelty; the owner decides |
| Second batch, downtown | Knoxville, TN | Holston National Bank, Mechanics' Bank, General Building, Andrew Johnson Hotel, First Baptist, Central United Methodist, Southern Railway station in the Southern Terminal district | Not written yet; form.py read First Baptist and Central United Methodist, the others were not opened |
| Second batch, county | Knox County | Col. John Williams House, Craighead-Jackson House, James Park House, Buffat Homestead, Maxwell-Kirby House, Boyd-Harvey House (35.83439, -84.18001), Alexander Bishop House, Riverdale School, Capt. James Newman House, Asbury church | Forms fetch fine with form.py; Col. Williams House sits by a golf clubhouse, so check what is there |

## Tips
- The Register's points in Knox County are often far off (hundreds of meters to kilometers). Use address lookups,
  OpenStreetMap and the state survey (COUNTY='Knox', HISTNAME) instead.
- Brian Stansberry's 2010 Commons pictures ("...-tn1.jpg") cover most Knox listings.
- tennesseetheatre.com answers 406 to page.py: leave it; downtownknoxville.org gives the theatre's hours.
- Ebenezer Mill is already on the map (tools/gaps.py rightly leaves it out).
