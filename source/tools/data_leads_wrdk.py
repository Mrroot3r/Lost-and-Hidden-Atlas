# Leads settled from the queue on December 8, 2026: four places that stood up, in Cloudcroft (New Mexico), Brooklyn,
# Madison (Wisconsin) and Denver. Facts come from a National Register form (Bridge A 249), Wikipedia read as raw text,
# Brownstoner, the Forest Service's and Asphalt Green's own pages, and the St. James parish school's history pages.
from data_b import N
from data_ma import W
def NR(n,t): return ['National Register record: '+t,'https://npgallery.nps.gov/AssetDetail/NRIS/'+n]
BATCH={'key':'leads_wrdk','label':'Leads: Cloudcroft, Brooklyn, Madison, Denver','added':'2026-12-08 17:52'}
PLACES=[
N('bridge-a-249-cloudcroft-nm','Bridge A 249','Cloudcroft','nm','rail','standing',32.959555,-105.748777,'site','public','hike','','1899',
  'A short wooden trestle of the Alamogordo and Sacramento Mountains Railroad, the logging line that climbed to Cloudcroft, completed in 1899 and listed on the National Register in 2015. The form describes a 46-foot open-deck trestle on four timber bents, set in a 30-degree curve between the Mexican Canyon Trestle to the north and the collapsed "S" Trestle to the south. It was sold off with the railbed after the line closed; an owner of the 1950s planked it over to drive across and built a house on the railbed north of it, and in 2007 she gave the property to the New Mexico Rails to Trails Association.',
  'The form says much of the original hardware (drift pins, bolts, washers, spacers) survives along with the sills, posts and caps; the later deck planks were taken off and the worst stringers replaced, and there are no plans to put ties or rails back. 340 feet of the old railbed runs on from it to the southwest. A small wooden footbridge of 2014 lets hikers pass beside the trestle rather than over it.',
  'A little 1899 trestle on the Cloud Climbing Railroad, saved by a gift and now on the trail.',
  'The New Mexico Rails to Trails Association has owned the trestle and its railbed since 2007 (National Register form). It stands in a sharp bend in the middle of the Cloud-Climbing Trestle Trail (Trail 5001), which the Lincoln National Forest maintains, running from the Mexican Canyon Trestle south past the "S" Trestle site; the trestle and its railbed are part of the trail, per the National Register form. The Forest Service\'s Trestle Recreation Area at the west end of Cloudcroft, off US 82 at 4 Lost Lodge Road, is a day-use site with access to the trails: its page gives a $5 day-use fee (or a pass), weekday hours 9 a.m. to 3 p.m., closed on federal holidays and for the winter season, with the trails remaining open. Walk beside the trestle on the footbridge; do not climb on it.',
  [NR('15000948','Bridge A 249'),['Forest Service: Trestle Recreation Area','https://fs.usda.gov/r03/lincoln/recreation/trestle-recreation-area'],W('Mexican Canyon Trestle')],
  conf=None,th=[32.95740,-105.74927],thn='Trestle Recreation Area (Trestle Picnic Area Road)',brick='no',bcol='none',
  apart='mexican-canyon-trestle-cloudcroft-nm: a second, smaller trestle about 450 m south on the same railroad, listed on its own'),
N('troop-c-armory-brooklyn','Troop C Armory (Bedford-Union Armory)','Brooklyn (Crown Heights)','nyc','fort','standing',40.66878,-73.95540,'site','view','walk','','1903–1908',
  'A castle-like National Guard armory of brick and stone, built from 1903 for Squadron C, a cavalry unit, and so given room for horses and their gear as well as drill. Brownstoner gives the architects as Pilcher and Tachau, who also designed the Kingsbridge Armory in the Bronx, and calls it the last of the great castellated armories in Brooklyn; Wikipedia says it was built in 1903 and opened in 1908, Brownstoner gives 1903 to 1907. The state proposed it for redevelopment in 2015, and despite local opposition it became housing and a recreation center, the Major R. Owens Health and Wellness Community Center, which opened on October 27, 2021.',
  'The castellated front on Bedford Avenue between Union and President Streets: a Commons photograph (Bedford President armory jeh.jpg) shows red brick walls banded with pale stone and a great arched roof behind. Inside is now a community recreation center run by Asphalt Green; what survives of the old drill hall was not checked.',
  'A cavalry armory built like a castle, now a neighborhood gym and pool.',
  'Seen from Bedford Avenue and the side streets. The community center inside (entrance given as 1561 Bedford Avenue) is run by Asphalt Green on memberships and programmes; its page gives Monday to Friday 6 a.m. to 11 p.m., Saturday and Sunday 7 a.m. to 8 p.m. It is a sports center, not a place to tour the building.',
  [W('Bedford Union Armory'),['Brownstoner: Building of the Day, 1579 Bedford Avenue','https://www.brownstoner.com/architecture/building-of-the-day-1579-bedford-avenue/'],['Asphalt Green: Major R. Owens center','https://www.asphaltgreen.org/location/major-r-owens-health-wellness-community-center/']],
  conf='mixed',brick='yes',bcol='red',arch='Pilcher and Tachau',archw='Brownstoner, Building of the Day: 1579 Bedford Avenue, "Architect: Pilcher and Tachau"'),
N('st-james-catholic-church-madison-wi','St. James Catholic Church','Madison','wi','worship','standing',43.06610,-89.40577,'exact','view','walk','','1905; 1912–1924',
  'A Catholic parish founded in 1905 in the Greenbush neighborhood on lots given by the Ramsay family, who named it for James Ramsay; the cornerstone of a combined church and school went down on October 8, 1905. By 1912 the parish had tripled, and on April 12, 1912 it decided to build a permanent church, at first only its basement. The parish school\'s history says the new church, Romanesque, was completed in 1924, and a first Mass was said in it on June 15, 1924. It is now one of the churches of Good Shepherd Catholic Parish.',
  'The 1924 Romanesque church at 1130 St. James Court, beside the parish school. Interior not checked; a photograph of the new interior in 1924 is on the school\'s history page.',
  'A Greenbush parish that built its church from the basement up, 1912 to 1924.',
  'An active church of Good Shepherd Catholic Parish, seen from St. James Court. The parish\'s own Mass times page could not be read when this was written, so the hours are not given here.',
  [['Historic Madison: St. James Catholic Church','https://www.historicmadison.org/stjamescatholicchurch'],['St. James School: history, part 1','https://stjamesschool.squarespace.com/our-history/st-james-school-history-part-1'],['St. James School: the 1920s and 1930s','https://stjamesschool.squarespace.com/our-history/1920-1930-st-james']],
  conf=None,brick='?',hours='?'),
N('mary-reed-hall-denver','Mary Reed Hall, University of Denver','Denver','co','inst','standing',39.67664,-104.96146,'exact','view','walk','','1932',
  'Built in 1932 as the University of Denver\'s library, replacing its Carnegie library, with money given by Mary Reed, widow of the mining and banking man Verner Reed. Wikipedia says the Denver architect Harry J. Manning designed it in a modified Collegiate Gothic, with a 126-foot central tower that became the university\'s emblem; the cornerstone was laid on February 12, 1932 and the building was first used in January 1933. When Penrose Library opened in 1972 it stopped being the library, and it now holds the offices of the chancellor and the provost.',
  'Red brick, specially made by the Denver Sewer Pipe and Clay Company, with Indiana limestone, per Wikipedia, and the tall central tower. Wikipedia describes Gothic arches and windows, wrought-iron railings, bronze and iron lights and terrazzo stairs inside; it is an office building now, and whether visitors may go in was not checked.',
  'A Gothic library tower that became a university\'s symbol.',
  'On the University of Denver campus, southwest of University Hall; seen from the campus walks. The building holds university offices.',
  [W('Mary Reed Hall')],
  conf=None,brick='yes',bcol='red',arch='Harry J. Manning',archw='Wikipedia, Mary Reed Hall: "Denver local, Harry J. Manning was selected by Reed to be the architect"'),
]
PIN_NOTES={
'bridge-a-249-cloudcroft-nm':'Latitude and longitude given on the National Register form\'s map page; the trestle is under trees on the aerial and the pin is not on mapped federal land. The parking point is the Trestle Recreation Area lot as OpenStreetMap maps it.',
'troop-c-armory-brooklyn':'Address lookup of 1579 Bedford Avenue, on the armory block.',
'st-james-catholic-church-madison-wi':'Address lookup of 1130 St. James Court.',
'mary-reed-hall-denver':'Wikipedia\'s point for the hall.',
}
