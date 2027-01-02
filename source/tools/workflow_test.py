#!/usr/bin/env python3
"""Checks on GitHub's workflow files (.github/workflows/*.yml), for two faults that left research unmerged or a job red
on December 10, 2026, and a third that left the site unpublished for hours on December 22 (number 3, at the end):

1. A workflow that installs system packages (the test browser's, with apt) must name its runner image. "ubuntu-latest" is
   whatever GitHub is rolling out that week: on some machines of the ubuntu-26.04 image of December 7 the list of Ubuntu's
   own packages was empty (actions/runner-images issue 15501), "playwright install --with-deps" found no font package,
   and a finished pull request (#2034) sat open. Nothing in the pull request was wrong.
2. Asking GitHub to start another workflow ("gh workflow run") must be tried again when GitHub refuses: one HTTP 500 made
   the merge job of #1998 end red AFTER it had merged, and no site build was started for that merge.

   python3 source/tools/workflow_test.py [<the clone>]      (reads files only)"""
import sys,os,re,glob
HERE=os.path.dirname(os.path.abspath(__file__))
REPO=sys.argv[1] if len(sys.argv)>1 else os.path.dirname(os.path.dirname(HERE))
fails=[]
def ok(name,cond,detail=''):
    print(('ok   ' if cond else 'FAIL ')+name+(('  ['+str(detail)+']') if detail!='' else ''))
    if not cond: fails.append(name)
files=sorted(glob.glob(os.path.join(REPO,'.github','workflows','*.yml')))
ok('the workflow files are there',len(files)>=4,[os.path.basename(f) for f in files])
PACKAGES=re.compile(r'playwright install|apt-get|\bapt install')
for f in files:
    name=os.path.basename(f); L=open(f,encoding='utf-8').read().split('\n')
    code=[(i+1,x) for i,x in enumerate(L) if not x.strip().startswith('#')]
    runs=[(i,x.split('runs-on:')[1].strip()) for i,x in code if 'runs-on:' in x]
    ok(name+': every job says where it runs',len(runs)>=1,runs)
    if any(PACKAGES.search(x) for _,x in code):
        loose=[(i,r) for i,r in runs if not re.fullmatch(r'ubuntu-\d\d\.\d\d',r)]
        ok(name+': it installs system packages, so every job names its runner image (ubuntu-24.04, never ubuntu-latest)',not loose,loose)
    for i,x in code:
        if 'gh workflow run' not in x or re.search(r'echo\s+"[^"]*gh workflow run',x): continue      # the words inside a printed message are not the command
        before=' '.join(y for _,y in code if i-4<=_<i)
        again='retry.sh gh workflow run' in x or (re.search(r'\bif gh workflow run\b',x) and re.search(r'for i in 1 2 3',before))
        ok('%s line %d: starting another workflow is tried again when GitHub refuses'%(name,i),bool(again),x.strip()[:90])
# 3. The site build pushes its commit of built files with tools/site_push.sh, which puts it on top of a main that moved while
#    the site was building (tools/site_push_test.py). A bare "git push" in the workflow published nothing whenever a merge
#    landed during the build: on December 22, 2026, with research merging every few minutes, that was every build for hours.
sf=os.path.join(REPO,'.github','workflows','site.yml')
if os.path.exists(sf):
    st='\n'.join(x for x in open(sf,encoding='utf-8').read().split('\n') if not x.strip().startswith('#'))
    ok('site.yml: the built files are pushed by tools/site_push.sh, never by a bare push that gives up when main has moved','bash source/tools/site_push.sh' in st and 'git push origin HEAD:main' not in st)
    ok('site.yml: the site build asks the old maps\' shelves what they hold (ATLAS_SHELVES, tools/topo_shelf.py); a pull request\'s build does not',"ATLAS_SHELVES: '1'" in st and 'ATLAS_SHELVES' not in open(os.path.join(REPO,'.github','workflows','check.yml')).read())
    ok('site.yml: the app is still built, and Pages asked, only when something was published',"steps.publish.outputs.pushed != 'no'" in st and 'pushed=no' in st and 'pushed=yes' in st)
    _x=st.find('source/tools/export_publish.py'); _blk=st[st.rfind('      - name:',0,_x):_x] if _x>=0 else ''
    ok('site.yml: the places\' files go on the "data" release (tools/export_publish.py) after the site is published, in a step that may fail without failing the build, and no pull request\'s check does it',_x>st.find('bash source/tools/site_push.sh')>0 and 'continue-on-error: true' in _blk and 'GH_TOKEN' in _blk and "steps.publish.outputs.pushed != 'no'" in _blk and 'success()' in _blk and not any('export_publish' in open(os.path.join(REPO,'.github','workflows',w),encoding='utf-8').read() for w in ('check.yml','full.yml')),_blk[-300:])
# 4. The check on a pull request builds the site, and three steps of that build ask outside services: drive times, land status and old-map
#    crops. Each has a time budget; the old-map step had none until December 22, 2026, and on a day the Geological Survey's list of maps
#    answered 504 the check on #2556 (78 new places) ran into the job's 30 minutes. A check needs no crops (the site build after the merge
#    cuts them), so check.yml gives that step a short budget, and the three together must fit in half the job's time.
c=open(os.path.join(REPO,'.github','workflows','check.yml'),encoding='utf-8').read()
tm=re.search(r'timeout-minutes:\s*(\d+)',c); tb=re.search(r"ATLAS_TOPO_BUDGET:\s*'?(\d+)'?",c)
ok('check.yml: the build is given a budget for the old-map step, and the asking of all three steps fits in half the check\'s time',
   bool(tm and tb) and int(tb.group(1))>0 and int(tb.group(1))+2*240<=int(tm.group(1))*60/2,'limit %s min, old maps %s s'%(tm and tm.group(1),tb and tb.group(1)))
print('%d FAILED'%len(fails) if fails else 'workflow test passed'); sys.exit(1 if fails else 0)
