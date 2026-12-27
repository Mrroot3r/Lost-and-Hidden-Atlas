#!/usr/bin/env python3
# Benton County, Mississippi (Ashland, Hickory Flat, Michigan City), batch ms_npxf, December 27, 2026. Sources: the Mississippi
# Department of Archives and History's historic resources inventory (record pages), the National Register form for the J. W.
# Crawford and Co. General Store, Preservation in Mississippi's pages on the Hickory Flat school, Hill Country History, the
# Historical Marker Database, the Episcopal Church's online map and Wikimedia Commons photographs. Every pin was looked at on
# an aerial picture.
from data_b import N
from data_ma import W

def L(t,u): return [t,u]
def MD(n,t='Mississippi historic resources inventory record'): return L(t,'https://www.apps.mdah.ms.gov/Public/prop.aspx?id=%d&view=facts&y=900'%n)
CRAW=L('National Register form, J. W. Crawford and Co. General Store (PDF, very large)','https://www.apps.mdah.ms.gov/nom/prop/2145913540.pdf')
CAF=L('New Deal in Mississippi: Hickory Flat Cafeteria (Preservation in Mississippi)','https://misspreservation.com/2015/12/08/new-deal-in-mississippi-hickory-flat-cafeteria/')
TEACH=L('New Deal in Mississippi: Teacherage in Hickory Flat (Preservation in Mississippi)','https://misspreservation.com/2015/12/15/new-deal-in-mississippi-teacherage-in-hickory-flat/')

BATCH={'key':'ms_npxf','label':'Mississippi: Benton County','added':'2026-12-27 15:16'}

