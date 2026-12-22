# Nevada county courthouses the Atlas did not have: Minden, Elko, Austin, Pioche and Ely. Read from the National Register forms and records,
# Wikipedia, SAH Archipedia and the pages named at each place.
from data_b import N
from data_ma import W

def NR(n, t): return ['National Register record: ' + t, 'https://npgallery.nps.gov/AssetDetail/NRIS/' + n]
def NF(u): return ['National Register form', 'https://npgallery.nps.gov/GetAsset/' + u]

BATCH={'key':'court_nv','label':'County courthouses, Nevada','added':'2026-12-22 18:16'}

PLACES=[
N('douglas-county-courthouse-minden','Douglas County Courthouse','Minden','nv','gov','standing',38.95517,-119.76816,'exact','view','drive','','1915–1916',
  'Genoa, the oldest settlement in Nevada, had been the county seat since 1861. Minden, a newly laid out town, took the seat from it on January 1, 1916, and this courthouse was dedicated the same day. Frederick DeLongchamps designed it, by one account for a $700 fee shared with George O\'Brien, and Friedhoff and Hoeffel built it for $25,000.',
  look='A long, low, one-story front of beige brick, seven windows wide, with a recessed porch of Doric columns up a flight of concrete steps and brick pilasters on each side. It faces straight down Esmeralda Avenue. The windows date from 1979 and the wing on the south side from 1964. Interior not checked.',
  hook='Dedicated on the very day the town took the county seat.',
  accn='County offices at 1616 Eighth Street, at the end of Esmeralda Avenue; the grounds are public. Visiting hours were not checked.',
  links=[W('Douglas County Courthouse (Nevada)'), NF('e0087441-5164-4092-8398-e8b219e61ade'), NR('86002266','Douglas County Courthouse')],
  conf='', brick='no', bcol='buff', arch='Frederick J. DeLongchamps', builder='Friedhoff and Hoeffel', archw='National Register form'),

N('elko-county-courthouse-elko','Elko County Courthouse','Elko','nv','gov','standing',40.83339,-115.76285,'exact','view','drive','','1911',
  'Elko was a railroad town that lived on shipping cattle, and after 1900 its leaders wanted a courthouse to look prosperous. The Greek Revival one of 1869 was pulled down in 1910 and this took its place in 1911, designed by William H. Weeks and built by the Sellman Brothers of Fallon for about $150,000. In the old building, on a July night in 1870, a burning chandelier fell into a crowd.',
  look='Two stories and nine windows wide, with a low dome, a tall columned porch under a pediment and a fancy railing along the roof. The corner blocks and window frames are terra cotta. The walls are yellow brick that had been painted over; the National Register form of 1992 says the county meant to strip the paint. The courtroom is upstairs, off a central stair.',
  hook='Terra cotta and a dome, paid for by cattle.',
  accn='The county courthouse, at 571 Idaho Street; the grounds are public. Visiting hours were not checked.',
  links=[W('Elko County Courthouse'), NF('44f06d07-21ab-4e79-b79a-00edfcc79618'), NR('92001259','Elko County Courthouse')],
  conf='', brick='no', arch='William H. Weeks', builder='Sellman Brothers', archw='National Register form'),

N('lander-county-courthouse-austin','Lander County Courthouse','Austin','nv','gov','standing',39.49192,-117.07066,'exact','view','drive','','1871–1872',
  'Austin built this in 1871 while its rival Eureka accused it of trying to nail down the county seat. The cornerstone was set on September 9, the brick was up by November 8, and on January 17, 1872 it was lit up and thrown open with a party. William Coalley, the brick and stone contractor, fell from the walls in September and died. The county seat went to Battle Mountain in 1979, but county offices stayed.',
  look='A plain two-story brick front with a gable, an iron balcony with Gothic arches and a round vent that the paper of 1871 called a wheel of justice, or of fortune. Modern gilded letters give the date as 1869, two years before it was built. By the National Register form the four jail cells survive on the ground floor, with iron doors, and the courtroom upstairs has its wood stove. The boulder on the lawn is full of holes from Fourth of July miners\' drilling contests.',
  hook='The gold letters on the front have the wrong year.',
  accn='County branch offices at 122 Main Street, which is U.S. 50; seen from the street. Visiting hours were not checked.',
  links=[W('Lander County Courthouse'), NF('ebc0fa2f-d694-4633-926c-582d1d0d46af'), NR('03000750','Lander County Courthouse')],
  conf='', brick='?', arch='Daniel P. Bell', builder='Bliss & Mahony; William Coalley', archw='National Register form'),

N('lincoln-county-courthouse-pioche','1938 Lincoln County Courthouse','Pioche','nv','gov','standing',37.93705,-114.45095,'exact','view','drive','','1938–1939',
  'Pioche had made itself a joke with its first courthouse, the "Million Dollar Courthouse" of the 1870s, whose debt ran on for more than sixty years. An architect condemned that one in 1936. The last payment on it was made in 1938, the same year work began on this plain replacement by A. Lacy Worswick of Las Vegas. The county capped the cost at $60,000, got a federal grant for nearly half, and L. F. Dow built it for $49,347.',
  look='White-painted concrete, two stories in the middle and one at the ends, with a gray band of three grooves round it. The county\'s name is cast in raised letters above the upper windows, and a zigzag panel over the door holds the date 1938. The safes and jail cells inside came from the old courthouse.',
  hook='Built cheap on purpose, the year the old one was finally paid off.',
  accn='The county courthouse, at 1 Main Street on the north side of town; the grounds are public. Visiting hours were not checked. The older courthouse is a separate stop, about a third of a mile south.',
  links=[W('1938 Lincoln County Courthouse'), NF('e0a708ae-7180-472b-975f-44c47943cc06'), NR('02000820','1938 Lincoln County Courthouse')],
  conf='', brick='no', bcol='none', arch='A. Lacy Worswick', builder='L. F. Dow', archw='National Register form'),

N('white-pine-county-courthouse-ely','White Pine County Courthouse','Ely','nv','gov','standing',39.24764,-114.88897,'exact','view','drive','','1908–1909',
  'The county\'s first courthouse was in Hamilton, a silver camp that is now a ghost town, and it burned in 1885. The seat moved to Ely two years later. When copper money came in, the county put up this one in 1908 and 1909 for $49,688, by the architect George T. Beardslee. The courts moved to a new justice center in 2021 and some county offices use the old building.',
  look='A heavy two-story block of rough-cut stone on a rise at the head of a park, with a pediment over the entrance, a porch carrying a balcony, and a small cupola with a copper dome. A two-story jail of 1925 is on the back. By the National Register form much of the original woodwork and paneling is still inside.',
  hook='Silver built the first one and copper built this one.',
  accn='County offices on Campton Street, above the park; the grounds are public. Visiting hours were not checked.',
  links=[W('White Pine County Courthouse'), NF('8f89e8df-92f4-4e3c-9623-5a634fee483b'), ['SAH Archipedia (Buildings of Nevada)','https://archipediavm.upress.virginia.edu/buildings/NV-01-CE23'], ['All Around Nevada','https://allaroundnevada.com/?p=8475']],
  conf='', brick='no', bcol='none', arch='George T. Beardslee', builder='R. E. Dodson and G. W. Weller', archw='National Register form'),
]

PIN_NOTES={
 'douglas-county-courthouse-minden':'OpenStreetMap building at 1616 Eighth Street; the aerial shows the building closing the end of Esmeralda Avenue.',
 'elko-county-courthouse-elko':'OpenStreetMap courthouse building at 571 Idaho Street, checked on the aerial.',
 'lander-county-courthouse-austin':'OpenStreetMap building on the southwest side of Main Street at the listed address, checked on the aerial.',
 'lincoln-county-courthouse-pioche':'OpenStreetMap courthouse building on the north side of Pioche, checked on the aerial.',
 'white-pine-county-courthouse-ely':'OpenStreetMap courthouse building on Campton Street, checked on the aerial.',
}
