from data_b import N
from data_ma import W
BATCH={'key':'lookout_me_ltme','label':'Fire lookouts, Maine','added':'2026-12-22 22:48'}
T=['Forest Fire Lookout Association: Maine','https://www.firelookout.org/lookouts/us/me/']
H=['Forest Fire Lookouts of Maine, A to P','https://firelookout.ipage.com/lookouts/me/hiltonlegacy/page2.htm']
H3=['Forest Fire Lookouts of Maine, P to Z','https://firelookout.ipage.com/lookouts/me/hiltonlegacy/page3.htm']
C=['Forest Fire Lookout Association: Maine report for 2025 (PDF)','https://firelookout.org/wp-content/uploads/2026/01/cr-me-2025.pdf']
SJ=['Sun Journal: list of Franklin and Oxford County fire towers','https://www.sunjournal.com/?p=9939264']
PLACES=[
N('deasey-mountain-lookout-katahdin-woods','Deasey Mountain Fire Lookout','T3 R7 WELS (Katahdin Woods)','men','landmark','standing',45.94142,-68.68553,'exact','public','hike','',
 '1929–',
 'There is no tower here: an eight-foot-square wooden cab was set straight on the ground in 1929 and tied down with four cables. A watcher used it until 1969. The Maine chapter of the International Appalachian Trail looked after it for 15 years, and in 2024 the Park Service restored it with students from a high school.',
 'A small wooden cab. Inside is a copy of the watcher\'s sighting instrument and map, put there in 2016.',
 'A lookout with no tower, held down by cables.',
 'Katahdin Woods and Waters National Monument, on the International Appalachian Trail. The Park Service page gives no trail length or trailhead; ask the monument before you set out.',
 [['Katahdin Woods and Waters: Deasey Mountain Fire Lookout','https://www.nps.gov/kaww/learn/historyculture/deasey-mountain-fire-lookout.htm'],H],brick='no'),
N('big-moose-mountain-fire-tower-greenville','Big Moose Mountain Fire Tower','Greenville','men','landmark','standing',45.42603,-69.59235,'exact','public','drive','',
 '1905; steel tower 1919; moved here 2011',
 'Maine\'s first watchman, William Hilton, went to work on this mountain, then called Squaw Mountain, in 1905, in a 22-foot log tower built by the M. G. Shaw Lumber Company. It has been called the first fire tower in the country. Twelve feet of steel replaced the logs in 1919, and the cab was rebuilt in 1937 after lightning. In October 2011 the Maine Forest Service lifted the tower off the summit by air, and it was put together again beside this visitor center in 2015. (One report says it is the 1905 tower that stands here; the others describe the steel one.)',
 'A low steel tower with its cab, and a copy of the watchman\'s cabin.',
 'It came down from its mountain by air.',
 'Beside the Moosehead Lake visitor center on Route 15 in Greenville. The center\'s hours, and whether the cab is open, were not checked.',
 [['Central Maine: hiking Big Moose Mountain (2020)','https://www.centralmaine.com/?p=1969279'],['Bangor Daily News: fire tower finds a new home (2011)','https://www.bangordailynews.com/2011/10/18/outdoors/maine-forest-service-fire-detection-icon-finds-new-home-in-greenville'],C,H3],conf='mixed',brick='no'),
N('mount-chase-fire-tower-patten','Mount Chase Fire Tower (Patten Lumbermen\'s Museum)','Patten','men','landmark','standing',46.0024,-68.45385,'site','open','drive','',
 '1917; moved to the museum c.2015',
 'This lookout was moved to a new foundation at the lumbermen\'s museum about 2015. Before that it was the watchman\'s post on Mount Chase, where a wooden tower of 1909 had given way to 16 feet of steel in 1917.',
 'The Mount Chase lookout on its new base, on the grounds of a museum of the logging trade.',
 '',
 'Patten Lumbermen\'s Museum, 61 Shin Pond Road, Patten. Open in the warm months; in 2015 the season ran from late May to mid-October. The present days and prices were not checked.',
 [['Patten Lumbermen\'s Museum: 2015 newsletter (PDF)','https://lumbermensmuseum.org/wp-content/uploads/2020/04/2015-Newsletter.pdf'],H,T],brick='no',hours='?'),
N('mount-pisgah-fire-tower-winthrop','Mount Pisgah Fire Tower','Winthrop','mec','landmark','standing',44.30608,-70.02392,'exact','public','hike','',
 '1949–',
 'Mount Washington shows on the western skyline from this tower, and the Camden Hills on the eastern. The state watched for fires from its 60 feet of Aermotor steel from 1949 to 1992. The town of Winthrop and the Kennebec Land Trust own it now and keep it open.',
 'A 60-foot steel tower on the summit.',
 '',
 'The town of Winthrop and the Kennebec Land Trust own and look after the tower, which is open to the public. The Tower Trail is 0.7 mile, or make a loop with the 1.3-mile Blueberry Trail. Lengths are from Wikipedia; the land trust\'s page was not read.',
 [W('Mount Pisgah (Kennebec County, Maine)'),H,T],
 th=[44.30135,-70.03716],thn='Tower Road lot',brick='no'),
N('pleasant-mountain-fire-tower-denmark','Pleasant Mountain Fire Tower','Denmark','mes','landmark','standing',44.02703,-70.82233,'exact','public','hike','',
 'c.1919-20–',
 'Twelve feet were taken off this tower in 1960, by a lake association\'s account; a newspaper list says it was rebuilt in 1968. It had started at 48 feet, in 1919 or 1920, and forest wardens kept watch from it into the 1960s.',
 'A steel tower, now about 36 feet high, on a summit of 2,006 feet.',
 '',
 'Loon Echo Land Trust owns more than 2,000 acres on the east side and keeps a 10-mile network of trails. The Ledges Trail starts from a lot on the east side. No page read says whether the tower may be climbed; trail lengths not checked.',
 [['Moose Pond Association: Pleasant Mountain trails','https://moosepondassociation.org/?p=12540'],W('Pleasant Mountain'),SJ,H],conf='mixed',
 th=[44.02448,-70.7972],thn='Ledges Trail lot, Mountain Road',brick='no'),
N('ossipee-hill-fire-tower-waterboro','Ossipee Hill Fire Tower','Waterboro','mes','landmark','standing',43.58772,-70.73937,'exact','public','hike','',
 '1918; wooden tower 1947',
 'The forest fires of October 1947 damaged the steel tower on this hill, and its replacement was built of wood, 35 feet high, with a room at the top for the watchman to live in. It never quite retired. Volunteers opened it again in 1991, and a steward still opens and closes it.',
 'A 35-foot wooden tower with a room at the top.',
 'Built of wood to replace a tower the 1947 fires had damaged.',
 'The top room is locked, but a hiking page found two flights of stairs open as far as a landing. It parks at the end of the pavement on McLucas Road and walks 0.9 mile one way. Timbers were due for replacement in 2025. Who owns the hilltop was not checked.',
 [['Maine by Foot: Ossipee Hill','https://mainebyfoot.com/ossipee-hill-waterboro/'],C,H,['Firehouse: the volunteer lookouts of York County','https://www.firehouse.com/operations-training/article/10545477/the-volunteer-fire-lookouts-of-maines-york-county']],brick='no'),
]
PIN_NOTES={
 'deasey-mountain-lookout-katahdin-woods':'The position is the Forest Fire Lookout Association\'s; the small cab shows at the pin on the satellite picture.',
 'big-moose-mountain-fire-tower-greenville':'The position is the Forest Fire Lookout Association\'s; the tower shows at the pin on the satellite picture, between the visitor center and the copy of the watchman\'s cabin.',
 'mount-chase-fire-tower-patten':'The position is the Forest Fire Lookout Association\'s; it falls in the museum\'s back yard on the aerial, but which of the small structures there is the lookout could not be told.',
 'mount-pisgah-fire-tower-winthrop':'The position is the Forest Fire Lookout Association\'s; the tower shows at the pin on the state aerial. The parking point is a small lot.',
 'pleasant-mountain-fire-tower-denmark':'The position is the Forest Fire Lookout Association\'s; the tower shows at the pin on the open summit on the satellite picture. The parking point is a lot with cars.',
 'ossipee-hill-fire-tower-waterboro':'The position is the Forest Fire Lookout Association\'s; the tower and its shadow show a few metres north-west of the pin on the satellite picture.',
}
