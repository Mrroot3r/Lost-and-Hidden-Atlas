# leads_fapc: Leads settled: Kimball's Store, St. James AME, Temple Emanuel and four more
state: Alaska, Colorado, Georgia, Louisiana, Missouri, New Jersey
region: ak, co, ga, la, mo, njn
date: 2026-12-10
places: 7
file: data_leads_fapc.py

## What this batch is
A scheduled leads-queue run: sixteen leads from `leadq.py next 16`, all settled but one. Outcomes: 7 added, 4 onmap (North High School in Denver, the McFarland courthouse at Florence, St. Andrew's Episcopal at Atlantic City in Wyoming, and the Lake Scranton gatehouse, closed to the dam entry `lake-scranton-dam`), 1 gone (Park School, Parkersburg: razed 1994), 1 dropped (Homewood Iron Furnace: stack gone; a 1999 local-history article places a furnace foundation on company land near the old Ellwood City dump, no public way), 2 nosource (Convent and Academy of the Holy Child Jesus in Cheyenne: the 1886 building is described but nothing says whether it stands; the two North Main Street wells at Excelsior Springs: unnamed and unlocated in the Register form), 1 later (University of Cincinnati College of Law: every UC News and law.uc.edu page about the old building answered 404 with no archived copy), 0 not reached.

Places added: Goehner's Marbleworks in Lexington, Missouri (from the 1980 Register survey only, so `conf='mixed'`: nothing newer says the monuments are still in the yard; the aerial shows a building at 901 Franklin); Kimball's Store in Anchorage (Wikipedia, Register form, a 2025 travel write-up for the coffee shop; build dates July to September 1915 recorded, the walls are wood); Temple Emanuel on Pearl Street in Denver (Wikipedia, Register record; owner after the 2022 sale not checked; brick from the Commons photograph: a pale facing, no red brick); the Union Avenue Historic Commercial District in Pueblo (Wikipedia; one district point, `area`); the Atlanta Municipal Auditorium, now Georgia State's Dahlberg Hall (Wikipedia, Carthalia; how much of the 1909 hall stands behind the 1940 marble front not checked); St. James AME Church in Newark, built as the High Street Presbyterian Church (Wikipedia and the 1972 Register form; cornerstone 1850 and dedication May 18, 1852 from the form, Wikipedia gives 1854, both kept); Mansfield State Historic Site in Louisiana (Wikipedia only: the Louisiana State Parks page answered 403, so hours and fees are not checked). Sources were read with `wiki_raw.py`, `page.py` and `form.py`; the web fetch tool was not used. All pins are address points or Wikipedia's point, looked at on the aerial; Mansfield has a parking point read off the aerial. Not checked: service times at St. James (only a directory page carries them), the coffee shop's hours, any interior.

The Anchorage lead named five listings: Kimball's Store was added; the Fourth Avenue Theatre was torn down from August 2022, by the headlines of Alaska Public Media and the Anchorage Daily News that web search returned (the articles themselves were not opened); the Leopold David House and A.E.C. Cottages 23 and 25 are small wood-frame houses, left out as houses whose claim is mainly age. The Lexington lead named three buildings: the Marbleworks was added; the Franklin Diner and the Wright House are ordinary members of the district already on the map. The Denver Temple Emanuel lead: the Pearl Street building was added; the 1882 Curtis Street building (2400 Curtis, Register 78000853, Frank E. Edbrooke) is a row below.

Where I hesitated: the Lake Scranton gatehouse (no source describes it; closed as on the map because the dam entry covers that spot and says the gatehouse was not checked); Goehner's Marbleworks (a 1980 source alone); Mansfield (no hours, but the park itself is well sourced).

## Leads
Places you read about and could not finish. One row each.

| Place | Where | What is known | What is missing |
|---|---|---|---|
| Temple Emanuel, Curtis Street (1882) | Denver, CO, 2400 Curtis St (39.7544, -104.9842 from Wikipedia) | Congregation Emanuel's second synagogue, 1882, Frank E. Edbrooke; gutted by fire 1897; Register 78000853 (Wikipedia, Register record) | What it is used for now and that it still stands; the Register form text is only photo captions |

## Tips
- The Louisiana State Parks pages (lastateparks.com) still answer 403 to `page.py`, and web search does not quote their hours.
- uc.edu news articles from 2021 answer 404 at every address search results give.
- Wikipedia's Municipal Auditorium (Atlanta) article does not say how much of the 1909 building survives behind the 1940 front; an AJC "Actual Factual Georgia" page from 2016 reads in a scrambled word order through `page.py`.
