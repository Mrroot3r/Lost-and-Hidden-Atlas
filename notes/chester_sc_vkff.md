# chester_sc_vkff: South Carolina: Chester County
state: South Carolina
region: sc
date: 2027-01-02
places: 20
file: data_chester_sc_vkff.py

## What this batch is
Twenty places: sixteen in Chester (city hall and opera house, both old jails, six churches, the old post office, the 1888 depot museum, a business block, three houses and Kumler Hall), Lando School, the James Phinney House and two mill company buildings in Great Falls. Sources: National Register forms through `tools/form.py` (most places come from the two Chester district forms and the Great Falls district form), the Chester County Historical Society's museum pages, Roots and Recall and Wikipedia. Pins are on roofs or mapped buildings seen on aerials of January 2024. NOT checked: anything on the ground, inside any building, church service times, who owns the private buildings, and today's use or condition of Kumler Hall and the two Great Falls buildings. The Register photographs of 1986 were used to judge stars for several houses and churches with no open picture.

## Leads
Places you read about and could not finish. One row each; delete the example row. Leave the table header.

| Place | Where | What is known | What is missing |
|---|---|---|---|
| Colvin-Fant-Durham Farm Complex | SW of Chester (34.58139, -81.26222) | Register 92000961: farmhouse of about 1835 with smokehouse, barn and log cotton seed house; standing on the 2024 aerial | It is about 450 m up a private drive; a public view |
| Fishdam Ford fish weir | Broad River at SC 72 (34.59597, -81.42204) | Register 73001705: a V-shaped stone fish trap, likely Native American, used as a ford in 1780 | A managing body that invites visitors |
| Elliott House (Chester County Log Cabin) | Near Richburg (34.73009, -81.02995) | Register 71000764: log house of about 1770, delisted 2025 (Wikipedia) | Whether it moved or was lost |
| More Chester district buildings | Chester | District form 87000684: Graham/Hardin Building (1853), National Exchange Bank, People's Bank (about 1915), Carolina Inn (1908), Hugh Hafner House (about 1886), Seaboard passenger depot (about 1920), Gadsden Street store rows | A pin and a picture for each |
| Other Great Falls buildings | Dearborn Street | District form 00000588: fourteen store buildings of about 1910 to 1930 | Whether they still stand as described |
| Chester mills | Chester | Commons has 1908 photographs of Springstein and Wylie mills | A source for what is left |

## Tips
- Register points are poor here: City Hall's falls in a yard about 180 m off and Kumler Hall's in a parking lot 75 m off.
- Commons has old postcards of Chester buildings under "Chester - <name>" (`photo_find.py look <id> --words "Chester - Post Office"`).
- rootsandrecall.com/chester/buildings/<street-address>/ pages read with page.py and give builders and newspaper quotes; their picture files refuse a fetch.
- nationalregister.sc.gov did not connect from the shell; schpr.sc.gov answers 403 (left alone).
