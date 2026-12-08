# leads_djbg: Leads: a Brooklyn bank and a Buffalo hotel
state: New York
region: nyc, wny
date: 2026-12-08
places: 2
file: data_leads_djbg.py

## What this batch is
A leads session (PROMPTS.md job 3), from `leadq.py next 16`. Handed 16 leads; 6 settled: 2 added, 1 onmap, 3 gone, 0 dropped, 0 nosource, 0 later; 10 not reached (they stay in the queue, nothing recorded).
- Added: the Kings County Savings Bank in Williamsburg, Brooklyn (Wikipedia, read with wiki_raw.py) and the Lenox Hotel in Buffalo (buffaloah.com, read with page.py). Pins are address-lookup points, both on the right building on the aerial. Neither building's own site was read (wahcenter.net answers 403 to page.py; the web fetch tool's approval request went unanswered), so both have hours='?'. The Lenox's buff brick is from the Commons picture chosen for it (Kenneth C. Zirkel, 2023). Wikipedia gives both the 1980s and the 1990s for the end of banking at Kings County, so that entry is conf='mixed'. Interiors not checked on the ground.
- Onmap: "possibly the former Albany High School" is former-albany-high-school-western-avenue.
- Gone: Ricketts, PA (Wikipedia and Petrillo's 1991 Ghost Towns of North Mountain: nothing but the rail bed named); Kansas City's Convention Hall (Wikipedia: demolished 1936); Hawthorne School, Tacoma (Lost Tacoma: demolished 1981).
- Hesitated: Hawthorne School. The video's tip says 1886 and the Lost Tacoma page, for the school at 519 E 28th St, gives no build year (only drawings of 1913); no second Hawthorne School in Tacoma turned up, so it was closed as gone.
- Pages that failed: wahcenter.net (403; web fetch approval withdrawn).

## Leads
None new: the ten leads not reached are still in the queue.

## Tips
- The web fetch tool asks for approval on an address that came from a search result list only by name; in an unattended run it timed out after five minutes. Search results that quote a page are quicker than trying it.
