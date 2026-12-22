# later_tqrd: the later pile, through the owner's Chrome (December 22, 2026)

A scheduled run of job 13. Twelve places whose page would not open for the dates and architects jobs were tried in one tab of the owner's Chrome, read only. Nothing was typed, no sign-in, no robot check passed. Files: `tools/built_ghaf.py`, `tools/archs_tqrd.py`, `tools/facts_cwkp.py`.

Result: 1 place got dates, 1 got an architect, 3 were recorded as looked, 7 as later.

## Dates (built.py)

| Place | Page | Opened? | Recorded |
|---|---|---|---|
| vernon-court-newport | en.wikipedia.org/wiki/Vernon_Court | yes | set: begun 1900, completed 1901 (the fact box) |
| | americanillustration.org/?p=11 | yes | in the note: the museum says "designed and built in 1898" |
| | americanillustration.org/?p=34, hmdb.org m=107402 | yes | nothing on the building's dates |
| spratt-allen-aull-house-lexington-mo | en.wikipedia.org/wiki/Spratt-Allen-Aull_House | yes | looked: "about 1840" only; facts style Greek Revival, material brick |
| | mostateparks.com Lafayette County list | yes | name, address and listing date only |
| holy-trinity-catholic-church-shreveport | dioshpt.org/church/holy-trinity-church | yes | looked: "Established In: 1856" only |
| blennerhassett-museum-parkersburg | wvculture.org nomination PDF | opened in the PDF viewer, no text to read | later |
| | wvstateparks.com additional-information | yes | no date |
| schine-memorial-hall-gloversville | en.wikipedia.org district article | yes | "Second Empire, 1881" only |
| | governor.ny.gov release, May 30, 2025 | yes | no building date |
| | two downtowngloversville.org PDFs, dos.ny.gov | not tried (PDFs) | later |
| old-gray-county-courthouse-cimarron-ks | en.wikipedia.org/wiki/Old_Gray_County_Courthouse | yes | "built as a department store in 1880" only |
| | npgallery.nps.gov/AssetDetail/NRIS/09000873 | yes | no date |
| | npgallery nomination PDF | not tried (PDF) | later |

## Architects (archs.py)

| Place | Page | Opened? | Recorded |
|---|---|---|---|
| first-presbyterian-port-gibson | sah-archipedia.org/buildings/MS-02-ND73 | yes | set: James Jones; facts style Romanesque Revival, material brick; stucco |
| | hmdb.org m=104345 | yes | names nobody |
| kings-park-psychiatric-center | parks.ny.gov release on York Hall, Nov. 9, 2023 | yes | looked: "built between 1930 and 1932", Colonial Revival, nobody named |
| | preservationlongisland.org York Hall note | yes | names nobody |
| foundry-school-cold-spring-ny | home.nps.gov NHL nomination PDF | opened in the PDF viewer, no text to read | later |
| | hmdb.org m=71315 | yes | names nobody |
| blount-library-franklinville | sites.rootsweb.com/~nycattar/towns/franklin/blount.htm | loaded, but gave no text | later |
| poestenkill-gorge | newyorkhistoryblog.com/2012/03/page/4 | did not finish loading in one try | later |
| stephenson-charcoal-kilns-mi | core.ac.uk/download/524789615.pdf | robot check ("Just a moment... Performing security verification"), left alone | later |

Pages opened and read: 17. Tried and not read: 5 (2 PDFs that opened without text, 1 page with no text, 1 that did not load, 1 robot check). Three more PDFs for two places were not tried once it was plain a PDF cannot be read this way.

## Not checked

- Vernon Court's two versions were not settled: Wikipedia's fact box (1900 to 1901) is recorded and the museum's "1898" is in the note. Wikipedia's own category says "Houses completed in 1898".
- The First Presbyterian material (stuccoed brick) is SAH Archipedia's wording, not seen in a picture.

## Tips for the next session

- **A PDF cannot be read by this job.** Chrome shows it in its viewer and the page-text reader answers "No text content found" (wvculture.org and home.nps.gov, both tried). Five of the seven "later" places here wait on a PDF or a robot check, and all seven had now failed twice, so the tool rests them. A place whose only unread source is a PDF will not be settled through the browser; `form.py` or `page.py` from the shell is the road for those.
- core.ac.uk shows a Cloudflare robot check to the owner's Chrome too.
- No page told the session to do anything.
