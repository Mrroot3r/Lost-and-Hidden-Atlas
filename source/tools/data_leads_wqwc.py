# Leads queue, December 8, 2026: eight places from the leads list, the notes and the video records, each from sources read for it.
from data_b import N
from data_ma import W

BATCH={'key':'leads_wqwc','label':'Leads: a Shrine auditorium, a Pine Barrens store, a WPA gym, Portland\'s first park and more','added':'2026-12-08 12:58'}

def NR(ref,label):
    return ['National Register form: '+label,'https://npgallery.nps.gov/NRHP/GetAsset/NRHP/%s_text'%ref]

def NRREC(ref,label):
    return ['National Register record: '+label,'https://npgallery.nps.gov/AssetDetail/NRIS/%s'%ref]

PLACES=[
N('scottish-rite-center-fort-wayne','Scottish Rite Center (Mizpah Shrine auditorium, now the Robert Goldstine Performing Arts Center)','Fort Wayne','in','civic','standing',41.07810,-85.14536,'site','view','walk','','1924–1925',
  'Built for the Mizpah Shrine to designs by Guy Mahurin, a Fort Wayne architect and a Shriner, as a hall for speakers, plays, banquets and the Shrine Circus. Max Irmscher & Sons began work in April 1924 with about 200 men and it opened on November 18, 1925, at a cost of more than a million dollars. The Shrine lost it in the Depression (1937); the Scottish Rite bought it in 1953, remodelled it in 1958 and added a west wing in 1963. The University of Saint Francis bought it and renamed it the Robert Goldstine Performing Arts Center, and in 2024 the university announced that Chuck and Lisa Surack would take it over and renovate it as a concert hall with the Fort Wayne Philharmonic.',
  look='A large auditorium with a front meant, in the words of the Scottish Rite\'s own history, "to create an atmosphere of the orient"; the university calls its details Moorish. Inside are a ballroom for about 400 and an auditorium of 1,937 seats, seen at performances and events. The 1963 west wing stands beside it.',
  hook='A million-dollar Shrine palace of 1925 that the Shriners lost in the Depression.',
  accn='At 431 West Berry Street, at the corner of Ewing Street. Owned since the 2024 announcement by Chuck and Lisa Surack, who also took the large parking lot north of the hall; the University of Saint Francis music technology program stays in the building. Look from the street; the inside is seen at ticketed shows and events. Hours and what is on were not checked.',
  links=[['History Center (Fort Wayne): Scottish Rite history in Fort Wayne','https://historycenterfw.blogspot.com/search/label/Masons'],
         ['University of Saint Francis: Robert Goldstine Performing Arts Center','https://www.sf.edu/?p=3888'],
         ['University of Saint Francis: downtown plans, 2024','https://www.sf.edu/news/2024/06/downtown-plans/'],
         ['West Central Neighborhood: the architects and buildings','https://www.westcentralneighborhood.org/WCNAArchitects.htm']],
  brick='?',arch='Guy Mahurin',builder='Max Irmscher & Sons',archw='History Center, Fort Wayne (blog, Scottish Rite history): Guy Mahurin designed the structure for the Mizpah Shrine; Max Irmscher & Sons began construction in April 1924'),

N('buzbys-general-store-chatsworth','Buzby\'s General Store','Chatsworth','njs','civic','standing',39.81731,-74.53571,'exact','view','drive','','1865',
  'Benjamin O. Wade built a general store and home in the middle of Chatsworth in 1865 and ran it until Willis Jefferson Buzby bought it in 1897; the Buzby family kept the store for its first century, and it became known as the "Capital of the Pines". John McPhee sat in it for months while writing The Pine Barrens (1968), and has said the store changed the shape of the book. Marilyn Schmidt bought and restored it in 1998; it was listed on the National Register in 2004, and after years on the market it closed. A later forum thread tells of new owners reopening it as Buzby\'s Eatery, and of it being shut again.',
  look='A two-storey frame store at the crossing of Routes 532 and 563 in the middle of the village. The corner door and large shop windows date from about 1921; in the 1998 restoration the roof and siding were redone and a later brick porch was replaced with a wooden one like the porch of the early 1900s (Stockton University\'s Special Collections). Interior not checked.',
  hook='The Pine Barrens store where John McPhee listened to the locals.',
  accn='Privately owned, at 3959 County Road 563 at its crossing with Route 532. Whether it is open now was not confirmed: the last reports read say it closed again. Look from the road; parking not checked.',
  links=[NRREC('04000222','Buzby\'s General Store'),
         ['Stockton University Special Collections: Buzby\'s General Store','https://blogs.stockton.edu/specialselections/?p=129'],
         ['PhillyVoice: a Pine Barrens landmark closing','https://www.phillyvoice.com/a-pine-barrens-landmark-closing-saturday-for-good-after-one-last-sale/'],
         ['NJ Pine Barrens forum: new owners plan to reopen','https://forums.njpinebarrens.com/goto/post?id=184281']],
  conf='mixed',brick='?'),

N('central-methodist-church-spokane','Central United Methodist Church (New Community Church)','Spokane','wa','worship','standing',47.65360,-117.42040,'site','view','walk','','1905–1907',
  'Spokane\'s first Methodist Episcopal society was formed in 1879; after a small first church and a brick one of 1889, the congregation moved to Third Avenue and Howard Street, where this is the third church on the site. Its cornerstone was laid in 1905, the basement was used for services from 1906, and the whole church from May 26, 1907. Sonora Smart Dodd, who began Father\'s Day, heard a Mother\'s Day sermon here in 1909. The Methodists closed in 2017 and New Community Church bought the building; a roof fire in September 2021 was put out before it reached the attic.',
  look='Two square towers face West Third Avenue with a large rose window between them, and a second rose window shows on Howard Street; bands of red brick circle the western pillar and the west tower. Inside, the sanctuary is in the round with the organ pipes over the altar; the original pipe organ and stained glass survive, among them a memorial window for the soldiers of the First World War. Photographs on Wikimedia Commons show pale cream walls with the red bands. One architecture database describes the church as faced in smooth cream-coloured stone, while the 2021 news report calls it a brick building.',
  hook='Where the woman who started Father\'s Day heard the sermon that gave her the idea.',
  accn='An active church (New Community Church) at 518 West Third Avenue, at Howard Street, half a block north of Interstate 90. Service times were not checked. Downtown street parking.',
  links=[['Churches on Sundays: Central United Methodist Church','https://churchesonsundays.blogspot.com/2012/07/518-west-third-street-central-united.html'],
         ['Spokesman-Review: fire at the downtown church, 2021','https://spokesman.com/stories/2021/sep/26/spokane-firefighters-battling-blaze-in-downtown-ch'],
         ['PCAD: 1st Methodist Episcopal Church, Spokane','https://pcad.lib.washington.edu/building/13385']],
  conf='mixed',brick='some',bcol='mixed'),

N('camp-toumey-ccc-cornwall','Camp Toumey (Civilian Conservation Corps camp)','Cornwall','ct','inst','ruins',41.83168,-73.29947,'area','public','walk','','1930s',
  'In the 1930s the Civilian Conservation Corps set up Camp Toumey in Mohawk State Forest, near today\'s forest headquarters. The camp\'s men built miles of the forest roads still in use, planted hundreds of acres of plantations and made recreation areas, fire breaks and "fire holes" for fighting forest fires.',
  look='The state forest\'s own page says remnants of the camp buildings and fireplace chimneys can be found near the forest headquarters. Exactly where was not checked: the pin marks the headquarters, and the Black Spruce Bog trail and boardwalk start close by.',
  hook='Chimneys of a CCC camp in the woods by the forest headquarters.',
  accn='Mohawk State Forest, Connecticut DEEP, 20 Mohawk Mountain Road, off Route 4 between Goshen and Cornwall; telephone (860) 491-3620. Open daily April to November, 8 a.m. to sunset. Buses seating more than 30 are not allowed. The forest is a game preserve where firearms are not allowed.',
  hours='April to November, daily 8 a.m. to sunset',
  links=[['CT DEEP: Mohawk Mountain State Forest, overview and history','https://portal.ct.gov/deep/state-parks/forests/mohawk-mountain-state-forest-state-park/overview'],
         ['CT DEEP: Mohawk State Forest letterboxing (the CCC camp\'s work)','https://portal.ct.gov/deep/forestry/letterboxing/letterboxing-clues-for-mohawk-state-forest'],
         ['CT State Parks: Mohawk State Park/Forest','https://ctparks.com/parks/mohawk-state-parkforest'],
         W('Mohawk State Forest')],
  brick='?'),

N('middle-creek-tributary-bridge','Middle Creek Tributary Bridge','Princeton','ks','landmark','standing',38.49209,-95.37628,'site','view','drive','','1930',
  'A small county road bridge of about 1930 west of Princeton: a corrugated metal arch faced with stone. The 1985 Register form says that building the arch of steel and the spandrel walls of local stone had become the fast and cheap way, and that the result was strong and still fitted its setting. Nobody has found who built it.',
  look='A 24-foot bridge, 25 feet wide between the curbs, with the road 11.5 feet above the water. The steel multiplate arch springs from concrete and stone abutments; stone spandrel walls rise to the crown, capped with a course of upright stones and a stone guard rail with a concrete cap. A dressed keystone sits at the crown of the ring stones, and short stone wing walls flank each approach. Photographs on Wikimedia Commons show it standing, still carrying a paved road over the creek.',
  accn='A Franklin County road bridge (the county owned it in 1985), 5.8 miles west of Princeton. Look from the road; there is no parking area.',
  links=[NR('85001428','Middle Creek Tributary Bridge'),NRREC('85001428','Middle Creek Tributary Bridge')],
  brick='no',bcol='none'),

N('menifee-high-school-gymnasium','Menifee High School Gymnasium','Menifee','ar','civic','standing',35.14720,-92.54687,'site','view','drive','','1938',
  'A fieldstone gymnasium built by the WPA in 1938 for Menifee\'s school for Black students, with principal J. C. McDaniel and the school board behind it and local carpenters working on it. It was among the first three buildings in Arkansas for indoor sports for African Americans, and it held state basketball tournaments, the "Dramatic Tournament" begun in 1941, proms and agricultural shows. It was the only school building to come through the tornado of May 5, 1960, and served as classrooms afterwards. The district gave it to the town in 1989.',
  look='A one-storey gymnasium of uncoursed fieldstone with a side-gabled roof, exposed rafter ends and two porches on fieldstone piers at the ends of the front. Inside are a stage with a classroom at each end, beaded-board walls and bleachers. A concrete-block shower wing of the 1970s is on the north side. A photograph on Wikimedia Commons shows the stone walls with the windows boarded. Interior not checked beyond the 2002 Register form.',
  hook='The WPA gym that outlasted the 1960 tornado.',
  accn='Owned by the town of Menifee, just south of the north-west corner of North Park Street and East Mustang Street. Look from the street; opening times not checked.',
  links=[NR('02000601','Menifee High School Gymnasium'),NRREC('02000601','Menifee High School Gymnasium')],
  brick='no',bcol='none',builder='Works Progress Administration',archw='National Register form (2002): constructed in 1938 by the WPA'),

N('plumerville-school-building','Plumerville School Building','Plumerville','ar','civic','standing',35.15829,-92.63433,'site','view','drive','','1925–1939',
  'Built about 1925 as a Methodist church for Plumerville\'s Black community, it had long served as the Black school when the WPA rebuilt it in 1939, adding a facing of native stone. The Morrilton Democrat reported that "all construction is of native stone". In 1992 it was an educational building of Mt. Carmel Baptist Church.',
  look='A one-storey building with cut-stone veneer walls on a stone foundation under a hipped roof, with two brick chimneys. The west front has a narrow gabled porch on two cut-stone columns, with steps and stoops on both sides and five nine-over-nine windows to each side; the east wall has twelve windows. A later photograph on Wikimedia Commons shows the stone lower walls with white siding above them and the front changed. Interior not checked.',
  accn='On Arnold Street, Plumerville; owned in 1992 by Mt. Carmel Baptist Church. Look from the street.',
  links=[NR('92001193','Plumerville School Building'),NRREC('92001193','Plumerville School Building')],
  brick='?',builder='Works Progress Administration',archw='National Register form (1992): the WPA remodelled the building and added its stone veneer in 1939'),

N('lincoln-park-portland-me','Lincoln Park','Portland','mes','inst','standing',43.65972,-70.25500,'site','public','walk','','1866',
  'Portland\'s first public park, bought by the city after the Great Fire of July 4, 1866 destroyed some 1,800 buildings. It was named Phoenix Square for the city\'s recovery and renamed for Abraham Lincoln in 1867. The plans came from the City Engineer\'s office under Charles R. Goodell; the fence went up by 1868 and a fountain was added in 1871. About a quarter of the park was taken in the late 1960s to widen Franklin Street, and the fence was moved to the new edge.',
  look='The 1868 fence still surrounds it: granite posts with incised panels, ten feet apart on hexagonal granite blocks, with cast iron rails between. The 1871 fountain survives, without its top tier, and paths radiate from it. The park lies between Congress, Pearl, Federal and Franklin streets.',
  hook='The park Portland made out of the ashes of the 1866 fire.',
  accn='A city park between Congress, Pearl, Federal and Franklin streets downtown; open ground with paths. Park hours were not checked. Downtown street parking.',
  links=[W('Lincoln Park (Portland, Maine)'),NR('89001709','Lincoln Park')],
  brick='no',arch='Charles R. Goodell',archw='National Register record 89001709 names the architect: Goodell, Charles'),
]

