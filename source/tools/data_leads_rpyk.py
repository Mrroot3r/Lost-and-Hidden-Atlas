# December 12, 2026: leads from the queue (tools/leadq.py), settled by a scheduled leads session. Five places that stood up:
# the Douglas County Courthouse in Superior, Wisconsin; Hawthorne School in Helena, Montana; the Glazier Building (long
# the Ann Arbor Trust Company building) in Ann Arbor; Hollywood, the Burrus House, near Benoit, Mississippi; and Strode's
# Mill in East Bradford Township, Pennsylvania. Every fact is from a page opened for this batch and linked on the place.
from data_b import N
from data_ma import W
def L(t,u): return [t,u]

BATCH={'key':'leads_rpyk','label':'Leads: Superior, Helena, Ann Arbor, Benoit, Strode\'s Mill','added':'2026-12-12 19:52'}

PLACES=[
N('douglas-county-courthouse-superior-wi','Douglas County Courthouse','Superior','wi','civic','standing',46.72111,-92.09694,'site','open','walk','','1918–1919',
  'The county seat of Douglas County, Wisconsin. The law that made the county in 1854 fixed the courthouse site, and attempts to move it were blocked until voters approved a new site in November 1916. The county bought a whole block in the centre of Superior and chose, from 30 entries, the plan of the Superior architect E. S. Radcliffe and J. M. Royer of Urbana, Illinois. The building cost $600,000; the 1981 state survey gives its completion as 1918 in one place and 1919 in another.',
  'A steel-framed building faced with cut Bedford limestone, with a colonnade of Ionic columns across the front and a parapet with griffins and shields. Inside, three floors of offices and courtrooms stand round a light court lined with Italian Pavanazza marble, with balconies, marble stairs, decorative triglyphs on the court\'s frieze, chandeliers, bronze clocks and leaded skylights with stained glass. South of it is the old jail and sheriff\'s house, brick with cut stone trim, gutted and rebuilt inside in 1975 for county offices and joined to the courthouse by a second-storey walkway.',
  '',
  'The working county courthouse at 1313 Belknap Street; the Wisconsin Historical Society\'s record says it is open during normal business hours. The hours are from the county\'s Hours and Holidays page, which also lists the days it is closed. OpenStreetMap shows a parking lot on the Cumming Avenue side; who may use it was not checked. Courthouses screen visitors; follow the staff\'s rules.',
  [W('Douglas County Courthouse (Wisconsin)'),
   L('Wisconsin Historical Society: National Register record','https://wisconsinhistory.org/Records/NationalRegister/NR2305'),
   L('National Register survey form (1981)','https://npgallery.nps.gov/NRHP/GetAsset/NRHP/82000664_text'),
   L('Douglas County: Hours and holidays','https://www.douglascountywi.org/438/Hours-Holidays')],
  conf='mixed',th=[46.72099,-92.09629],thn='Parking lot, Cumming Avenue side (OpenStreetMap)',
  brick='?',hours='Monday to Friday 8 a.m. to 4:30 p.m.; closed on county holidays',
  arch='Royer and Radcliffe',archw='National Register record: "Royer & Radcliff"; the 1981 survey form names E. S. Radcliffe of Superior and J. M. Royer of Urbana, Illinois'),

N('hawthorne-school-helena','Hawthorne School','Helena','mt','civic','standing',46.59133,-112.04499,'exact','view','walk','','1879–2025',
  'A Helena public school at 430 Madison Avenue, shown on the fire insurance maps of 1888 to 1892 as the Fifth Ward School and enlarged in 1892. Helena ended separate schools for white and Black children in 1882, and Hawthorne was integrated then. The 1935 earthquakes shook brick and stone from its walls and shattered its memorial clock; in the rebuilding the whole of the brickwork and the third storey were taken off and the building was stuccoed. It was strengthened against earthquakes in 2006 to 2007, and the school board voted in June 2025 to close it; it closed at the end of the spring 2025 term, and its future was undecided when this was written.',
  'A stuccoed two-storey school, much changed from its first brick form after the 1935 earthquakes. Some windows on the west side were filled in during the 2006 to 2007 work. Interior not checked for visitors.',
  '',
  'A closed school owned by the Helena public schools; see it from Madison Avenue and the neighbouring streets. It is not open to visitors.',
  [L('Helena As She Was: Hawthorne School, 430 Madison Avenue','https://helenahistory.org/Hawthorne_School.htm'),
   L('Montana\'s Historic Landscapes: Another restoration success, along with a worry (2025)','https://montanahistoriclandscape.com/2025/07/20/another-restoration-success-along-with-a-worry-this-time-in-helena/')],
  brick='no'),

N('glazier-building-ann-arbor','Glazier Building (Ann Arbor Trust Company Building)','Ann Arbor','mi','civic','standing',42.28125,-83.74884,'exact','view','walk','','1906–1908',
  'Ann Arbor\'s first tall office building, seven storeys at Main and Huron streets, put up by Frank P. Glazier, a Chelsea stove maker, banker and state treasurer. The library\'s history dates it to 1906; it was finished in 1908, by which time Glazier was bankrupt; it came out that he had built it with state funds, and in 1910 he was convicted of embezzlement. The First National Bank used it until 1929, and the Ann Arbor Trust Company from 1929 into the 1970s, when it carried the trust company\'s name. When that sign came down in the late 1980s, the original name was found carved in stone over the main entrance.',
  'Red brick with fluted limestone columns and garlands and rosettes over the windows, in the Beaux-Arts manner; the elaborate cornice was taken off in the 1960s. The building\'s original name is carved in stone over the main entrance. Interior not checked.',
  '',
  'An office building on the corner of Main and Huron streets downtown; see it from the street. Ann Arbor has public parking lots and garages nearby; the South Ashley Street lot is about 300 m south.',
  [L('Ann Arbor District Library: Glazier Building, 1906 (from Historic Buildings, Ann Arbor, by Marjorie Reade and Susan Wineberg)','https://aadl.org/buildings_hhaa086')],
  th=[42.27866,-83.74955],thn='South Ashley Street parking lot (OpenStreetMap)',
  brick='yes',bcol='red'),

N('hollywood-burrus-house-benoit','Hollywood (Burrus House, the "Baby Doll House")','Benoit','ms','landmark','standing',33.63885,-91.00634,'area','view','drive','','1858–1861',
  'A two-storey Greek Revival plantation house built from 1858 to 1861 for Judge John C. Burrus on Hollywood, his cotton plantation on Egypt Ridge, named for its holly trees and worked by dozens of enslaved people. The family left it in the 1910s (1914 in one source, 1916 in another) and it was let to tenants. Elia Kazan filmed Baby Doll here in 1955 and stabilised the leaning house for it. The Burrus heirs gave it to the Bolivar County Historical Society in 1974; a tornado in 2001 brought down the front columns and gable, and from the later 2000s the family and its foundation restored it, rebuilding the portico from 1930s survey photographs.',
  'A clapboard house with a full-width pediment on fluted columns with plain, heavy mouldings in place of capitals, smaller columns framing the recessed door, and a wide stair hall with a black walnut staircase made from trees cut on the land. It stands alone in farm fields.',
  '',
  'Private; run by The Baby Doll House, LLC as a place to rent for weddings and events, not open for tours. The address is 77 Burrus Road. See it from the road only, and do not go onto the farm or the grounds.',
  [W('Hollywood (Benoit, Mississippi)'),
   L('SAH Archipedia: Burrus House (Hollywood)','https://sah-archipedia.org/node/87072'),
   L('Country Roads: The Baby Doll House','https://countryroadsmagazine.com/travel/further-afield/the-baby-doll-house'),
   L('The Baby Doll House: History','https://thebabydollhouse.com/about')],
  conf='mixed',brick='no'),

N('strodes-mill-east-bradford','Strode\'s Mill','East Bradford Township','pae','industry','standing',39.92887,-75.61738,'exact','view','drive','','1721',
  'A grist mill of 1721, also called Etter\'s Mill, at the crossroads hamlet of Strode\'s Mill south of West Chester. It is a banked, three-and-a-half-storey fieldstone building about thirty by fifty-eight feet, and is now a private home. The hamlet round it, eleven buildings of about 1721 to 1880 including a miller\'s house, a farm, a blacksmith and wheelwright shop and an old boarding school, is a historic district.',
  'The stone mill building from the road, with the other old buildings of the crossroads. Interior private.',
  '',
  'A private house: look from the public roads at the junction of Lenape Road (Pennsylvania 52) and Birmingham Road only. These are busy roads; do not stop in the traffic lanes.',
  [W('Strode\'s Mill'),W('Strode\'s Mill Historic District'),
   L('National Register record','https://npgallery.nps.gov/AssetDetail/NRIS/71000697')],
  brick='no',bcol='none'),
]

PIN_NOTES={
 'douglas-county-courthouse-superior-wi':'The position in the Wikipedia article; on the aerial it falls on a building with a lawn facing Belknap Street, south of a larger block. Which of the two is the courthouse was not settled from the aerial, so the pin marks the site.',
 'hawthorne-school-helena':'The address lookup for 430 Madison Avenue; on the aerial it is on the school building.',
 'glazier-building-ann-arbor':'The address lookup for 100 South Main Street; on the aerial it is on the corner building at Main and Huron.',
 'hollywood-burrus-house-benoit':'The address lookup found only Burrus Road. The pin is on the one house with outbuildings and a loop drive near the National Register point, about 180 m from it, which is likely the Burrus House but was not confirmed from a picture; the pin marks the area.',
 'strodes-mill-east-bradford':'The mill as mapped in OpenStreetMap at 1000 Lenape Road; on the aerial it is on the building at the road junction.',
}
