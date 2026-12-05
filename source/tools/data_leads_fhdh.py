# December 5, 2026: six places taken from the leads queue (two names heard in walk-through videos, four leads from the
# leads list), each checked in sources opened for this batch: Wikipedia and Travel Nevada for Hamilton; the Pomeroy
# Foundation marker as transcribed on HMdb for the Belmont Powder Mill; Wikipedia and the National Register record for the
# Galveston Causeway; Wikipedia, a Kootenay archive photograph record and the provincial resort review for Zincton; the
# city's landmark designation application for the Knights of Columbus hall in Denver; Wikipedia for the New Haven Green.
# Nothing comes from a video.
from data_b import N
from data_ma import W
def L(t,u): return [t,u]

BATCH={'key':'leads_fhdh','label':'Leads: a Nevada ghost town, a powder mill, a causeway, a mine ruin, a club hall and a town green','added':'2026-12-05 19:04'}

PLACES=[
N('hamilton-ghost-town-nv','Hamilton (White Pine mining district ghost town)','Hamilton','nv','town','ruins',39.25306,-115.485,'area','view','drive','','1868–1930s',
  "A silver boomtown that sprang up in 1868 below Treasure Hill, first as Cave City, then named for the promoter W. H. Hamilton. By the summer of 1869 it held several thousand people (Wikipedia gives about 12,000; Nevada Magazine says half of the district's 20,000), with saloons, breweries, theatres and dance halls, and it became the first seat of White Pine County. The ore proved shallow and the town was already shrinking by 1870. Fire swept the business district in 1873, and another in 1885 destroyed the brick courthouse with its records; the county seat went to Ely, in 1885 by Wikipedia's account and two years after the fire by Nevada Magazine's. A few people stayed until the post office closed in the Depression.",
  look="Scattered ruins in the sagebrush below Mount Hamilton: weathered shacks, crumbling brick and stone walls, the ruin of the old hotel, about a dozen structures in all, and a row of old cast-iron mining machinery lined up along the main street (Nevada Magazine). A metal shop in the middle of town is from a mining revival of the 1980s. Travel Nevada mentions a cemetery and the stone ruins of Treasure City higher up the hill. Much of the town was carried off for building material after the 1950s.",
  hook="A county seat of 1869 that was a ghost within a few years of its founding.",
  accn="Reached by a dirt road of about 10 to 11 miles south from U.S. 50, roughly 45 to 47 miles east of Ely (Travel Nevada; Nevada Magazine). Travel Nevada calls it a seasonal road, closed in winter, to be skipped when wet, and recommends a high-clearance four-wheel-drive vehicle; Nevada Magazine says most higher-clearance vehicles manage it. Who owns the townsite was not found: the federal land map shows no public unit at the pin, so look from the road, leave the ruins as they are and go into nothing. No services.",
  links=[W('Hamilton, Nevada'),
         L('Travel Nevada: Hamilton Ghost Town','https://travelnevada.com/ghost-town/hamilton-ghost-town/'),
         L('Nevada Magazine: Hamilton (Spring/Summer 2026)','https://travelnevada.com/nevada-magazine/hamilton/')],
  conf='mixed',brick='?',hours='',
  th=None,thn=None),
N('belmont-powder-mill-site-new-woodstock','Site of the Belmont Powder Mill','New Woodstock','cny','industry','marker',42.88003,-75.84681,'area','view','drive','','1888–1898',
  "A gunpowder mill set up in 1888 by J. D. Griswold of Cazenovia on Chittenango Creek, a remote spot chosen for the danger of explosions and for water power. He bought 45 acres in 1887, and the local paper that August described five buildings, a canal of 2,280 feet and a dam. In October 1898 an explosion heard for 50 miles ended the mill for good.",
  look="A blue and gold roadside marker of 2015 (William G. Pomeroy Foundation, number 239) on East Road. Nothing read says what, if anything, is left of the mill buildings, canal or dam: not checked.",
  hook="A powder mill that ended in a blast heard fifty miles away.",
  accn="The marker stands beside East Road (County Route 65) at about 3248 East Road, on the right going north (HMdb). Read it from the road shoulder; the land round it is not known to be open (the federal land map shows no public land there), so stay by the road.",
  links=[L('HMdb: Site of Belmont Powder Mill','https://www.hmdb.org/m.asp?m=268400')],
  conf='',brick='?',hours='',
  th=None,thn=None),
N('galveston-causeway-1912','Galveston Causeway of 1912 (railroad causeway)','Galveston','tx','rail','standing',29.29748,-94.88566,'site','view','drive','','1912–',
  "The first fixed link between Galveston Island and the mainland, built in 1912 across Galveston Bay from Virginia Point, carrying both the railroad and the road. Motor traffic moved to new causeways built to the west in 1939, leaving the old one to the trains. It was listed on the National Register in 1976 and is a State Antiquities Landmark. Its drawspan was replaced in 1987 and again in 2012, when a vertical-lift span went in to widen the channel.",
  look="The old causeway runs beside the Interstate 45 bridges; the caption of Wikipedia's picture calls it the old 1912 causeway, now a railroad bridge. The Register record names the Concrete Steel Engineering Company and the Penn Bridge Company. The lift span over the waterway is from 2012.",
  hook="The 1912 causeway that first tied Galveston to the mainland, still carrying trains.",
  accn="An active railroad bridge owned by the railroads (Wikipedia names BNSF and Union Pacific); stay off it. It is seen from the Interstate 45 causeway beside it, where there is no stopping; no public lot near either end was found.",
  links=[W('Galveston Causeway'),
         L('National Register record: Galveston Causeway','https://npgallery.nps.gov/AssetDetail/NRIS/76002028')],
  conf='',brick='?',hours='',
  arch='Concrete Steel Engineering Company',builder='Penn Bridge Company',archw="National Register record (architects: Concrete Steel Engineering Co., Penn Bridge Co.); Wikipedia's infobox gives Penn Bridge Company as builder and Concrete Steel Engineering Company as engineer.",
  th=None,thn=None),
N('zincton-lucky-jim-mill-ruins','Zincton: Lucky Jim mine mill ruins','Zincton','bc','industry','ruins',50.03306,-117.20111,'area','view','drive','','1928–1959',
  "The Lucky Jim zinc claim was found in 1892 and worked off and on for decades; the railway that served it gave the stop the name Zincton by 1911. In 1927 the Victoria Syndicate took over the claims and rebuilt the town, and the next year it built a mill at Zincton. The mine closed in 1959, and in the 1980s fire destroyed the derelict buildings.",
  look="Wikipedia says concrete ruins now fill the overgrown site. A 1970 photograph in the Arrow Lakes Historical Society archives shows the ruins of the mine and townsite as seen from the highway. The pin is Wikipedia's point for the place, not a ruin seen on the aerial.",
  hook="Concrete bones of a zinc mill burned out in the 1980s, beside the Kaslo road.",
  accn="On BC Highway 31A, about 15 km north-east of New Denver and 31 km north-west of Kaslo (Wikipedia). Who owns the ruins was not found: a resort proposed for the area puts its base on private land beside the old townsite, so look from the highway and go onto nothing.",
  links=[W('Zincton, British Columbia'),
         L('Arrow Lakes Historical Society: Ruins of Lucky Jim Mine, Zincton, winter 1970','https://alhs-archives.com/document/2018-027-16-94-ruins-of-lucky-jim-mine-zincton-winter-1970')],
  conf='',brick='?',hours='',
  th=None,thn=None),
N('knights-of-columbus-hall-denver','Knights of Columbus Hall (Fletcher carriage house), 1555 Grant Street','Denver','co','civic','standing',39.74105,-104.98400,'exact','view','walk','','1889–1928',
  "Donald Fletcher built a stone house with a stable and carriage house with a water tower here in 1889–90. Knights of Columbus Denver Council 539 bought the whole property in 1919, added a two-storey brick school in 1920, and in 1928 had the young architect Temple Buell rework the school and the old carriage house into one event hall, reusing the stable's stone walls, its gables and its slate-roofed water tower. The Fletcher house itself was pulled down in 1963 for a parking lot, and a flat-roofed hall was added on the south. The council still owns and uses the halls, and a city landmark application was filed for them.",
  look="The 1928 hall facing Grant Street: red Manitou sandstone in shades, coursed to the sills and random above, front gables at each end, two off-centre doorways and the old round water tower with its conical slate roof; the back wall is brick on a sandstone base (landmark application). The 1963 hall beside it is plain mid-century work. A private club: interior not checked.",
  hook="A Victorian carriage house and water tower folded into a 1928 club hall by Temple Buell.",
  accn="Owned by the Home of Denver, Inc. (Knights of Columbus Denver Council 539), at 1555 N. Grant Street (landmark application). Look from the Grant Street sidewalk; street parking, not checked.",
  links=[L('City of Denver: 1555 N. Grant St. landmark application (PDF)','https://denvergov.org/files/assets/public/v/2/community-planning-and-development/documents/landmark-preservation/designation-applications/1555-n-grant-st/1555_n_grant_landmark_application.pdf')],
  conf='',brick='some',hours='',
  arch='Temple Buell',archw="Denver landmark application for 1555 N. Grant Street: the 1928 remodelling was an early design by Temple Buell.",
  th=None,thn=None),
N('new-haven-green','New Haven Green','New Haven','ctsw','inst','standing',41.30803,-72.92698,'site','public','walk','','1638–',
  "The central square of the nine-square plan the Puritan colonists laid out, a town green since at least 1638. It once held a meeting house, a watch house, a prison, a school and a run of state houses from the years when New Haven shared the capital with Hartford, the last of them a Greek Revival building of 1831 by Ithiel Town. For its first 150 years it was the town's burying ground: burials stopped by 1821 and many headstones were taken to Grove Street Cemetery, but the dead were not moved, and an estimated 4,000 to 5,000 people still lie beneath it. Its three early 19th-century churches made it a National Historic Landmark district in 1970.",
  look="Sixteen acres of lawn and elms between College, Chapel, Church and Elm Streets, cut in two by Temple Street, with Center, United and Trinity churches standing in a row on the upper half. A small part of the old burying ground can be seen in the crypt under Center Church. Replanted elms recall the trees that gave the Elm City its name.",
  hook="A Puritan town green with thousands of graves still under the grass.",
  accn="Owned by the Committee of the Proprietors of Common and Undivided Lands at New Haven, a private body, and used as a public park (Wikipedia). Open ground in the middle of downtown; street and garage parking round it.",
  links=[W('New Haven Green')],
  conf='',brick='?',hours='',
  apart=['center-church-on-the-green-new-haven: the green as a whole, not one of the churches on it',
         'trinity-church-on-the-green-new-haven: the green as a whole, not one of the churches on it',
         'united-church-on-the-green-new-haven: the green as a whole, not one of the churches on it'],
  th=None,thn=None),
]

PIN_NOTES={
 'hamilton-ghost-town-nv':"Wikipedia's coordinate for the town; OpenStreetMap puts the locality within 20 m. It marks the townsite as a whole.",
 'belmont-powder-mill-site-new-woodstock':"HMdb's position for the marker on East Road; the mill site itself on Chittenango Creek was not located.",
 'galveston-causeway-1912':"Moved about 200 m from Wikipedia's coordinate, which fell on the Interstate 45 bridges, onto the lift span of the narrower railroad causeway seen on the aerial just north-east of them.",
 'zincton-lucky-jim-mill-ruins':"Wikipedia's coordinate for Zincton; the ruins themselves were not picked out on the aerial.",
 'knights-of-columbus-hall-denver':"ArcGIS address point for 1555 N Grant St.",
 'new-haven-green':"Wikipedia's coordinate for the green.",
}
