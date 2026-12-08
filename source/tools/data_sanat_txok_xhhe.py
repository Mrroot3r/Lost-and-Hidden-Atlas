# December 8, 2026: tuberculosis sanatoriums of Texas and Oklahoma, a batch of the themed sanatorium pass.
# Sources opened in this session: the National Register record and nomination form for the Eastern Oklahoma
# Tuberculosis Sanatorium (10001008); the Eastern Oklahoma Tuberculosis Sanatorium site by Stacey and Kelly Bayles
# (eots.omeka.net, 2011); KGOU (August 21, 2023) on the closing of the Talihina veterans home; Asylum Projects on the
# Clinton, Talihina and Carlsbad sanatoria; Abandoned Oklahoma on Clinton and Talihina; the Encyclopedia of Oklahoma
# History and Culture (Clinton); the Oklahoma Department of Veterans Affairs page for the Clinton home; the Handbook of
# Texas (Sanatorium, Texas); the Texas Historical Commission's marker records for Anti-Tuberculosis Colony No. 1 and the
# Hendricks-Laws Sanatorium; El Paso Community College's borderlands article on El Paso's sanatoria; DigiE (El Paso).
from data_b import N
from data_ma import W
BATCH={'key':'sanat_txok_xhhe','label':'Tuberculosis sanatoriums, Texas and Oklahoma','added':'2026-12-08 05:31'}
def L(t,u): return [t,u]
PLACES=[
# ---- Oklahoma ----
N('eastern-oklahoma-tb-sanatorium-talihina-ok','Eastern Oklahoma Tuberculosis Sanatorium','Talihina','ok','inst','standing',34.76801,-95.08221,'site','view','drive','','1921–1975',
  "After a 1918 survey showed that Oklahoma had almost nowhere to treat tuberculosis, the legislature voted money for two state sanatoriums, one at Talihina and one at Clinton. The Talihina sanatorium, on Winding Stair Mountain about three miles northwest of town, took its first patients in November 1921 (the National Register form gives November 1; Asylum Projects gives November 21) and grew into the largest tuberculosis hospital in the state, a village of its own with a dairy herd, orchard and farm. About 14,000 patients were admitted between 1921 and 1967, when the state's tuberculosis hospitals were combined; Asylum Projects says the sanatorium itself closed in 1975. The campus then became the Oklahoma Veterans Center's Talihina home, which the state closed in October 2023. It was put on the National Register in 2011.",
  "A campus of red brick and limestone buildings round a park: the Harper Building (about 1930), built for children, with HARPER cut in the frieze over its door; the three-storey 1937 hospital, whose limestone keystone over the entrance carries the double-barred cross of the fight against tuberculosis, picked out in red; the 1928 Service Building with an eight-column Ionic portico topped by urns; the 1924 power house and laundry, the 1926 nurses' hall, a 1924 water tower by the Chicago Bridge and Iron Works, a pond and the ruins of the dairy. A 2011 survey called the Harper Building and the nurses' home poor. Interior not checked.",
  'A whole sanatorium village on a mountain, left empty when the veterans home closed in 2023.',
  'State land, 10014 SE 1138th Avenue, northwest of Talihina; the veterans home closed in October 2023 and what the state will do with the campus was not found. Abandoned Oklahoma says security patrols the grounds and that people who go in without leave are prosecuted. Whether the campus road is open to the public was not checked: treat it as closed and look from the public road.',
  [L('National Register record: Eastern Oklahoma Tuberculosis Sanatorium','https://npgallery.nps.gov/AssetDetail/NRIS/10001008'),
   L('National Register nomination form (2010)','https://npgallery.nps.gov/GetAsset/0b217c14-6f37-45fa-9b75-538f3d8aafe7'),
   L('Eastern Oklahoma Tuberculosis Sanatorium: present-day buildings (2011)','https://eots.omeka.net/collections/show/13'),
   L('KGOU: Oklahoma is shutting down a rural veterans home (2023)','https://www.kgou.org/2023-08-21/oklahoma-is-shutting-down-a-rural-veterans-home-what-does-that-mean-for-people-who-live-there'),
   L('Asylum Projects: Oklahoma Tuberculosis Sanatorium','https://asylumprojects.org/index.php/Oklahoma_Tuberculosis_Sanatorium')],
  conf='mixed',brick='yes',bcol='red',arch='Layton, Hicks and Forsyth',archw='National Register form: the 1928 Service Building, Layton, Hicks and Forsyth Architects; the Park Service record names the firm as architect',
  th=None,thn=None),
N('western-oklahoma-tb-sanatorium-clinton-ok','Western Oklahoma Tuberculosis Sanatorium (Clinton Veterans Home)','Clinton','ok','inst','standing',35.49263,-98.96438,'area','view','drive','','1922–1972',
  "The second of the two state sanatoriums voted after the 1918 survey, it was built on land a mile south of Clinton that the town gave the state, and took its first patients in 1922 (Asylum Projects gives April 3, 1922; Abandoned Oklahoma says mid-1922). Abandoned Oklahoma names the architects as Ed J. Peters and A. M. Jenkins and the builder as the Manhattan Construction Company. From 1931 its south ward took the Black patients moved from the state's sanatorium at Boley. The sanatorium closed in 1972 and the grounds became the Clinton Veterans Center, a state veterans home.",
  "The veterans home occupies the old grounds, and Asylum Projects says few of the sanatorium buildings are left. Abandoned Oklahoma lists the 1932 nurses' home and a dairy barn of about 1922 as still standing and empty, and says a guard told its writer that many old buildings were to come down. The sanatorium cemetery, with flat concrete markers that carried hand-made brass plates, lies on the veterans center's land and was overgrown when a university group searched it in 2012. Which buildings stand now was not checked.",
  '',
  'An active state veterans home, 1701 South 4th Street, run by the Oklahoma Department of Veterans Affairs. Not open to visitors: look from the public road. Abandoned Oklahoma says the grounds are watched day and night and trespassers are prosecuted. The cemetery is on the home\'s land.',
  [L('Asylum Projects: Western Oklahoma Tuberculosis Sanatorium','https://www.asylumprojects.org/index.php/Western_Oklahoma_Tuberculosis_Sanatorium'),
   L('Abandoned Oklahoma: Western Oklahoma Tuberculosis Sanitorium','https://abandonedok.com/western-oklahoma-tuberculosis-sanitorium/'),
   L('Encyclopedia of Oklahoma History and Culture: Clinton','https://www.okhistory.org/publications/enc/entry.php?entry=CL016'),
   L('Oklahoma Department of Veterans Affairs: Clinton Veterans Home','https://oklahoma.gov/veterans/veterans-homes/clinton.html')],
  conf='mixed',brick='?',arch='Ed J. Peters; A. M. Jenkins',builder='Manhattan Construction Company',archw='Abandoned Oklahoma: architects Ed J. Peters and A. M. Jenkins, built by the Manhattan Construction Company',
  th=None,thn=None),
# ---- Texas ----
N('anti-tuberculosis-colony-carlsbad-tx','Anti-Tuberculosis Colony No. 1 (State Tuberculosis Sanatorium, McKnight State Tuberculosis Hospital)','Carlsbad','tx','inst','marker',31.60919,-100.65156,'area','public','drive','','1912–1969',
  "Texas's first state tuberculosis sanatorium, set up under a 1911 law, opened with a barbecue on July 4, 1912 on 330 acres near Carlsbad, sixteen miles northwest of San Angelo, with four buildings and 57 beds. Renamed the State Tuberculosis Sanatorium (1913 in the Handbook of Texas; the marker gives State Sanatorium, 1919) and run from 1914 to 1950 by Dr. J. B. McKnight, it grew to nearly 1,000 acres and thirty-five buildings, with its own post office (the place was called Sanatorium, Texas), school, power plant and dairy, a nursing school from 1915 and a children's preventorium. It became McKnight State Sanatorium in 1951 and McKnight State Tuberculosis Hospital in 1955, and after treating about 50,000 adults and 5,000 children it was turned into the San Angelo State School in September 1969 (the marker gives 1971 for the closing).",
  "A state historical marker of 1997 on US 87 stands across the highway from the grounds. The campus is still a state institution, now for people with intellectual disabilities. A 2020 visitor saw mostly later buildings from the fenced road, with older ones behind them; which sanatorium buildings survive was not checked.",
  "Texas's first tuberculosis colony, big enough to have its own post office.",
  'The marker record gives its address as US 87; it stands on a turnout of the highway at Carlsbad. The campus across the highway is an active state facility and not open to visitors: look from the road.',
  [L('Texas Historical Commission: Anti-Tuberculosis Colony No. 1 marker','https://atlas.thc.texas.gov/Details/5451012228'),
   L('Handbook of Texas: Sanatorium, Texas','https://www.tshaonline.org/handbook/entries/sanatorium-tx'),
   L('Asylum Projects: McKnight State Tuberculosis Hospital','https://asylumprojects.org/index.php/McKnight_State_Tuberculosis_Hospital')],
  conf='mixed',brick='?',th=None,thn=None),
N('hendricks-laws-sanatorium-el-paso-tx','Hendricks-Laws Sanatorium (Roger Bacon Seminary)','El Paso','tx','inst','standing',31.79820,-106.43799,'site','view','drive','','1914–1940',
  "Dr. Charles M. Hendricks built this private tuberculosis sanatorium in 1914 with R. D. Harvey, and Dr. James W. Laws was its co-director; it had 53 private rooms with their own showers, sleeping porches and tiled walls. El Paso's high, dry air and its railways made the city a centre for treating consumptives, and the state marker says this was the only sanatorium there with an apparatus for collapsing both lungs in turn to rest them. It closed in 1940, and Franciscans from Mexico bought it for the Roger Bacon Franciscan Seminary.",
  'The marker of 2017 is at the southeast corner of the property, at Frankfort and Radford streets. Which part of the present buildings is the 1914 sanatorium, and what the place is used for now, were not checked. Interior not checked.',
  '',
  'Private property of the Franciscans, 2400 Marr Street. Look from the street; the marker is on the corner of Frankfort and Radford streets.',
  [L('Texas Historical Commission: Hendricks-Laws Sanatorium / Roger Bacon Seminary marker','https://atlas.thc.texas.gov/Details/5507018605'),
   L('DigiE: Hendricks-Laws Sanatorium','https://www.digie.org/media/14989'),
   L('El Paso Community College: tuberculosis in El Paso','https://epcc.libguides.com/borderlands/tuber')],
  conf='mixed',brick='?',th=None,thn=None),
]
PIN_NOTES={
 'eastern-oklahoma-tb-sanatorium-talihina-ok':'The geocoded address fell on a road among houses 1.4 km south; the Register form\'s UTM corners put the district at 34.764 to 34.772 N, and the pin was moved onto the red-roofed buildings at the middle of the campus seen there on the aerial, with the pond to the west that the form describes.',
 'western-oklahoma-tb-sanatorium-clinton-ok':'ArcGIS geocoder point address for the veterans home, 1701 South 4th Street; on the aerial it falls on the large present-day home building, with smaller older-looking buildings round it; which are sanatorium buildings is not known, hence area.',
 'anti-tuberculosis-colony-carlsbad-tx':'The marker position on HMdb (marker 95924), as held in the Atlas\'s own marker file; on the aerial it is a turnout off US 87 on the southwest side, with the institution\'s buildings across the highway to the northeast as the marker says.',
 'hendricks-laws-sanatorium-el-paso-tx':'ArcGIS geocoder point address for 2400 Marr Street; OpenStreetMap puts Roger Bacon College 20 m away and the Frankfort and Radford corner is 60 m southeast; on the aerial the pin is on the main building of a walled complex.',
}
