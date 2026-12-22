# lpnhl_scb: National Historic Landmarks, South Carolina
state: South Carolina
region: sc
date: 2026-12-22
places: 18
file: data_lpnhl_scb.py

## What this batch is

Eighteen National Historic Landmarks in South Carolina, the middle part of Wikipedia's list: eleven in and around Charleston (Middleton Place is up the Ashley River from the city) and one each in Beaufort, Graniteville, Lancaster, Huger, Moncks Corner, Pinewood and Camden. None was on the Atlas under any name. Each was written from its Wikipedia article and the National Register record or Landmark form, with the page of whoever runs the place where one could be read. Every pin was looked at on the aerial. Wikipedia's point for Mulberry Plantation near Moncks Corner was 2.7 km off, on the old highway; the pin is on the house by the river.

Sources disagree on four places, and the entries give both versions: Middleburg (1697 by its owner, about 1699 by the form), Mulberry near Moncks Corner (1714, or by 1725), the Charleston synagogue (1840 or 1841), and the Circular Church parish house (about 1806 by Robert Mills in the Landmark form; 1867, in his manner, by the Historic Charleston Foundation). The present Circular Church is dated 1890 to 1892 in different sources.

Not checked: which days Millford is open (its owner's page gave tour times, not days); house tour times at Middleton Place; when the inside of the Huguenot Church can be seen outside worship; whether visitors may enter the Circular Church parish house, and which roof on the aerial is the parish house; who owns the Lancaster jail now and how it looks inside since the fire of 1979; how the old granite mill at Graniteville looks inside and what has come of plans to reuse it; how much of Marshlands shows from the street. The Landmark forms for the William Gibbes House and the Clark Mills Studio opened as photographs only, so those two rest on the Register record and Wikipedia.

## Leads

| Name | Town, State | What is known | What is missing |
|---|---|---|---|

## Tips

- When `form.py` says a South Carolina Landmark has no form, try `python3 tools/page.py --all https://npgallery.nps.gov/NRHP/GetAsset/NHLS/<reference number>_text`: it gave the text for both Mulberry plantations, the Joseph Manigault House and the Circular Church.
- South Carolina's own Register pages are now at schpr.sc.gov; the nationalregister.sc.gov addresses in Wikipedia are the old ones.
- The Landmark form for Market Hall names mutules and triglyphs. Other Greek Revival forms for Charleston may be worth searching for the same words.
