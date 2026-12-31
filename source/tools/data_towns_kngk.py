# Four New York town centres taken from National Register historic districts, each as one place.
# Facts come from the linked sources. Pins were checked on the aerial.
from data_b import N
from data_ma import W

BATCH={'key':'towns_kngk','label':'New York town centres','added':'2026-12-31 13:58'}

def NPS(n): return ['National Register record','https://npgallery.nps.gov/AssetDetail/NRIS/'+n]
def FORM(g): return ['National Register nomination form','https://npgallery.nps.gov/GetAsset/'+g]

PLACES=[
N('coeymans-landing-hamlet','Coeymans Landing hamlet','Coeymans','albco','town','standing',42.47323,-73.79235,'area','public','walk','','c. 1700–1960s',
  'Barent Coeymans settled here on the west bank of the Hudson in the 1670s, so this is one of the oldest places in New York where people have lived without a break. River trade drove it in the 1800s. Brickmaking began in the mid-1800s, with more than 20 firms over the years, and from the 1880s river ice was cut, stored and shipped to New York City. In 1906 troops were sent in during a brickyard strike, and the settlement was reached at Adamo\'s Tavern.',
  'A tight hamlet on a steep slope above the Hudson, along Main Street (Route 144) with Church and Westerlo Streets climbing the hill. Look for the Levi Blaisdell house of about 1785 at 83 Main Street; the Hotaling Hotel at 81 Main, brick of about 1835 with a wooden wing; the brick Wolfe Store of 1889 at 82 Main, with two oriel windows and its name and date on a terracotta panel; and the two brick Adamo buildings of about 1875 at 2181 and 2185 River Road. The Ariaanje Coeymans House, the Civill Academy and the two old churches on Church Street have their own entries on the Atlas.',
  'A Hudson River landing settled in the 1670s, with brick and ice behind it.',
  'Public streets and sidewalks. The houses and buildings are private: look from the street. Route 144 carries through traffic. Parking was not checked: look for signed public parking.',
  links=[NPS('100001767'),FORM('7a8cd8f8-125c-4c6b-bf0f-d01d70ebc3d5'),W('Coeymans, New York')],
  conf='', brick='some', bcol='red', th=[42.47286,-73.79061], thn='A mapped parking lot by Westerlo Street, about 150 yards east of the crossing. Who may use it was not checked.', stars=3),

N('oneida-downtown-madison-square','Downtown Oneida and Madison Square','Oneida','cny','town','standing',43.09571,-75.65228,'area','public','walk','','1867–1968',
  'Oneida grew after Sands Higinbotham bought land beside a feeder canal to the Erie Canal, and faster after 1839, when Higinbotham persuaded the Utica and Syracuse Railroad to run through. Iron works, a cigar company and a casket company made it known after the Civil War. The canal was filled in around 1925 and the tracks came out in 1966. Fires took several downtown buildings over the years.',
  'Brick blocks of three to five floors, most in Italianate style, round Madison Square where Main and Madison Streets meet. Look for the five-story Devereaux Building at 144 Main Street, with date stones for 1860 (the block that burned in 1889) and 1890; the Crandall-Cree Block of 1889 at 238-240 Main, with a heavy crenellated cornice; the bank of about 1920 with four columns at 150 Main, built after a fire; the engine house of 1867 on Vanderbilt Avenue, the city\'s first fire station; and the old Eagle Hotel of about 1880 at East Railroad Avenue, from the days of the trains. Higinbotham Park is the green beside them.',
  'A canal and railroad downtown of tall brick blocks.',
  'Public streets, sidewalks and the park. Businesses and upper floors are private: look from the street. Hours of shops and offices were not checked.',
  links=[NPS('100002667'),FORM('c8709bec-991c-4ae9-aa96-ea8ed30a8419'),W('Oneida, New York')],
  conf='', brick='yes', bcol='red', th=[43.09460,-75.65028], thn='A mapped parking lot by Main Street, south of Madison Square.', stars=2),

N('geneva-downtown-ny','Downtown Geneva commercial district','Geneva','wny','town','standing',42.86668,-76.98200,'area','public','walk','','1840–1940',
  'Geneva\'s downtown grew along Exchange Street near the shore of Seneca Lake, where goods could move by canal to the Erie Canal and, from 1841, by rail. As many as nine railroads met in the city, and the business district spread uphill along Castle and Seneca Streets. A string of fires in the late 1800s and early 1900s led many buildings to be rebuilt with new roofs and fronts.',
  'Blocks of three to five floors, mostly brick. Look for Smith\'s Opera House of 1894 at 82 Seneca Street, brick and stone in Richardsonian Romanesque style (it has its own entry on the Atlas); City Hall of 1913 at 47 Castle Street, with its clock tower and mansard roof; the Dove Block of 1878 on Exchange Street, Victorian Gothic with its name in the little pediment; the Prouty Building of about 1892 at 20-24 Seneca, Richardsonian Romanesque with arched top windows; the five-story Schnirel building of 1899 at 92 Seneca; and the Guard Building of about 1924, stone with six Corinthian columns.',
  'A lakeside downtown with an 1894 opera house and a clock-towered City Hall.',
  'Public streets and sidewalks. Businesses and upper floors are private: look from the street. The opera house keeps its own hours. Other hours were not checked.',
  links=[NPS('14000225'),FORM('62aea28d-2c99-41f5-a765-1fb08cf46a25')],
  conf='', brick='some', bcol='mixed', th=[42.86671,-76.98090], thn='A mapped parking lot by Franklin Street, a short walk east.', stars=3),

N('elmira-north-main-west-water','North Main and West Water Streets, Elmira','Elmira','wny','town','standing',42.08760,-76.80708,'area','public','walk','','1866–1940',
  'This corner near the Chemung River was Elmira\'s main shopping district from the late 1800s. It was at its height after the Iszard department store moved onto North Main Street in the 1920s and a large hotel and another department store followed. The flood from Hurricane Agnes in 1972 did heavy damage downtown, and shoppers had already begun to leave for the Arnot Mall of 1967.',
  'A small surviving group of brick store blocks, mostly two to four floors, and one eight-story hotel. Look for the former Mark Twain Hotel of about 1929 at North Main and Gray Streets, designed by George Post and Sons, with large urns on its parapet; the Gorton Coy store building of 1929-31 at 100 North Main, with a clock over the door; the Italianate Padgett Block of about 1877 to 1886 at 110-120 North Main, with pointed gables and a cast iron storefront; the former Iszard\'s store of about 1924; and Water Street Place of about 1935, in Art Deco style.',
  'What flood and urban renewal left of Elmira\'s main shopping corner.',
  'Public streets and sidewalks. Businesses and upper floors are private: look from the street. Hours were not checked.',
  links=[NPS('16000015'),FORM('58f74fa5-bad8-4a52-af1f-5b47f784abdd')],
  conf='', brick='some', bcol='mixed', th=[42.08899,-76.80628], thn='Centertown Parking Garage on West Gray Street, as mapped. Fees and hours were not checked.', stars=2),
]

PIN_NOTES={
 'coeymans-landing-hamlet':'Pin is the crossing of Main and Westerlo Streets, checked on the aerial.',
 'oneida-downtown-madison-square':'Pin is Madison Square, the crossing of Main and Madison Streets, checked on the aerial.',
 'geneva-downtown-ny':'Pin is the crossing of Seneca and Exchange Streets, checked on the aerial.',
 'elmira-north-main-west-water':'Pin is the crossing of North Main and West Water Streets, checked on the aerial.',
}
