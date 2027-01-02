# hamptonandjasper_sc_hnfc: South Carolina: Hampton and Jasper Counties
state: South Carolina
region: sc
date: 2027-01-02
places: 18
file: data_hamptonandjasper_sc_hnfc.py

## What this batch is
18 places, most of them National Register listings, in Hampton County and Jasper County: Hampton, Varnville, Estill, Gifford, Grahamville, Ridgeland, Gillisonville, Robertville and Tillman. Facts come from Register nomination forms (tools/form.py), town, museum and church pages and historical markers. 15 have a picture from Wikimedia Commons; none was found for Church of the Heavenly Rest, Estill Methodist Church or Estill Presbyterian Church. Pins were set on dated aerials. Nothing was checked on the ground: inside visits, service times and parking were not checked, and the Church of the Holy Trinity and Church of the Heavenly Rest sit under trees, so their pins are marked as the site. The opening hours of the county museum in the old jail were not found.

## Leads
Places read about and not added.

| Place | Where | What is known | What is missing |
|---|---|---|---|
| Gravel Hill Plantation | Hampton County, SC | Register listing 10000240; a private hunting property | Nothing to see from a public road was found |
| The Pineland | off US 321, Hampton County, SC | Register listing 99000814; at the end of a private lane | A public view of the house |
| Oak Grove | Hampton County, SC (about 32.9137, -81.2160) | Register listing 76001704 | The house seen there is private and not certainly the listed one |
| Cohasset | near Crocketville, Hampton County, SC | Register listing 86001935 | No house visible at the Register point on US 601; the point is in a field |
| White Hall ruins and oak avenue | Jasper County, SC (about 32.4686, -80.9244) | Register listing 98000423; house built 1771 to 1776, burned about 1870 | No source says the public may visit |
| Tomb of Thomas Heyward Jr. | Old House Plantation, Jasper County, SC (about 32.4581, -80.8977) | Register listing 97001159; HMdb marker 6415; a monument of the 1920s | Whether the family land it stands on is open; the exact spot under trees |
| Honey Hill battlefield | near Ridgeland, Jasper County, SC | Register listing 04000655; address restricted | A public spot with something old to see |

## Tips
- tools/form.py read every Hampton and Jasper form tried except 100012544 (Heavenly Rest); the Episcopal Asset Map had that church.
- Register map points are far off for some listings: the Palmetto Theatre (in woods), the John Lawton House (on the rail line), Tillman School (on the road, 4 km away). Use address points and aerials.
- townofestill.sc.gov/page/about.landmarks dates the Estill churches; the Town of Hampton's pages give both town museums' hours.
- Grays Consolidated High School (07000986) was demolished in 2013; set aside with choose.py --skip.
- api.openstreetmap.org closes /api to automated clients in robots.txt, and battlefields.org answered 403: both left alone.
