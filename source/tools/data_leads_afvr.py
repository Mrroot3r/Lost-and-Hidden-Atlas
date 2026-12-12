# Leads settled from the queue (tools/leadq.py), December 12, 2026: the places that stood up.
# Sources read: Wikipedia (wiki_raw.py), National Register records and forms (form.py),
# the Canadian Register of Historic Places (historicplaces.ca).
from data_b import N
from data_ma import W

BATCH={'key':'leads_afvr','label':'Leads: a Sandhills church, Camden in Delaware and a Magdalena store','added':'2026-12-12 09:55'}

def NR(n,label):
    return ['National Register record: '+label,'https://npgallery.nps.gov/AssetDetail/NRIS/'+n]

PLACES=[
N('dry-valley-church-mullen-ne','Dry Valley Church and Cemetery','Mullen','ne','worship','standing',42.26372,-101.08569,'exact','ask','drive','cemeteries','1911',
  'A small country church in the Nebraska Sandhills north of Mullen, built of concrete blocks by E. L. Holland for the Dry Valley Union Congregational Church on land given by Robert Boyer; its cornerstone was laid on June 3, 1911. The congregation left the Congregational denomination in 1924, and afterwards a Methodist church held funerals and some other services there. It stood unused from 1958 until 1986, when a group of local women restored it. Its cemetery holds about 80 graves, and church and cemetery were listed on the National Register in 2007.',
  'A concrete-block church with its burial ground beside it, alone in ranch country. Interior not checked.',
  'A homesteaders\' church of concrete block, restored by the women of the valley.',
  'Out in the Sandhills of Cherry County, north of Mullen; the National Register keeps the address restricted, and the pin is the position given in the Wikipedia article. A county website of 2013, as Wikipedia reports it, said the church held services at Christmas and on Memorial Day and could be visited by appointment; who to ask today was not found. Look from the road unless you have arranged a visit. Ranch roads: no services nearby.',
  [W('Dry Valley Church and Cemetery'),NR('07000660','Dry Valley Church and Cemetery')],
  conf='', th=None, thn=None, brick='no', bcol='none', hours='?',
  arch='E. L. Holland', archw='The National Register record names Holland, E.L. as architect; Wikipedia says the church was built of concrete blocks by E.L. Holland'),

N('camden-historic-district-de','Camden Historic District','Camden','de','town','standing',39.113611,-75.542778,'area','view','walk','','1780s–1890s',
  'Camden grew up around Mifflin\'s Crossroads on land the Quaker Mifflin family held: Daniel Mifflin began selling lots about 1780, and by 1818 the town had over seventy lots and outlots and its own merchants, innkeepers, carriage makers and tanners. It was chiefly a Quaker settlement; Warner Mifflin freed his slaves in 1774, setting a precedent other Delaware Friends followed, and Camden Friends later supported the Underground Railroad. The district along Camden-Wyoming Avenue and Main Street was listed on the National Register in 1974.',
  'Brick and frame houses of about 1780 to 1820 along both main streets, with later Victorian houses among them. The form names the Daniel Mifflin House, a brick house built about 1796; Spruce Acres, a Greek Revival mansion of about 1848; and Whatcoat Methodist Church of 1856. The Camden Friends Meetinghouse is nearby. The descriptions are from the 1974 nomination; which buildings stand today was not checked beyond the aerial.',
  'A Quaker crossroads town of the 1780s, still lined with its first houses.',
  'Public streets: Camden-Wyoming Avenue (Route 10) and Main Street in Camden, Kent County. The houses are private: look from the sidewalk. Street parking.',
  [NR('74000595','Camden Historic District')],
  conf='mixed', th=None, thn=None, brick='some', hours=''),

N('main-street-commercial-building-magdalena-nm','Main Street Commercial Building, Magdalena','Magdalena','nm','civic','standing',34.117698,-107.243485,'site','view','walk','','by 1919',
  'A one-story adobe store on the east side of Main Street between the Bank of Magdalena and the Santa Fe depot, with its front faced in red brick and its sides stuccoed. It first appears on the Sanborn map of 1919. The National Register form of 1982 calls it a good example of the Panel Brick Style used on Magdalena\'s commercial buildings, in a town whose shops were nearly all wood or adobe and were never rebuilt in brick or stone.',
  'A two-bay brick front with projecting piers at the corners and in the middle, segmental arches over the doors and windows, and panels of darker red brick above them under a plain cornice. In 1982 one window had been enlarged and half the building was empty; its use today was not checked. Interior not checked.',
  'An adobe shop dressed up with a red brick front.',
  'On North Main Street in Magdalena, between the old bank and the depot, which is now the village library. Private: look from the street. Street parking.',
  [NR('82003336','Main Street Commercial Building')],
  conf='', th=None, thn=None, brick='yes', bcol='red', hours=''),
]

PIN_NOTES={
 'dry-valley-church-mullen-ne':'The position in the Wikipedia article (the Register keeps the address restricted); on the aerial it falls on a small building inside a fenced plot with trees, the churchyard.',
 'camden-historic-district-de':'The National Register list point for the district; on the aerial it is at the main crossroads of the old town.',
 'main-street-commercial-building-magdalena-nm':'The National Register list point, on the east side of Main Street between the bank and the depot; on the aerial it falls on a small building there, but which roof is this one could not be told, so the pin marks the site.',
}
