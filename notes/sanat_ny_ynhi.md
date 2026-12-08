# sanat_ny_ynhi: Tuberculosis sanatoriums, New York
state: New York
region: adk, cny, nyc, sar, wny
date: 2026-12-08
places: 11
file: data_sanat_ny_ynhi.py

## What this batch is

Eleven New York places of the tuberculosis sanatoriums pass, none on the Atlas before: the J. N. Adam Memorial Hospital at Perrysburg (Buffalo's sanatorium, empty), the Mount Morris sanatorium on Murray Hill (now Livingston County's campus, with the New Deal Gallery of the sanatorium's paintings), the Onondaga Sanatorium's marker and surviving archway at Onondaga Hill, the Metropolitan Life sanatorium on Mount McGregor (the closed prison beside Grant Cottage), the Saratoga County Homestead at Barkersville (a fire-damaged ruin), the Ray Brook state sanatorium (inside the active Adirondack Correctional Facility), the Gabriels Sanatorium (the empty Camp Gabriels, with Isaac G. Perry and John Russell Pope buildings), Stony Wold Hall at Lake Kushaqua, two Register-listed cure cottages (Merrillsville, now the town hall, and the Noyes Cottage in Saranac Lake), and the Triboro Hospital for Tuberculosis in Queens (the T Building, now flats). Sources: Wikipedia's articles; the Historic Saranac Lake wiki; Adirondack Explorer and WCAX (July 2026) on Camp Gabriels; the Friends of Grant Cottage blog; Preservation Ready, Asylum Projects, Atlas Obscura and Western New York Heritage (2005) on J. N. Adam; Untapped New York (2024), the Pomeroy Foundation, the EPA removal page and The Real Deal (2022) on the Homestead; Architectural Record (2023) on the T Building; Livingston County, the Living New Deal and Livingston Arts on Mount Morris; SUNY Upstate's hospital history guide, the Pomeroy Foundation and HMdb on Onondaga. Every pin was looked at on the state leaf-off aerial; J. N. Adam was moved about 500 m onto its domed dining hall. Not checked: who owns J. N. Adam now (the sources disagree and none is recent); which Ray Brook buildings inside the prison are from the sanatorium; which building at Lake Kushaqua is Stony Wold Hall and which building at Merrillsville is the cure cottage (both pins are area); where the Onondaga archway and stair stand; the New Deal Gallery's hours (its page gave none); brick colour at Mount Morris, Ray Brook, Gabriels, Stony Wold and the Homestead (sources say brick or nothing, without a colour).

## Leads

| Place | Where | What is known | What is missing |
|---|---|---|---|
| Loomis Sanatorium | Liberty, Sullivan County, NY | Opened June 1896 as a memorial to Dr. Alfred L. Loomis, J. P. Morgan paid for the administration building; ran to 1942, later Loomis Hospital and Holyrood seminary (closed 1998). River Reporter (2017): Alan Gerry bought and kept the reception building; Abandoned Online: the hospital was demolished late 2017; Sullivan County Democrat (2024): many buildings remain | Which buildings stand, owner, access, a pin |
| Otisville Municipal Sanatorium | Mount Hope, Orange County, NY | New York City's sanatorium from July 1906 to 1955, then a youth training school and since 1976 Otisville Correctional Facility (Wikipedia, correctionhistory.org) | Whether any sanatorium building survives inside the prison |
| Homer Folks Tuberculosis Hospital | Oneonta, NY (off West Street) | State TB hospital 1935–1973; the Greater Oneonta Historical Society toured its buildings in 2019 (CNY News) | What stands, its present use and owner, style (may be 1930s modern) |
| Hermann M. Biggs Memorial Hospital | Ithaca, NY | State TB hospital; Cornell holds its records; Tompkins County Memorial Hospital altered it in 1957 | Dates, what survives on the Cayuga Medical Center hill, style |
| Sunmount Veterans Hospital | Tupper Lake, NY | Federal 500-bed TB hospital for veterans decided in 1922, closed 1965, now Sunmount DDSO (Tupper Lake local wiki) | Opening date, architect, which buildings are original |
| Iola Sanatorium | Rochester, NY (East Henrietta and Westfall roads) | Monroe County TB sanatorium; rocwiki says only the power house is left, beside the CityGate development | Dates, whether the power house still stands |
| Suffolk County Tuberculosis Sanatorium | Selden, NY | Its 1918 infirmary was used by Suffolk County Community College, which moved onto the 130-acre site in 1961 (TBR News Media) | Whether the infirmary building still stands, its name on the campus |
| Ray Brook sanatorium buildings | Ray Brook, NY | Entry added as the Adirondack Correctional Facility | A source naming which 1904–1939 buildings survive inside the fence |

## Tips

- The Historic Saranac Lake wiki (localwiki.org/hsl/...) reads well with the web fetch tool and covers every Adirondack sanatorium (Stony Wold, Ray Brook, Gabriels, Sunmount), often with dates quoted from Seaver's 1918 history.
- Preservation Ready's coordinate for J. N. Adam (42.45311, -79.00225) is about 500 m from the buildings; the domed dining hall is at 42.44883, -79.00095.
- tools/built.py and tools/facts.py name their output file from a shared key file (tools/.built_key and .factskey in the workspace); helpers sharing one workspace must set it to their own letters for the commands and put the old value back.
- build_sites.py failed once with FileNotFoundError on another helper's tools/facts_ekwh.py, removed while the build was reading it; running it again worked.
