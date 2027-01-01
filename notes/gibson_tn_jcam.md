# gibson_tn_jcam: Tennessee: Gibson County
state: Tennessee
region: tn
date: 2027-01-01
places: 19
file: data_gibson_tn_jcam.py

## What this batch is
Nineteen places in Trenton, Humboldt, Milan, Medina and Bradford: thirteen National Register listings, and six buildings in
Trenton taken from the historic district nomination and the city's historic homes page. Sources were the Register records
and forms (tools/form.py), the city of Trenton's page, an MTSU thesis on the county's Black schoolhouses, a historical
marker page and Wikipedia. Every pin was put on its building and checked on a 2023 to 2025 aerial. Eight places have
photographs. Not checked: anything on the ground, service times, post office counter hours, whether the Medina museum
ever opened, whether Rosedale still takes guests, and parking. Wikimedia refused the previews for the Medina City Hall
and Freed House photos, so the run stopped asking; both have a Commons photo by name to try another day.

## Leads

| Place | Where | What is known | What is missing |
|---|---|---|---|
| Browning House | Milan Army Ammunition Plant (35.92425, -88.71940) | Brick house of 1873, childhood home of Governor Gordon Browning (Register 74001912); a roof shows on a 2025 aerial | It is on army land and no public view was found |
| Trenton Rosenwald School | Trenton | The MTSU thesis says a one-story brick school was built in 1928 and later grew into a large complex | Whether the 1928 part still stands, and the address |
| Lessenberry Methodist Church | South of Sitka (35.87412, -88.74244) | State survey GB-56 dates a church and cemetery to 1876; a building shows on a 2016 aerial | A source saying what the present building is, and a newer aerial |
| Century House | Trenton | City history page: white two-story house of about 1912 built by W. H. Dodd | An address |
| Historic Humboldt Elementary School | Humboldt (near 35.819, -88.911) | A 2026 Commons photograph calls it historic, now a higher education center | Its date |

## Tips
- Register points in Gibson County can be 200 m off: the Bonds House is on South 19th Avenue, not where the point or the address line puts it (the UTM in its form reads right as NAD83).
- A Wikipedia article's own coordinates put the Medina City Hall on the building when the Register point and the geocoder did not.
- The MTSU repository serves only the first 100,000 characters as text; download the PDF and use pdftotext for the rest.
