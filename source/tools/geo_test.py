#!/usr/bin/env python3
"""geo.py: which state an address is searched in. Reads files only (build/states.json); it asks no service.

   python3 tools/geo_test.py        (from the workspace, after a build)

The state at the end of an address limits the search to that state's box. It was found only as two letters ("Golden, CO"): with the name
spelled out ("Golden, Colorado") geo.py said "no state at the end" and searched the whole world (December 22, 2026)."""
import sys,os
HERE=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,HERE); sys.dont_write_bytecode=True
import geo
fails=[]
def ok(name,cond,extra=''):
    print(('ok   ' if cond else 'FAIL ')+name+(('  ['+str(extra)[:200]+']') if extra!='' else ''))
    if not cond: fails.append(name)
co=geo.box('Golden, CO')
ok('two letters at the end are the state',bool(co) and len(co.split(','))==4,co)
ok('the state spelled out is the same state',geo.box('Golden, Colorado')==co and geo.box('1100 Washington Ave, Golden, colorado 80401')==co,geo.box('Golden, Colorado'))
ok('a name of two or three words too',geo.box('Santa Fe, New Mexico')==geo.box('Santa Fe, NM') and bool(geo.box('Santa Fe, NM')) and geo.box('Georgetown, District of Columbia')==geo.box('Georgetown, DC'),geo.box('Santa Fe, New Mexico'))
ok('a province by name',geo.box('Lunenburg, Nova Scotia')==geo.box('Lunenburg, NS') and bool(geo.box('Lunenburg, NS')),geo.box('Lunenburg, Nova Scotia'))
ok('a town that only sounds like a state is not one: no box',geo.box('Main Street, Springfield') is None and geo.box('Golden') is None)
print('%d FAILED'%len(fails) if fails else 'geo test passed'); sys.exit(1 if fails else 0)
