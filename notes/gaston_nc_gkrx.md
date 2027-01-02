# gaston_nc_gkrx: North Carolina: Gaston County
state: North Carolina
region: nc
date: 2027-01-02
places: 21
file: data_gaston_nc_gkrx.py

## What this batch is
21 places from Gaston County's National Register listings the Atlas did not have: an abbey church, a church, four houses, a jail and hotel in Dallas, schools, bank towers, mills, a station, a depot and a post office. Facts come from the state's copies of the nominations (files.nc.gov, hpo.nc.gov), Park Service records and a few museum and local pages. Every place has a picture. Pins were looked at on the October 2025 aerial (Cherryville: February 2023). Not checked: anything on the ground, interiors, most present uses, opening hours other than the county museum and its Loray history center, and owners.

## Leads

| Place | Where | What is known | What is missing |
|---|---|---|---|
| Andrew Carpenter House | Lucia (35.38896, -81.05169) | Federal frame house of 1836-1837, Register nomination GS0013; a roof shows on the 2025 aerial | A picture or a sight of its present state |
| Craig Farmstead | south of Gastonia (35.18087, -81.10741) | House of 1886 with outbuildings, nomination GS0320 | A picture; private farm |
| City Hospital (Gaston Memorial) | Gastonia (35.26939, -81.19454) | Four-story brick hospital of 1924, Charles C. Wilson, nomination GS1539; later additions | Present use and a good picture |
| Stanley Mills | Stanley (35.36225, -81.09857) | Mill of 1892 with later wings, nomination at hpo.nc.gov/nr-nominations/gs3220/open | Pin and picture |
| Woodlawn Mill | Mount Holly (35.30328, -81.01881) | Nomination at hpo.nc.gov/nr-nominations/gs3421/open | Read it, pin and picture |
| Flint Mill No. 2 | Gastonia (35.27611, -81.15196) | Register listing 100008852 | No nomination opened |
| Belmont P and N depot | Belmont (35.24265, -81.03774) | Mission style depot of about 1915, Belmont district nomination | Present use and picture |
| Ormand iron furnace | west of Bessemer City (35.28691, -81.31986) | On the state study list as Ormand (Washington, Sloan's) Furnace | A source read and something visible at the pin |
| Robert Lee Stowe Hall | Belmont Abbey | College building of 1886-1898 with a tower, abbey district nomination | A picture of it alone |
| Dallas, McAdenville, Belmont, Mount Holly, Bessemer City and Cherryville districts | county | The nominations describe many more houses and store blocks | A second batch |

## Tips
- Gaston nominations download by shell as files.nc.gov/ncdcr/nr/GS####.pdf with a text layer; newer ones are at www.hpo.nc.gov/nr-nominations/gs####/open. form.py finds no forms for them.
- The survey layer returns only 2,000 rows for Gaston; ask with resultOffset for the rest.
- Register points for downtown Gastonia towers fall in the street, and Loray's point is the district's.
- Commons covers the county well (Upstateherd); the McAden mill front is filed as "McAden Mill No. 2".
