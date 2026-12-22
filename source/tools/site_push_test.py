#!/usr/bin/env python3
"""The last step of the site build: pushing the commit of built files to main (tools/site_push.sh, called by
.github/workflows/site.yml).

Until December 22, 2026 a build whose push was refused because main had moved published nothing and left it to "the run
that the newer merge started". That day research merged every few minutes for hours (a list pass, one pull request a
state, beside the hourly jobs); a build takes a quarter of an hour; every build found main moved, and the site and the
app stood still from 15:03 UTC although eight builds ran green. A pull request carries sources only and the build's
commit carries built files only, so the commit goes on top of the newer main as it is: the script now does that, and
gives up, as before, only when the two changed the same file.

   python3 tools/site_push_test.py      (makes its own git repositories in a temporary folder; touches nothing else)"""
import os,sys,subprocess,tempfile,shutil
HERE=os.path.dirname(os.path.abspath(__file__)); SH=os.path.join(HERE,'site_push.sh')
fails=[]
def ok(name,cond,detail=''):
    print(('ok   ' if cond else 'FAIL ')+name+(('  ['+str(detail)[:300]+']') if detail!='' else ''))
    if not cond: fails.append(name)
ENV=dict(os.environ,GIT_AUTHOR_NAME='t',GIT_AUTHOR_EMAIL='nobody',GIT_COMMITTER_NAME='t',GIT_COMMITTER_EMAIL='nobody',GIT_CONFIG_GLOBAL=os.devnull,GIT_CONFIG_SYSTEM=os.devnull)
def git(cwd,*a,check=True):
    r=subprocess.run(['git','-c','init.defaultBranch=main','-c','protocol.file.allow=always']+list(a),cwd=cwd,env=ENV,capture_output=True,text=True)
    if check and r.returncode: raise RuntimeError('git %s: %s'%(' '.join(a),r.stderr[:300]))
    return r.stdout.strip()
def write(d,f,t):
    os.makedirs(os.path.dirname(os.path.join(d,f)),exist_ok=True); open(os.path.join(d,f),'w').write(t)
def scene(T,name):
    """a bare origin with one commit, a shallow clone of it holding a commit of built files (as the build leaves it), and a second clone to move main with"""
    o=os.path.join(T,name+'-origin.git'); a=os.path.join(T,name+'-seed'); b=os.path.join(T,name+'-build'); c=os.path.join(T,name+'-other')
    os.makedirs(o); git(o,'init','-q','--bare','.'); os.makedirs(a); git(a,'init','-q','.'); write(a,'index.html','old site\n'); write(a,'source/tools/data_a.py','A\n')
    git(a,'add','-A'); git(a,'commit','-q','-m','first'); git(a,'push','-q',o,'HEAD:main')
    git(T,'clone','-q','--depth','1','file://'+o,b); git(T,'clone','-q','file://'+o,c)
    write(b,'index.html','new site\n'); write(b,'version.json','{"v":"2"}\n'); git(b,'add','-A'); git(b,'commit','-q','-m','Site build 2 (from abc1234)')
    return o,b,c
def push(b,T):
    r=subprocess.run(['bash',SH],cwd=b,env=dict(ENV,RUNNER_TEMP=T),capture_output=True,text=True); return r.returncode,r.stdout+r.stderr
