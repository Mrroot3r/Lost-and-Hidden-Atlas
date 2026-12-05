# December 5, 2026: a leads session. Six places from the leads queue (tools/leadq.py), in six states.
# Each lead's row (or the video that named it) was a tip only: every fact below comes from a page opened in this session,
# named in the place's links.
from data_b import N
from data_ma import W
def L(t,u): return [t,u]
ST='On a city street: look from the pavement. Street parking only; no lot was looked for.'

BATCH={'key':'leads_bxxa','label':'Leads: Boise, Brooklyn, Janesville, Wichita, Newark (Ohio), Wadhams','added':'2026-12-05 07:00'}

PLACES=[
N('elks-temple-boise','Elks Temple','Boise','id','civic','standing',43.61818,-116.20255,'site','view','walk','','1913–1924',
  'A four-storey brick clubhouse of the Boise lodge of Elks, designed by Tourtellotte & Hummel in a modified Italian palazzo style. The lodge built the left three bays in 1913–1914 and added the two right-hand bays, along Ninth Street, in 1923–1924. Fires struck it several times; the worst gutted the inside on February 22, 1943. It went on the National Register in 1978. A fifth-floor penthouse was added in the 1980s, and it is now an office building called Jefferson Place, at 350 N. 9th Street (BoiseDev, 2025); the Register gives the address as 310 Jefferson Street and Wikipedia as 350 Jefferson Street.',
  'The street fronts on Jefferson and Ninth. They were dark red pressed brick with light grey Boise sandstone bands and trim (a 1914 newspaper, quoted by Wikipedia), but in 2025 the building was painted a dark grey-green (BoiseDev). Look for the shield-shaped plaques on the pilasters and the big metal cornice whose geometric blocks seem to hang from the brackets. The Ninth Street side has brick relief work on the second storey. The bronze elk head with light globes on its antlers was taken down when the lodge moved; the ground floor was refaced with a stone-like veneer before 1977. Interior not checked.',
  '',
  'A private building downtown: see it from the street. '+ST,
  [W('Elks Temple (Boise, Idaho)'),L('National Register record 78001032','https://npgallery.nps.gov/AssetDetail/NRIS/78001032'),L('National Register nomination form (1977)','https://npgallery.nps.gov/GetAsset/1425ac39-f798-40ec-ac03-a60e59254ef3'),L('Hummel Architects: Elks Building','https://hummelarch.com/elks-building/'),L('BoiseDev newsletter, June 20, 2025: downtown paint job','https://boisedev.com/newsletter/6-20-25-2-2-2/')],
  conf='mixed',brick='no',bcol='painted',arch='Tourtellotte & Hummel',archw='National Register record 78001032 and the 1977 nomination form'),
N('union-league-club-brooklyn','Union League Club of Brooklyn (Grant Square Senior Center)','Brooklyn (Crown Heights)','nyc','civic','standing',40.67673,-73.95248,'exact','view','walk','','1889–1890',
  'A Romanesque Revival clubhouse built for the Brooklyn branch of the Union League, the club founded in the Civil War by Union supporters, and a meeting place of Brooklyn\'s Republicans. Peter J. Lauritzen won the competition to design it; Brownstoner gives 1889 and the Historic Districts Council 1890. It had its own electric plant in the basement, a ballroom, a library, a gymnasium, a shooting range and a bowling alley. The club commissioned the bronze statue of Ulysses S. Grant by William Ordway Partridge that stands in the square in front, unveiled in 1896. The Unity Club, a Jewish organization, had the building from 1914 to 1943; it then became a yeshiva, and is now the Grant Square Senior Center.',
  'The Grant Square front at Rogers Avenue and Dean Street: brownstone busts of Lincoln and Grant above the entrance arches, a large eagle holding up the second-floor bay window, and rich terracotta trim with Byzantine leaf. The roofline was changed in the 1970s, when the Spanish tiles, the turreted observation tower and a gabled roof with a big dormer were taken off. The Grant statue is in the little square beside it. Interior not checked.',
  'A Republican club built a palace with its own power plant, then gave Brooklyn a statue of Grant to stand in front of it.',
  'A senior center in daily use: see it from the street and the square. Part of the Crown Heights North Historic District. '+ST,
  [L('Brownstoner: Building of the Day, 19-29 Rogers Avenue (Grant Square)','https://www.brownstoner.com/architecture/building-of-the-day-19-29-rogers-avenue-grant-square'),L('Historic Districts Council, Six to Celebrate: Former Union League Club of Brooklyn and the Grant statue','https://6tocelebrate.org/?p=4255')],
  conf='mixed',brick='yes',bcol='red',arch='Peter J. Lauritzen',archw='Brownstoner, Building of the Day (2012), and the Historic Districts Council\'s Six to Celebrate page'),
N('first-national-bank-janesville','First National Bank Building','Janesville','wi','civic','standing',42.68234,-89.02529,'exact','view','walk','','1912',
  'The First National Bank building at 100 West Milwaukee Street, built in 1912 by J. P. Cullen, the Janesville builders. It was later a Chase Bank location; by January 2020 crews restoring it had uncovered the old bank building again. Empty since, it is being made into the Children\'s Museum of Rock County: about three quarters of the building was taken down and rebuilt with steel framing and precast walls, keeping its historic front and its full columns. In July 2026 the museum expected to open in late October or early November 2026; whether it had opened was not confirmed when this was written.',
  'The old bank front on West Milwaukee Street, with its tall columns, kept while the rest was rebuilt; a June 2024 photograph, taken before the rebuilding, shows it in red brick with light stone columns and trim. Interior not checked; once the museum opens, its rooms are new.',
  '',
  'A children\'s museum in the making (Children\'s Museum of Rock County): see the front from the street. Hours not checked. '+ST,
  [L('J. P. Cullen: Children\'s Museum of Rock County','https://jpcullen.com/?p=11909'),L('J. P. Cullen: ground broken for the Children\'s Museum of Rock County','https://jpcullen.com/commercial/lets-play-ground-broken-for-childrens-museum-of-rock-county/'),L('Rock County Development Alliance: restoration of a historic downtown Janesville building (January 2020)','https://www.rockcountyalliance.com/take-an-inside-look-at-the-restoration-of-a-historic-downtown-janesville-building/'),L('Rock County Development Alliance: museum plans to open in late fall (July 2026)','https://www.rockcountyalliance.com/childrens-museum-plans-to-open-its-doors-in-late-fall-after-nearly-20-years-of-planning/'),L('Wisconsin Economic Development Corporation: grant for the museum (October 2025)','https://urbanmilwaukee.com/pressrelease/from-big-dreams-to-bigger-smiles-a-new-childrens-museum-is-coming-to-downtown-janesville/')],
  brick='yes',bcol='red',builder='J. P. Cullen',archw='J. P. Cullen\'s own project page: the building was originally built by JP Cullen in 1912'),
N('kansas-masonic-home-wichita','Kansas Masonic Home (Oxford Vista)','Wichita (Delano)','ks','inst','standing',37.67998,-97.35552,'site','view','drive','','1896–',
  'A home for the old, the widowed and the orphaned run by the Kansas Masons and the Order of the Eastern Star from 1896, on the homestead of Robert E. Lawrence, a Wichita pioneer, at Maple and Seneca streets. Lawrence built his limestone house in 1889 and sold it with the land in 1896 for $21,000; a chapel was added in 1906. The original home burned in 1916 and Spanish Colonial buildings with red tile roofs rose in its place over the following decades. The home closed suddenly; about a year later, in January 2024, Oxford Senior Living bought the 17-acre campus and reopened it as Oxford Vista, a senior community.',
  'The Spanish-style, red-tiled buildings among old trees, and at the entrance an arch of whitewashed brick and wrought iron with large Masonic emblems on each side. The 1906 chapel is the oldest building on the grounds and is to stay a chapel (the new owner, in The Wichita Eagle). Interior not checked.',
  '',
  'A private senior-living community where people live: see it from Maple Street, Seneca Street and Martinson Avenue (the address is 400 S. Martinson). '+ST,
  [L('The Wichita Eagle, via AOL: Wichita company closes on purchase of historic building (January 2024)','https://www.aol.com/wichita-company-closes-purchase-historic-171834745.html'),L('The Wichita Eagle, via Yahoo: the Kansas Masonic Home is selling to a new owner','https://ca.news.yahoo.com/kansas-masonic-home-selling-owner-161732092.html'),L('ICT in the ICT: Kansas Masonic Home fire','https://icintheict.com/kansas-masonic-home-fire/'),L('Waymarking: Kansas Masonic Home gateway','https://www.waymarking.com/waymarks/WMH0TJ_Kansas_Masonic_Home_Wichita_KS')],
  brick='?'),
N('pennsylvania-railroad-station-newark-oh','Pennsylvania Railroad Station','Newark','oh','rail','standing',40.05543,-82.400503,'site','view','walk','stations','1876–',
  'The passenger station of the Pan Handle line, the Pittsburgh, Cincinnati and St. Louis Railroad, later the Pennsylvania Railroad, at 25 East Walnut Street. The county library\'s walking tour and the county records office give 1876; the National Register record, Clio and a station survey give 1880. As many as 22 trains a day stopped here; passenger trains used it until about 1960, and Conrail then used it as a freight depot. The Evans Foundation bought it in 1992 for offices of several nonprofit foundations. It went on the National Register in 1979.',
  'The long red-brick station on Walnut Street by the tracks, with light stone window heads and a gabled centre over the door. It once had a central tower, since taken off. Interior not checked; it was opened for one day of free tours in September 2016, and is otherwise offices.',
  '',
  'Offices of the Evans Foundation: see it from the street. Trains still use the tracks beside it: stay off them. '+ST,
  [L('National Register record 79001881','https://npgallery.nps.gov/AssetDetail/NRIS/79001881'),L('Licking County Library: historic downtown walking tour (PDF)','https://www.lickingcountylibrary.org/media/1076/historic-downtown-walking-tour.pdf'),L('Licking County Records: rare opportunity to tour historic buildings (2016)','https://lcountyrecords.blogspot.com/2016/08/rare-opportunity-to-tour-historic_25.html'),L('Clio: Railroads in Licking County','https://theclio.com/entry/102297/tour/4'),L('Ohio railroad stations, Licking County (west2k.com)','https://west2k.com/ohstations/licking.shtml')],
  conf='mixed',brick='yes',bcol='red'),
N('wadhams-grange-hall','Wadhams Grange Hall','Wadhams','adk','civic','standing',44.22978,-73.46000,'site','view','drive','','1830–',
  'A long two-storey gable-roofed building in the hamlet of Wadhams, in the town of Westport, built as a store about 1830, enlarged in 1874 and made over in 1911 for the grange. It was the home of Wadhams Grange No. 1015, a chapter of the National Grange that for more than ninety-five years brought farm families together for lessons, entertainment and social gatherings. New York nominated it to the State and National Registers in December 2023.',
  'The long gable-roofed hall on Route 22 at 774 NY 22. Interior and present use not checked.',
  '',
  'Present owner and use not checked: see it from the road. Roadside parking only; none was looked for.',
  [L('Governor of New York: 37 nominations to the State and National Registers (December 29, 2023)','https://www.governor.ny.gov/news/governor-hochul-announces-37-nominations-state-and-national-registers-historic-places')],
  brick='?'),
]

PIN_NOTES={
 'elks-temple-boise':'Address point for 350 N. 9th Street from the ArcGIS geocoder, on the corner building at Ninth and Jefferson; the National Register point fell on a parking lot across the street and was not used.',
 'union-league-club-brooklyn':'Address point for 19 Rogers Avenue from the ArcGIS geocoder.',
 'first-national-bank-janesville':'Address point for 100 W. Milwaukee Street from the ArcGIS geocoder.',
 'kansas-masonic-home-wichita':'Address point for 400 S. Martinson Avenue from the ArcGIS geocoder, on the campus.',
 'pennsylvania-railroad-station-newark-oh':'The coordinate the west2k.com Ohio station survey gives for 25 East Walnut Street.',
 'wadhams-grange-hall':'Address point for 774 NY 22 from the ArcGIS geocoder.',
}
