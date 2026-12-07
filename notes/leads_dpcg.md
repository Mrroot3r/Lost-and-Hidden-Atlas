# leads_dpcg: Leads settled: Walla Walla, Weldon, Miramichi, Kohala
state: Hawaii, New Brunswick, North Carolina, Washington
region: hi, nb, nc, wa
date: 2026-12-07
places: 5
file: data_leads_dpcg.py

## What this batch is
A scheduled leads session (December 7, 2026) was handed 16 leads by `leadq.py next 16` and settled 15: 4 added (5 places), 2 already on the map, 5 gone, 4 nosource, 0 dropped, 1 later; none left untouched. Added: St. Patrick Catholic Church, Walla Walla (Walla Walla Union-Bulletin 2023, Wikipedia on Donald MacKay, Mass times from wwcatholic.org); the Roanoke Canal aqueduct over Chockoyotte Creek at Weldon (Wikipedia, the NC highway marker E-35 text, and the trail-guide panel on HMdb 180515; pinned where the trail crosses the creek on OpenStreetMap, with the Aqueduct parking lot as `th=`); the Governor's Mansion and the Bremner Hotel in Miramichi (Canadian Register only, entries 8866 and 5628; present use and owners not checked; the Opera House of the same lead was already on the map); and the Tong Wo Society Building at Kapaau (1978 Register form and Ke Ola Magazine, 2020). Not checked: anything on the ground; the Roanoke Canal Trail's hours (roanokecanal.com reset the connection and the web fetch tool's approval went unanswered); red brick for St. Patrick's and the Governor's Mansion (no picture found). Hesitations: Waymarking says St. Patrick's complex is on the National Register (1995), but Wikipedia's county list does not have it, so the entry does not claim a listing. The Tong Wo hall's dates disagree in kind: the caretaker gives built 1884, dedicated 1886; the Register form gives only 1886 as the society's founding. The Wichita Missouri Pacific lead was closed as gone on one rail blog that puts MoPac in the 1911 depot at 517 West Douglas, razed 1964; the video's building could not otherwise be identified. The Springfield YMCA lead: the 1908 building is gone, and the 1962 Y is mid-century, so not wanted. The Sage mansion at Menands was left as nosource: it seems to stand at 7 Sage Road (OpenStreetMap, aerial) inside a private development, but no source read says what it is now or that it can be seen from a public way. Pages that failed: 42floors.com (403) and brokensidewalk.com (500) for the Mary Anderson Theatre in Louisville (left as later); menandsny.gov (403 to the shell, read with the web fetch tool); roanokecanal.com, historicweldonnc.com, landmarkhunter.com (connection reset).

## Leads
Places you read about and could not finish. One row each; delete the example row. Leave the table header.

| Place | Where | What is known | What is missing |
|---|---|---|---|

## Tips
- wwcatholic.org gives Mass times for all three Walla Walla Catholic parishes on its front page and reads with `page.py --all`; the Spokane diocese directory (dioceseofspokane.org/directory) names each parish's website.
- A lead closed with `leadq.py done ... gone --lost "<year> <how>"` writes "Lost <year>" into the row: give `--lost` only when the source gives the year, never an estimate (`leadq.py` refuses a second `done` for the same key, so a wrong one has to be mended in the lead file by hand).