PIN_NOTES={
 'scottish-rite-center-fort-wayne':'Address point for 431 West Berry Street from the ArcGIS geocoder, checked on the aerial.',
 'buzbys-general-store-chatsworth':'Address point for 3959 Route 563 from the ArcGIS geocoder, moved about 18 m west onto the building at the corner seen on the aerial.',
 'central-methodist-church-spokane':'Address point for 518 West Third Avenue from the ArcGIS geocoder; on the aerial it falls on the corner building at Third and Howard.',
 'camp-toumey-ccc-cornwall':'The pin is the Mohawk State Forest headquarters (address point for 20 Mohawk Mountain Road); the state says the camp\'s remains are near it, and the exact spot was not found.',
 'middle-creek-tributary-bridge':'From the UTM reference on the 1985 Register form, moved about 80 m north onto the road where the wooded creek line meets it on the aerial, beside the Register list point; the bridge itself cannot be seen under the trees.',
 'menifee-high-school-gymnasium':'From the UTM reference on the 2002 Register form, which matches the Register list point. On the aerial it falls on open ground between several buildings; which of them is the gymnasium was not settled.',
 'plumerville-school-building':'From the UTM reference on the 1992 Register form, which matches the Register list point; checked on the aerial.',
 'lincoln-park-portland-me':'Coordinate from the Wikipedia article and the Register list, checked on the aerial.',
}
