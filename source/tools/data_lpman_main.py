# Historic mansions, Maine: the four rows of Wikipedia's list of historic mansions in the United States that the Atlas lacked:
# Reverie Cove, Eegonos and Highseas in Bar Harbor and Oak Hall in Northport. Read from Wikipedia, the National Register records and
# forms, Mainebiz, Portland Monthly and the Oak Hall estate's own page.
from data_b import N
from data_ma import W

def NR(n, t): return ['National Register record: ' + t, 'https://npgallery.nps.gov/AssetDetail/NRIS/' + n]

BATCH={'key':'lpman_main','label':'Historic mansions, Maine','added':'2026-12-22 15:38'}

PLACES=[
N('reverie-cove-bar-harbor','Reverie Cove','Bar Harbor','men','mansion','standing',44.39053,-68.2154,'exact','view','drive','','1895',
  'Fred L. Savage, Bar Harbor\'s own architect, drew this summer "cottage" in 1895 for Dr. John Davies Jones of Washington, a well-known agriculturist whose daughter married an Italian marquis. After Jones died in 1903 it went to Abram Hewitt, a former mayor of New York, and his wife Sarah. It came through the great fire of 1947, which destroyed many of the town\'s mansions.',
  look='A broad shingled house on a dressed granite foundation, two and a half stories on the land side and three and a half to the water. The west front, toward the lane, has a columned porch at each end with a balcony cut into the wall above it, and a three-part arched window with diamond panes between them. The water side stacks balconies and open galleries over a glassed ground floor.',
  hook='One of Bar Harbor\'s first Colonial Revival cottages, with one more story on the sea side.',
  accn='A private home near the end of Harbor Lane, off Eden Street, not open. Look from the lane only and do not use the drive; whether trees hide it in summer was not checked.',
  links=[W('Reverie Cove'),['National Register form','https://npgallery.nps.gov/GetAsset/9d90606b-da6c-4dbb-b743-a9dab052a8a5'],NR('82000743','Reverie Cove')],
  brick='no', bcol='none',
  arch='Fred L. Savage', archw='National Register form: designed by Fred L. Savage'),

N('eegonos-east-of-eden-bar-harbor','Eegonos (East of Eden)','Bar Harbor','men','mansion','standing',44.40387,-68.23246,'exact','ask','drive','','1910',
  'Guy Lowell of Boston built this for Walter and Kate Macy Ladd in 1910. The name is their first house, Sonogee, spelled backward. Sources disagree on what stood here before: Wikipedia says Sonogee burned within two years, a magazine history that a wooden cottage of 1867 was pulled down for it. It came through the fire of 1947, was a French summer school, l\'Ecole Arcadie, from 1954, and in 1975 became a cooperative, which gave it the name East of Eden.',
  look='An H-shaped villa of stuccoed masonry under a red clay tile roof, with copper gutters and an Ionic porch, on lawns running down to Frenchman Bay.',
  hook='The owners\' old house was Sonogee. Read this one backward.',
  accn='Private, at 145 Eden Street (State Route 3), and not open. The National Register form says trees hide the house completely from the street, so there is nothing to see from the road; its open side faces the bay. Do not go down the drive.',
  links=[W('Eegonos'),['National Register form','https://npgallery.nps.gov/GetAsset/872a6add-bb43-402d-aad4-98d206784e4b'],['Portland Monthly: East of Eden','https://www.portlandmonthly.com/portmag/east-of-eden/'],NR('80000223','Eegonos')],
  conf='mixed', brick='no', bcol='none',
  arch='Guy Lowell', archw='National Register form: built in 1910 by the Boston architect Guy Lowell'),

N('highseas-bar-harbor','Highseas','Bar Harbor','men','mansion','standing',44.35568,-68.18376,'exact','ask','drive','','1912',
  'Rudolph Brunnow, a Princeton professor, had Fred Savage build this great brick cottage over the ocean in 1912. In 1924 Eva Van Cortland Hawkes of New York bought it for $25,000; she kept a large staff, lived mostly to herself, and entertained American and British sailors when their ships called during the Second World War. It escaped the fire of 1947. The Jackson Laboratory has had it since 1951, and its summer science students have lived here ever since.',
  look='A long brick house of 10 bays with a wing at each end, on granite: the stone was cut nearby, and the bricks came from Philadelphia and are laid in tapestry patterns. Five chimneys rise round a railed roof deck. The land side has an Ionic porch under a double dormer with a swan\'s-neck pediment, and a row of Ionic columns runs along the ocean side.',
  hook='Summer students live in this oceanfront mansion of patterned Philadelphia brick.',
  accn='Owned by the Jackson Laboratory and used as housing for most of the year; not open to the public. It stands back from Schooner Head Road in woods, and no public view of it was confirmed. Ask the laboratory.',
  links=[W('Highseas'),['National Register form','https://npgallery.nps.gov/GetAsset/d48d9433-d7cc-47cd-af24-e039d13c9041'],['Mainebiz: Highseas repairs','https://mainebiz.biz/article/above-the-high-seas-the-highseas-mansion-of-jackson-lab-will-be-getting-some-tlc/'],NR('78000326','Highseas')],
  brick='?',
  arch='Fred L. Savage', archw='National Register form: designed by Fred Savage of Bar Harbor'),

N('oak-hall-cobe-estate-northport','Oak Hall (Cobe Estate, Hillside Farm)','Northport','mec','mansion','standing',44.37444,-68.96786,'exact','open','drive','','1912–1914',
  'Ira M. Cobe, a Chicago financier whose wife Anne came from Belfast, next door, broke ground for this summer mansion in 1912 and had it furnished by the summer of 1914. Benjamin H. Marshall of the Chicago firm Marshall and Fox designed it, and Warren H. Manning laid out the grounds. It was later a family home for more than forty years, until 1978. Soap opera watchers know the outside as the Crane mansion in Passions.',
  look='A brick Colonial Revival house on a wooded hill above Penobscot Bay with a two-story colonnade on each long side, one with round columns and the other with square ones. Inside are marble, carved wood, a Gothic library and a music room with instruments worked into the trim.',
  hook='A Chicago banker\'s palace in the Maine woods, later the face of a soap opera\'s Crane mansion.',
  accn='A private residence at 459 Bluff Road, open only by appointment and on select days for tours. Arrange it through the estate\'s website first; the house is in woods well back from the road.',
  links=[W('Cobe Estate'),['Oak Hall Estate','https://oakhallestate.org'],NR('83003684','Cobe Estate')],
  brick='?', hours='By appointment, and on select days for tours',
  arch='Marshall and Fox', archw='National Register record: Marshall and Fox; Wikipedia: Benjamin H. Marshall of that firm'),
]

PIN_NOTES={
'reverie-cove-bar-harbor':'Moved 30 m from Wikipedia\'s coordinate to the large house by the water at the end of Harbor Lane on the state aerial; the National Register form\'s map point falls beside it.',
'eegonos-east-of-eden-bar-harbor':'On the H-shaped house with the red tile roof, plain on the state aerial.',
'highseas-bar-harbor':'On the long house with a wing at each end between Schooner Head Road and the rocks on the state aerial, 20 m from Wikipedia\'s coordinate.',
'oak-hall-cobe-estate-northport':'On the large house in the clearing on the state aerial, 65 m from Wikipedia\'s coordinate.',
}
