# December 10, 2026: leads from the queue (tools/leadq.py), one scheduled session.
# Sources read: National Register records and forms (Culp House 75001709, photographs only; Kent's Hill School
# Historic District 79000149), Wikipedia, HMdb marker pages 13542, 27297, 63375 and 63376, Roots and Recall (Union
# County), the New Jersey Historic Trust page on Fire Station No. 4, a Firehouse.com news story, the Revolutionary
# War New Jersey site, SAH Archipedia's Buildings of Virginia entry and Richmond BizSense.
from data_b import N
from data_ma import W
BATCH={'key':'leads_yryx','label':'Leads: Culp House, Kents Hill School, Andover iron works and others','added':'2026-12-10 10:52'}

def NR(ref,label):
    return [label+' (National Register nomination)','https://npgallery.nps.gov/NRHP/GetAsset/NRHP/%s_text'%ref]
def NRR(ref,label):
    return [label+' (National Register record)','https://npgallery.nps.gov/AssetDetail/NRIS/%s'%ref]
def HM(n,label):
    return ['HMdb: '+label,'https://www.hmdb.org/m.asp?m=%d'%n]

PLACES=[
N('culp-house-union-sc','Culp House (Culp-Beaty Hall)','Union','sc','landmark','standing',34.71961,-81.62187,'exact','view','drive','','c. 1857',
  'A two-storey brick house built about 1857 for Benjamin Dudley Culp, a Union merchant who kept stores on Main Street, and his wife Cornelia Meng Culp, on what was then the edge of the village. Early in 1861 the "Johnson Rifles", soon a company of the 5th South Carolina Infantry, received their silk flag here, and in 1876 Wade Hampton spoke from the porch while campaigning for governor. It passed to the Beaty family through Culp\'s daughter, and was listed on the National Register in 1975.',
  look='A full-width two-tiered portico of five bays with massive fluted Doric columns, large brackets and a pierced balustrade, on a brick house that mixes Georgian and classical details. A county historical society marker of 2006 stands in the median of North Mountain Street in front. Interior not checked.',
  hook='The porch a candidate for governor spoke from in 1876.',
  accn='300 North Mountain Street. Who owns it and how it is used today were not checked: look from the street. Street parking not checked.',
  links=[W('Culp House'),NRR('75001709','Culp House'),HM(13542,'Culp-Beaty Hall'),['Roots and Recall: 300 North Mountain Street','https://www.rootsandrecall.com/union/buildings/300-north-mountain-street/']],
  brick='yes',bcol='red',hours=''),

N('fire-station-4-atlantic-city','Atlantic City Fire Station No. 4 (Engine Company No. 4, Truck Company B)','Atlantic City','njs','civic','standing',39.35519,-74.44442,'exact','view','drive','','',
  'The first fire station in Atlantic City built for motor engines rather than horse-drawn ones, and the most intact of the city\'s stations of the hose-tower type: a masonry building of two or two and a half storeys with a hipped roof, a tower of several storeys for drying hose and several engine bays across the front. Unlike the city\'s plain red-brick neighbourhood stations it was built to be grand, to match the buildings round it. The city had it nominated to the National Register and was given a state grant in 2022 towards its care. When it was built was not found in what was read.',
  look='Red brick with carved stone trim and arched windows, the hose tower, the hipped roofs and the arched engine bays on Atlantic Avenue (a 2026 photograph on Wikimedia Commons). Whether it still houses a working company, and the interior, were not checked.',
  accn='2700 Atlantic Avenue, owned by the City of Atlantic City (it received the state grant). Look from the street. Parking not checked.',
  links=[['New Jersey Historic Trust: Atlantic City Fire Station #4','https://www.nj.gov/dca/njht/funded/sitedetails/Atlantic_City_Fire_Station_4.shtml'],['Firehouse.com: grant to modernize an Atlantic City firehouse (names Fire House No. 4 at 2700 Atlantic Avenue)','https://firehouse.com/stations/news/55308485/15m-grant-awarded-to-modernize-atlantic-city-nj-firehouse']],
  conf='mixed',brick='yes',bcol='red',hours=''),

N('kents-hill-school-district','Kents Hill School Historic District (Bearce Hall and Sampson Hall)','Readfield','mec','inst','standing',44.40456,-70.00204,'site','view','drive','','1858–1932',
  'Founded by Luther Sampson, a Revolutionary soldier who gave 140 acres, a house, barns and stock; it opened in 1824 as the Maine Wesleyan Seminary, one of the earliest seminaries in Maine, kept a working farm where poorer students paid their way, and became the Kents Hill School, a private preparatory school. The district takes in five buildings of 1858 to 1932: Sampson Hall (1858–60), a four-storey brick Italianate block; Bearce Hall (1873), a three-and-a-half-storey brick building with a Mansard roof and a four-storey bell tower, designed by Francis H. Fassett of Portland; the frame Blethen Hall (1883–84) and Ricker Hall (1893–94, also Fassett\'s); and the brick Newton Gymnasium (1932). It was listed on the National Register in 1979.',
  look='Bearce Hall\'s Mansard roof and polygonal belfry over its centre tower, the flat-roofed brick bulk of Sampson Hall at the west end, the Queen Anne headmaster\'s house and the gymnasium\'s Doric portico, along the south side of Route 17 on top of the hill. The school still keeps an orchard (the 1979 form). Interiors not checked.',
  hook='Mansard and bell tower on a hilltop seminary founded in 1824 by a Revolutionary farmer.',
  accn='A working private boarding school (owned by its trustees in 1979, the form). Look from Route 17; visiting the grounds was not checked, and a working school is best left alone in term.',
  links=[W('Kents Hill School'),NRR('79000149','Kent\'s Hill School Historic District')],
  brick='?',hours='',arch='Francis H. Fassett',archw='The National Register record names Francis H. Fassett; the 1979 form says he designed Bearce Hall (1873) and Ricker Hall (1893)'),

N('andover-iron-works-nj','Ironmaster\'s House and the Andover Iron Works site','Andover','njn','industry','standing',40.98933,-74.74283,'site','view','drive','','1760–',
  'William Allen and Joseph Turner began an iron works here in 1760 on land bought from the Penn tract, worked by enslaved people and indentured servants; its iron was prized for steel. Because its owners were loyal to the Crown, the Continental Congress ordered the mines, forges and furnace confiscated on January 15, 1778, and they then made goods for the Continental Army. The ironmaster\'s house, home of the manager John Hackett, stands above the ravine where the works stood. Its age is given two ways: the 1964 borough marker says it was built by Allen and Turner about 1700, while the county marker and the state marker date the works to 1760.',
  look='The ironmaster\'s house behind its 1964 marker on Main Street (U.S. 206), with the Sussex County marker of 2003 and the state\'s Andover Furnace marker, a little south near Lenape Road. None of the markers says that anything of the furnace itself survives. A building on Grist Mill Lane was the works\' grist mill (the Revolutionary War New Jersey site).',
  accn='The house is a private home: look from the sidewalk of Main Street and respect the owners\' privacy. Parking not checked.',
  links=[HM(27297,'The Iron Works at Andover'),HM(63376,'The Iron Master\'s Mansion'),HM(63375,'Andover Furnace'),['Revolutionary War New Jersey: Andover','https://revolutionarywarnewjersey.com/new_jersey_revolutionary_war_sites/towns/andover_nj_revolutionary_war_sites.htm']],
  conf='mixed',brick='?',hours=''),

N('benedictine-school-sheppard-street-richmond','Former Benedictine High School (Cristo Rey Richmond High School)','Richmond','va','civic','standing',37.55785,-77.47606,'exact','view','drive','','1911',
  'Built in 1911 as the school of the Benedictines of St. Benedict\'s parish, to designs by Father Michael McInerney, a Benedictine priest from Belmont Abbey in North Carolina, and renovated in 1986. The boys\' school, later Benedictine College Preparatory, left for Goochland County in 2013, the Diocese of Richmond having owned the building since 2011. Cristo Rey Richmond High School leased it from 2019 and bought it in 2022, planning to rebuild the inside and leave the brick front as it is.',
  look='The red-brick school with its tall bell tower on North Sheppard Street in the Museum District (a photograph on Wikimedia Commons). Interior not checked.',
  accn='304 North Sheppard Street, owned by Cristo Rey Richmond High School, a working school. Look from the street.',
  links=[['SAH Archipedia (Buildings of Virginia): Benedictine High School','https://archipediavm.upress.virginia.edu/buildings/VA-01-RI322'],['Richmond BizSense: Cristo Rey buys the former Benedictine building','https://richmondbizsense.com/2022/07/05/private-high-school-cristo-rey-secures-its-place-in-richmond-with-7m-deal/']],
  brick='yes',bcol='red',hours='',arch='Michael McInerney',archw='SAH Archipedia, Buildings of Virginia: designed by Father Michael McInerney of Belmont Abbey'),
]

PIN_NOTES={
 'culp-house-union-sc':'Address point for 300 North Mountain Street; it agrees with the Register list point, and on the aerial it falls on the building.',
 'fire-station-4-atlantic-city':'Address point for 2700 Atlantic Avenue; it agrees with the Register list point, and on the aerial it falls on the building.',
 'kents-hill-school-district':'OpenStreetMap point for Bearce Hall, in the middle of the district; on the aerial it falls on a large building south of Route 17.',
 'andover-iron-works-nj':'Begun at the 1964 Iron Master\'s Mansion marker\'s position on HMdb, at the road edge, and moved about 20 m west onto the house the aerial shows behind it. The works themselves were in the ravine below and are not pinned.',
 'benedictine-school-sheppard-street-richmond':'Address point for 304 North Sheppard Street; on the aerial it falls on a large red-roofed building.',
}
