# December 11, 2026: Tuberculosis sanatoriums of Maine and Tennessee, a last look at the three eastern states that had none on
# the Atlas after two earlier tries (Delaware still has none: the Emily P. Bissell Hospital building could not be dated or
# described). Sources opened in this session: the Sun Journal (three articles on the Hebron sanatorium); Maine Memory Network
# (administration building postcard); Asylum Projects (Western Maine Sanatorium); the 1965 Maine legislative document LD 563;
# the USGS topographic maps of 1951 (Mars Hill) and 1956 (Poland), which mark both Maine sanatoriums; the Presque Isle Star-Herald
# (observer-me.com) history column by the Presque Isle Historical Society; Wikipedia (Maine State Route 210; Home for Aged
# Masons); the National Register record and form for the Home for Aged Masons (08001086); WPLN (2018) and the Nashville Scene
# (2009) on the Masonic home; ConstructConnect's 2023 bid notice for the R.S. Gass complex.
from data_b import N
from data_ma import W
BATCH={'key':'sanat_east3_qmvb','label':'Tuberculosis sanatoriums, Maine and Tennessee','added':'2026-12-11 12:06'}
def L(t,u): return [t,u]
PLACES=[
# ---- Maine ----
N('western-maine-sanatorium-hebron-me','Western Maine Sanatorium (Maine State Sanatorium), ruins','Hebron','mes','inst','ruins',44.19680,-70.38180,'site','view','drive','','1902–1959',
  "The Maine Sanatorium Association began building a tuberculosis sanatorium on the top of Greenwood Mountain in Hebron in 1902, for its clean dry air, and it opened in 1904 to designs by the Portland architects John Calvin Stevens and John Howard Stevens. The state took it over in 1915 and ran it as the Western Maine Sanatorium, with about 150 beds; the last patient left on June 24, 1959. In 1965 a bill in the Legislature proposed deeding the empty sanatorium to the Town of Hebron; the Sun Journal later wrote that the state owns most of the land.",
  "The Sun Journal describes what is left as a handful of crumbling buildings, foundations overrun with weeds, a rusting water tower and the clearing of the old ball field, on the west side of Greenwood Mountain Road; the former superintendent's house was bought and restored as a private home. Asylum Projects lists the sanatorium as demolished, and the newspaper's account is undated, so what still stands was not checked. On the state's bare-ground map the hillside west of the road shows old drives and building platforms among scrub, and a large old building stands about 150 m north of the pin.",
  "A mountaintop TB sanatorium by John Calvin Stevens, gone back to scrub.",
  "Who owns the grounds now is not settled (the 1965 bill proposed giving them to the town; a later Sun Journal article says the state owns most of the land), and the national protected-areas map (PAD-US) shows the ground at the pin as Town of Hebron land not open to the public. The restored superintendent's house is a private home. Look from Greenwood Mountain Road, a public road along the east side of the site.",
  [L('Sun Journal: the Hebron sanatorium, "mountaintop refuge"','https://www.sunjournal.com/?p=691433'),
   L('Sun Journal: Western Maine Sanatorium history','https://www.sunjournal.com/?p=662712'),
   L('Maine Memory Network: Administration building, Western Maine Sanatorium, about 1940','https://mainememory.net/item/23519'),
   L('Asylum Projects: Western Maine Sanatorium','https://www.asylumprojects.org/index.php/Western_Maine_Sanatorium'),
   L('Maine Legislature: LD 563 (1965), to dispose of the Western Maine Sanatorium','https://lldc.mainelegislature.org/Open/LDs/102/102-LD-0563.pdf')],
  conf='mixed', brick='?', arch='John Calvin Stevens; John Howard Stevens', archw='Asylum Projects: Portland architects John Calvin Stevens and John Howard Stevens were hired to design it'),
N('northern-maine-sanatorium-presque-isle-me','Northern Maine Sanatorium (now apartments)','Presque Isle','men','inst','standing',46.70207,-67.97633,'site','view','drive','','1919–1961',
  "The Northern Maine Sanatorium was established in 1919 and officially opened in October 1920 on the Reach Road, north of Presque Isle along the Aroostook River; seven buildings went up along the road, beginning with the Powers Building for 20 patients and the Wilson Building, later the women's building. A children's building with 50 beds, a nursery, a school and sleeping porches was paid for in 1923. In 1937–38 the loop of road serving it became State Route 210. The sanatorium closed on June 30, 1961 (the Presque Isle Historical Society; Wikipedia gives the 1970s), and its buildings became an apartment complex.",
  "A cluster of large hip-roofed buildings round a loop drive on the north side of Reach Road, the group the 1951 government topographic map shows here; today they are apartments. Which of them are the sanatorium's own buildings, and what they are built of, was not checked. Interior not checked.",
  "Aroostook County's TB sanatorium, now a row of apartment houses on the old Route 210 loop.",
  "Private apartments: look from Reach Road, a public road. Do not walk onto the grounds.",
  [L('Presque Isle Star-Herald (Presque Isle Historical Society): Tuberculosis and the sanatorium','https://rebuild.observer-me.com/?p=266943'),
   W('Maine State Route 210')],
  conf='mixed', brick='?'),
# ---- Tennessee ----
N('home-for-aged-masons-nashville-tn','Home for Aged Masons (Middle Tennessee Tuberculosis Hospital)','Nashville','tn','inst','standing',36.21319,-86.74097,'exact','view','drive','','1913–c. 1990',
  "The Grand Lodge of Tennessee built this home for elderly Masons on its Masonic Widows' and Orphans' Home grounds in Inglewood: Grand Master Charles Comstock laid the cornerstone on November 27, 1913, and the cut-limestone Colonial Revival building by the Nashville architects Asmus and Norton was finished by 1915. In 1941 the property was sold to the state for the Middle Tennessee Tuberculosis Hospital (the Register form); WPLN reports that some Masons opposed the sale and the purchase was not completed as first proposed, and that a new seven-story state TB hospital on the campus was dedicated in 1954. The building later held Department of Health offices and has been empty since about 1990; it was listed in the National Register in 2008. In 2016 the state planned to tear it and the Masonic boys' school down, and city and state politicians persuaded it to wait; in 2023 the schoolhouse was put out to bid for demolition, and no source read says this building has been pulled down.",
  "A three-and-a-half-story building of cut limestone facing north, with a full-height portico of four two-story Doric columns under a pediment with a round vent, a grand stair with iron rails, a Doric entablature round the doors and four pedimented dormers in the hipped roof (the Register form, 2008). The windows were broken and boarded up when the form was written, and in 2018 WPLN described the building as boarded up and in disrepair. The cornerstone is on the northeast corner. It is closed; interior not checked.",
  "A Masonic old people's home of 1913 that became a state TB hospital, empty for thirty years.",
  "State property inside the R.S. Gass state office complex (the Tennessee Department of General Services oversees it, WPLN 2018). The building is vacant and closed. It stands in a bend of R.S. Gass Boulevard, the complex's drive off Hart Lane, and is seen from there; whether the state now allows visitors to stop in the complex was not checked.",
  [W('Home for Aged Masons'),
   L('National Register record: Home for Aged Masons (08001086)','https://npgallery.nps.gov/AssetDetail/NRIS/08001086'),
   L('National Register nomination form: Home for Aged Masons','https://npgallery.nps.gov/GetAsset/1f28647e-ea89-4100-a169-61f99660e00b'),
   L('WPLN (2018): Curious Nashville, the complicated past of a historic tuberculosis hospital','https://wpln.org/post/curious-nashville-the-complicated-past-of-a-historic-tuberculosis-hospital/'),
   L('Nashville Scene (2009): Our city in ruins, the Home for Aged Masons','https://www.nashvillescene.com/news/our-city-in-ruins-the-home-for-aged-masons/article_7c2052db-2a91-5ee3-acbf-164fe3b29a02.html'),
   L('Freemasonry Matters (August 2016): demolition of Inglewood\'s historic Masonic buildings delayed','https://freemasonrymatters.co.uk/demolition-of-inglewoods-historic-masonic-buildings-delayed/'),
   L('ConstructConnect: RS Gass Complex abandoned buildings demolition (2023)','https://projects.constructconnect.com/details/6093478-rs-gass-complex-abandoned-buildings-demolition&find_loc=TN-37216')],
  conf='mixed', brick='no', arch='Asmus and Norton', archw='National Register record and nomination form (08001086); the cornerstone names ASMUS & NORTON ARCHITECTS',
  stone='HOME FOR AGED MASONS / ERECTED A.D. 1913 / ASMUS & NORTON ARCHITECTS / T. H. EVANS & R. R. CLARK SUPERVISORS',
  stonew='Quoted in the National Register nomination form (2008) as the east face of the cornerstone on the northeast corner'),
]
PIN_NOTES={
 'western-maine-sanatorium-hebron-me':"Placed on the cluster of buildings labelled Western Maine Sanatorium on the 1956 USGS Poland sheet, west of Greenwood Mountain Road; the state's spring aerial shows scrub and old drives there and the bare-ground map building platforms, with a large old building about 150 m north.",
 'northern-maine-sanatorium-presque-isle-me':"Placed in the middle of the group of large buildings that the 1951 USGS Mars Hill sheet shows on the north side of Reach Road (the old Route 210 loop); the state aerial shows hip-roofed apartment buildings round a loop drive there.",
 'home-for-aged-masons-nashville-tn':"From the UTM point on the 2008 Register form, moved onto the long hipped roof with dormers in the bend of R.S. Gass Boulevard that the aerial shows south of the tall 1954 hospital block.",
}
