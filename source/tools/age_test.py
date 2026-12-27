#!/usr/bin/env python3
"""The year line: what the Atlas takes by date (tools/agerule.py), and how check.py holds a new place to it.

  python3 tools/age_test.py        (from the workspace)

The owner, December 23, 2026: "we've sort of started to have a little bit of creep with stuff that's kind of a little
late. You've been getting a lot of post-World War II stuff." Asked where the line goes, he chose: a standing building
put up by 1945; anything old is welcome; and four kinds of later place stay all the same (fire towers, covered bridges,
late buildings in an old style, abandoned and vanished places).

What this guards:
- a place is "late" only when it stands and EVERY date it gives is after the line (a rebuilt light on a station of 1784
  is not; a ruin, a trace, a drowned village or a marker is not; a rock or a LiDAR find is not a building at all);
- a fire tower and a covered bridge are let through by what they are, with no word from anybody;
- the sentence check.py prints names the four kinds that stay and the command that records which one a place is.
"""
import os,sys
HERE=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,HERE); sys.dont_write_bytecode=True
import agerule as A
n=bad=0
def ok(what,cond,more=''):
    global n,bad; n+=1
    if not cond: bad+=1; print('FAIL '+what+(('  ['+str(more)[:300]+']') if more!='' else ''))
P=lambda years,st='standing',cat='civic',name='A Made-up Building',**k: dict(dict(id='x',name=name,cat=cat,st=st,years=years,story='',look='',tags=''),**k)

ok('the line is 1945',A.LINE==1945)
ok('the years in a place\'s dates are read, ranges and all',A.years('1949–1950')==[1949,1950] and A.years('about 1905–1954')==[1905,1954] and A.years('1986 rebuild; station from 1784')==[1986,1784] and A.years('19th century')==[] and A.years('')==[] and A.years(None)==[],[A.years('1949–1950'),A.years('19th century')])
ok('a year followed by a comma or a full stop, or written tight against "c.", is still a year',A.years('c. 1835, moved 1978')==[1835,1978] and A.years('c.1835')==[1835] and A.years('Built 1892. Burned 1911.')==[1892,1911] and A.years('1947; 1955')==[1947,1955],[A.years('c. 1835, moved 1978'),A.years('c.1835'),A.years('Built 1892. Burned 1911.')])
ok('a house of about 1835 that was moved in 1978 is not late',not A.late(P('c. 1835, moved 1978',cat='house')))
ok('a count with a comma or a decimal in it is not a year',A.years('1,950 acres')==[] and A.years('2,000 feet of track; 1.1950 miles')==[],[A.years('1,950 acres'),A.years('2,000 feet of track; 1.1950 miles')])
ok('a figure that is not a year is not read as one',A.years('carved over some 7,000 years')==[] and A.years('serial number 399; 1953')==[1953],A.years('carved over some 7,000 years'))

# ---- late: it stands, and every date it gives is after the line ----
ok('a standing building of 1953 is late',A.late(P('1953')))
ok('one of 1946 is late, and one of 1945 is not',A.late(P('1946')) and not A.late(P('1945')))
ok('a building begun before the line and finished after it is not late',not A.late(P('1941–1947')))
ok('a late rebuilding on an old site is not late: one of its dates is old',not A.late(P('1986 rebuild; station from 1784')) and not A.late(P('1956 bridge; monument 1836; statue 1875')))
ok('a place that gives no year is not late',not A.late(P('')) and not A.late(P('19th century')) and not A.late(P('museum')))
ok('what is left of a later place is not late: ruins, traces, gone, drowned, a marker',not any(A.late(P('1962–1980',st=s)) for s in ('ruins','traces','gone','water','marker')))
ok('a rock, a cave or a LiDAR find is not a building, whatever its date',not A.late(P('found 1947',cat='rock')) and not A.late(P('on the 1946 map',cat='lidar')))
ok('a whole district of the 1950s is late like one building',A.late(P('1953–1959',cat='town')))

# ---- what stays by what it is ----
ok('a fire tower stays, by its name',A.stays(P('1958',name='Bramley Mountain fire tower',cat='landmark'))=='fire tower' and A.stays(P('1962',name='Central Fire Tower',cat='landmark'))=='fire tower')
ok('so does a lookout',A.stays(P('1952',name='Aztec Peak Lookout',cat='landmark'))=='fire tower' and A.stays(P('1950',name='First Thought fire lookout cab',cat='landmark'))=='fire tower' and A.stays(P('1961',name='Black Mountain Lookout Tower',cat='landmark'))=='fire tower')
ok('and anything of the kind "tower" (fire towers and lookouts)',A.stays(P('1958',name='Collins Marsh Tower',cat='tower'))=='fire tower')
ok('a hotel on Lookout Mountain is not a fire tower',A.stays(P('1952',name='Lookout Mountain Hotel',cat='hotel'))=='')
ok('a covered bridge stays, by its name',A.stays(P('1966',name='Belknap Covered Bridge',cat='bridge'))=='covered bridge')
ok('or by what its write-up says it is',A.stays(P('1948',name='Pont Lambert',cat='bridge',look='A red covered bridge of one span.'))=='covered bridge' and A.stays(P('1950',name='Pont du Petit-Quatre',cat='bridge',tags='covered'))=='covered bridge')
ok('a steel bridge of 1949 does not',A.stays(P('1949',name='Huntley Bridge',cat='bridge',look='A six-span steel girder bridge.'))=='')
ok('a courthouse of 1949 is not let through by what it is: somebody has to say it is in an old style',A.stays(P('1949',name='Made-up County Courthouse',cat='gov'))=='')

# ---- the sentence for check.py ----
w=A.warning(P('1953',name='Made-up Diner',cat='landmark'))
ok('a late place that is none of those gets a sentence',bool(w))
ok('it says the line and where the rule is','1945' in w and 'rule 8' in w,w)
ok('it names the four kinds that stay',all(x in w for x in ('fire tower','covered bridge','old style','abandoned')),w)
ok('and the command that records which one it is','unchecked.py --ok' in w,w)
ok('and the way for a near miss: written up, and taken off the map in the same batch','off.py take' in w and 'near miss' in w.lower() and 'build_sites.py' in w,w)
ok('it still says that what is far from the Atlas\'s purpose is left out','leave it out' in w,w)
ok('a fire tower, a covered bridge, a ruin and an old building get none',not any(A.warning(p) for p in (P('1958',name='Bramley Mountain fire tower'),P('1966',name='Belknap Covered Bridge',cat='bridge'),P('1962–1980',st='ruins'),P('1892'))))
print('age_test.py: %d checks, %d failed'%(n,bad)); sys.exit(1 if bad else 0)