T=tempfile.mkdtemp(prefix='atlas-sitepush-')
try:
    ok('the script is there',os.path.exists(SH))
    # 1. nothing moved: an ordinary push
    o,b,c=scene(T,'plain'); rc,out=push(b,T)
    ok('main has not moved: the built files are pushed',rc==0 and 'pushed=yes' in out and git(o,'show','main:index.html')=='new site',out)
    # 2. research merged while the site was building: sources only, so the built files go on top of it
    o,b,c=scene(T,'moved'); write(c,'source/tools/data_b.py','B\n'); git(c,'add','-A'); git(c,'commit','-q','-m','a batch of places'); git(c,'push','-q','origin','HEAD:main'); rc,out=push(b,T)
    ok('main moved by a merge of sources: the built files are published on top of it',rc==0 and 'pushed=yes' in out and git(o,'show','main:index.html')=='new site' and git(o,'show','main:source/tools/data_b.py')=='B',out)
    ok('and nothing of the merge is lost or rewritten: its commit is still there, under the build',git(o,'log','--format=%s','main').split('\n')[:3]==['Site build 2 (from abc1234)','a batch of places','first'],git(o,'log','--format=%s','main'))
    # 3. two merges in a row while it built
    o,b,c=scene(T,'twice'); write(c,'source/tools/data_b.py','B\n'); git(c,'add','-A'); git(c,'commit','-q','-m','one'); write(c,'notes/x.md','n\n'); git(c,'add','-A'); git(c,'commit','-q','-m','two'); git(c,'push','-q','origin','HEAD:main'); rc,out=push(b,T)
    ok('two merges while it built: still published',rc==0 and 'pushed=yes' in out and git(o,'log','--format=%s','main').split('\n')[0].startswith('Site build'),out)
    # 4. the newer main changed a file the build also wrote: not ours to settle, so nothing is published and the next run does it
    o,b,c=scene(T,'clash'); write(c,'index.html','somebody else\n'); git(c,'add','-A'); git(c,'commit','-q','-m','clash'); git(c,'push','-q','origin','HEAD:main'); rc,out=push(b,T)
    ok('the same file changed on both sides: nothing is published, the run still ends green, and says so',rc==0 and 'pushed=no' in out and 'pushed=yes' not in out and git(o,'show','main:index.html')=='somebody else',out)
    ok('and the checkout is not left half way through',not os.path.exists(os.path.join(b,'.git','rebase-merge')) and not os.path.exists(os.path.join(b,'.git','rebase-apply')))
    # 6. main moves WHILE the built files are being sent. The push was a fast-forward when it began, so git sends everything, and only when the server
    #    goes to move main does it find main is no longer where the push expected: "remote rejected ... cannot lock ref 'refs/heads/main': is at X but
    #    expected Y". That is main having moved, said a third way, and it is the likely way when sending the built site takes minutes: the first real
    #    run after the script went in (December 22, 2026, site run 2568) met exactly this on its second push, took it for some other failure and ended
    #    red with nothing published. Here the origin's own update hook moves main the first time a push reaches it.
    def racing(o,c,branch='waiting'):
        git(c,'push','-q','origin','HEAD:refs/heads/'+branch)
        h=os.path.join(o,'hooks','update'); os.makedirs(os.path.dirname(h),exist_ok=True)
        open(h,'w').write('#!/bin/sh\nunset GIT_QUARANTINE_PATH\nif [ "$1" = refs/heads/main ] && [ ! -e moved-once ]; then : > moved-once; git update-ref refs/heads/main refs/heads/%s; fi\nexit 0\n'%branch); os.chmod(h,0o755)
    o,b,c=scene(T,'during'); write(c,'source/tools/data_b.py','B\n'); git(c,'add','-A'); git(c,'commit','-q','-m','a batch of places'); racing(o,c); rc,out=push(b,T)
    ok('(the scene is the real one: the first push is turned away with "cannot lock ref")',os.path.exists(os.path.join(o,'moved-once')),out)
    ok('main moved while the built files were being sent: that is main having moved too, and the built files are published on top of it',rc==0 and 'pushed=yes' in out and git(o,'show','main:index.html')=='new site' and git(o,'show','main:source/tools/data_b.py')=='B',out)
    ok('and the merge that landed meanwhile is under the build, whole',git(o,'log','--format=%s','main').split('\n')[:3]==['Site build 2 (from abc1234)','a batch of places','first'],git(o,'log','--format=%s','main'))
    # 7. as it happened: main had moved before the push (turned away at once), and moved again while the second push was being sent
    o,b,c=scene(T,'twice-during'); write(c,'source/tools/data_b.py','B\n'); git(c,'add','-A'); git(c,'commit','-q','-m','one'); git(c,'push','-q','origin','HEAD:main')
    write(c,'notes/x.md','n\n'); git(c,'add','-A'); git(c,'commit','-q','-m','two'); racing(o,c); rc,out=push(b,T)
    ok('moved before the push and again during the next one: still published, with both merges under it',rc==0 and 'pushed=yes' in out and os.path.exists(os.path.join(o,'moved-once')) and git(o,'log','--format=%s','main').split('\n')[:4]==['Site build 2 (from abc1234)','two','one','first'],out+' | '+git(o,'log','--format=%s','main'))
    # 5. a push refused for any other reason is an error, as before
    o,b,c=scene(T,'broken'); git(b,'remote','set-url','origin','file://'+os.path.join(T,'no-such-repository.git')); rc,out=push(b,T)
    ok('a push that fails for another reason ends the run red',rc!=0 and 'pushed=yes' not in out and '::error::' in out,out)
finally:
    shutil.rmtree(T,ignore_errors=True)
print('%d FAILED'%len(fails) if fails else 'site push test passed'); sys.exit(1 if fails else 0)