PLACES=[
N('benton-county-courthouse-ashland','Old Benton County Courthouse','Ashland','ms','gov','standing',34.83292,-89.17571,'exact','open','walk','','1873',
'Benton County was made in 1870 from parts of Tippah and Marshall counties, and Ashland became its county seat. This courthouse on '
'the town square was completed in 1873 to a design by George Wilson Patrick Sr. of Patrick and Price, a firm from Booneville. It was '
'added to in 1948 and 1970. The courts moved out in the early 2000s, and a 2019 marker says the building became the home of the '
'Benton County Historical and Genealogical Society in 2018.',
look='Two stories under an octagonal wooden cupola with a dome, a tall columned porch on the east and west fronts and a balcony over '
'the door. The walls are red brick, plastered in the 1900s and later painted white.',
accn='31 Main Street, on the courthouse square. The square and the outside can be seen at any time. The society\'s museum hours were '
'not found.',
links=[MD(3028),L('Historical marker: Benton County Courthouse','https://www.hmdb.org/m.asp?m=171379'),
       L('Benton County Courthouse (Hill Country History)','https://hillcountryhistory.org/2016/03/04/ashland-benton-county-courthouse-1873/')],
brick='no',bcol='maybe',stars='3',hours='?',
arch='Patrick and Price',archw='Hill Country History: George Wilson Patrick Sr. of the firm Patrick and Price of Booneville; the county marker names George Wilson Patrick'),

N('crawford-general-store-hickory-flat','J. W. Crawford and Co. General Store','Hickory Flat','ms','shop','standing',34.61369,-89.18846,'exact','open','walk','','about 1913',
'A two-story brick store built for J. W. Crawford about 1913, on a corner facing the railroad. Crawford, a lumber dealer and president '
'of the town\'s bank, ran it until the mid-1930s. By local history the next owner, the town\'s embalmer, used the upstairs balcony for '
'his work and hauled caskets up with a winch that is still there. The owners\' account and newspaper stories say the bricks were made '
'on the spot. It was listed on the National Register of Historic Places in June 2025 and was then still a general store.',
look='A flat roof behind a stepped parapet capped with curved tiles, raised brick bands and squares on the front, groups of three '
'windows upstairs and a tin porch roof that wraps the corner. Inside, the Register form describes pressed-tin ceilings, old wooden '
'shelves and a balcony running all round the store.',
accn='1187 Spruce Street at Wolf Street. Privately owned; opening hours were not found. The outside is seen from the street.',
links=[MD(2145913540,'State inventory record and photographs'),CRAW],
brick='yes',bcol='red',stars='3',hours='?'),

N('hickory-flat-nya-cafeteria','Hickory Flat school\'s stone cafeteria','Hickory Flat','ms','school','standing',34.61410,-89.19140,'exact','view','walk','','1939',
'The National Youth Administration, a New Deal agency that gave young people work, built this cafeteria for the Hickory Flat school '
'in 1939 and faced it with irregular pieces of stone. A visit published in 2015 found the school still using it, though no longer as a '
'cafeteria.',
look='A low gabled building in a patchwork of tan and rust-colored stone, with a stone plaque set in the wall and covered walkways '
'beside it, as photographed in 2015.',
accn='On the grounds of the Hickory Flat school, by the railroad. It is a working school: look from the street and do not walk onto '
'the grounds while it is in session.',
links=[MD(32896),CAF],
brick='no',stars='2',builder='National Youth Administration',archw='Preservation in Mississippi: constructed by the National Youth Administration in 1939'),

N('hickory-flat-nya-teacherage','Hickory Flat school\'s stone teacherage','Hickory Flat','ms','house','standing',34.61362,-89.19251,'exact','view','walk','','1939',
'One of two houses for teachers that the National Youth Administration built for the Hickory Flat school in 1939. A visit published '
'in 2015 found this one still in use. The other was gone, perhaps cleared to make room for a newer gym.',
look='A low house faced in irregular tan stone, with a white gable over a porch and a stone date plaque near one corner, where in 2015 '
'the stone face had cracked away from the wooden frame.',
accn='On the west side of the Hickory Flat school grounds. It belongs to a working school: look from the street and do not walk onto '
'the grounds while it is in session.',
links=[MD(32899),TEACH],
brick='no',stars='2',builder='National Youth Administration',archw='Preservation in Mississippi: constructed in 1939 by the National Youth Administration',
stone='NATIONAL YOUTH ADMINISTRATION FOR MISSISSIPPI 1939',stonew='Read from a 2015 photograph of the plaque (Preservation in Mississippi)'),

N('stone-store-wolf-street-hickory-flat','Stone-faced former store on Wolf Street','Hickory Flat','ms','shop','standing',34.61361,-89.18873,'exact','view','walk','','',
'A long, low building faced in irregular stone, across Wolf Street from the Crawford store. The National Register form for that store '
'calls it a former store. No source found says when it was built or what was sold there.',
look='Rough tan stonework, a metal roof and small windows set high along the side, as photographed in 2015 and 2024.',
accn='Wolf Street at Spruce Street, by the railroad. Look from the street.',
links=[CRAW,TEACH],
brick='no',stars='2'),

N('ashland-ripley-avenue-store-row','Old store row on Ripley Avenue','Ashland','ms','shop','standing',34.83357,-89.17580,'exact','view','walk','','',
'The row of small storefronts that faces the courthouse square across Ripley Avenue. No source found dates the separate buildings.',
look='One-story stores side by side, several fronted in brown brick, one with a small shingled hood across its front. A photograph of '
'2018 shows a produce stand on the sidewalk.',
accn='North side of Ripley Avenue (Highway 370), facing the courthouse. Private businesses; seen from the street.',
links=[L('Ashland, 1871 (Hill Country History)','https://hillcountryhistory.org/2016/03/04/hill-country-ashland-1871/')],
brick='some',stars='2'),

N('calvary-episcopal-church-michigan-city','Calvary Episcopal Church','Michigan City','ms','worship','standing',34.98047,-89.24935,'site','open','walk','','1938',
'A small Episcopal church in the village once called Davis Mills. The state\'s inventory of historic buildings dates it to 1938, and '
'the Episcopal Church\'s online map lists a Sunday service at noon on most second and fourth Sundays.',
look='A gabled roof among trees. No photograph of the building was found.',
accn='43 Fort Street, Michigan City. Look from the road; go in at a service.',
links=[MD(3052),L('Calvary Church (Episcopal Asset Map)','https://www.episcopalassetmap.org/dioceses/diocese-mississippi/list/calvary-church')],
brick='?',stars='2',hours='?'),
]

PIN_NOTES={
'benton-county-courthouse-ashland':'The building with the cupola in the middle of the courthouse square, seen on the aerial.',
'crawford-general-store-hickory-flat':'The street address, on the long two-story building at the corner, seen on the aerial.',
'hickory-flat-nya-cafeteria':'The state inventory\'s point, on a small gabled building north of the main school.',
'hickory-flat-nya-teacherage':'The state inventory\'s point, on a house under the trees at the west side of the school grounds.',
'stone-store-wolf-street-hickory-flat':'Placed from the aerial on the long building across the street west of the Crawford store.',
'ashland-ripley-avenue-store-row':'Placed from the aerial on the row of store roofs across Ripley Avenue from the courthouse.',
'calvary-episcopal-church-michigan-city':'The state inventory\'s point, on a gabled roof seen on the aerial; the building was not identified from the ground.',
}
