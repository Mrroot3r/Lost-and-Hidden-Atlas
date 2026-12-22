# lplod_ohio: Lodge halls, Ohio
state: Ohio
region: oh
date: 2026-12-22
places: 26
file: data_lplod_ohio.py

# lplod_ohio: Lodge halls, Ohio

## What this batch is

26 lodge halls in Ohio from Wikipedia's lists of Masonic, Odd Fellows, Elks and Grange buildings: Columbus (4), East Liverpool (3), Sandusky (2), and one each in Canal Winchester, Chesterville, Circleville, Hilliard, Jackson, Jefferson, Kent, Lima, Mechanicsburg, Niles, Portsmouth, Springfield, Vermilion, Worthington, Youngstown, Zaleski and Zanesville. Sources: the Wikipedia articles, the National Register records, nine Register area nominations and a few operators' own pages.

Every pin was looked at on the aerial. Two are not exact: Masonic Lodge, Circleville (the row is right, which roof in it could not be told) and Scioto Grange No. 1234 (the hall could not be told from its neighbors).

The brick answers come from a source's words or from the one photograph on each building's Wikipedia page; `?` where neither settled it.

Not checked: whether the Columbus Athenaeum and the Pythian Temple in Columbus hold events now, who owns the Youngstown temple now, whether the little 1820 lodge in Worthington opens as a museum. Interiors were not checked. The Register's own forms for the single buildings are one-page placeholders ("not yet been digitized"), so nothing was read from them. No source used words for mutules, guttae or triglyphs.

Rows not added: Masonic Temple Building, Zanesville (gone, below); Rushville Masonic Hall, the IOOF Building in Circleville and Relief Lodge No. 148 in Springboro (no article, no Register record found by name); Odd Fellows' Cemetery near Newtown (its listing is for a Native American mound, not a building).

## Leads

| Name | Town, State | What is known | What is missing |
|---|---|---|---|
| Masonic Temple Building (gone) | Zanesville, OH | Six stories, Oscar Cobb and Son, 1902-03; burned January 6, 2022, demolition began January 21, 2022 (Wikipedia) | Nothing: lost, kept here so it is not looked up again |
| Pythian Castle | Circleville, OH | 118 North Court Street; red brick, name in the gable, a bank below; roof seen near 39.6023, -82.9445 | A source for its date and architect |
| Rushville Masonic Hall | Rushville, OH | Town hall and Masonic hall of 1850 at Main and Market Streets, in the Rushville Historic District; position given as 39.76438, -82.43162 (Wikipedia's list) | A source to read about it; whether it stands |
| International Order of Odd Fellows Building | Circleville, OH | 101 1/2 East Main Street, in the Circleville Historic District; position given as 39.60164, -82.94497 (Wikipedia's list) | A source for its date and builder; whether it stands |
| Relief Lodge No. 148 | Springboro, OH | Odd Fellows, Italianate, 405 South Main Street; position given as 39.55194, -84.23306 (Wikipedia's list) | A source to read about it; whether it stands |

## Tips

- Ohio's single Register forms are placeholders, but the area nominations are scanned: `https://npgallery.nps.gov/NRHP/GetAsset/NRHP/<reference number>_text` answered for area nominations where the `pdfhost` address gave 504, and the other way round for some.
- The Census address geocoder answers from the shell and agreed with the roofs within half a block.
- A loop started in the background dies with its Bash call unless it is started with `setsid nohup`.
