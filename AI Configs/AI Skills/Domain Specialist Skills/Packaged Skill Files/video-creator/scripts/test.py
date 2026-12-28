import subprocess as s,json,itertools,sys,pathlib
video=True
path=pathlib.Path(__file__).with_name('check.py')
assert path.exists(), 'missing checker'
if video:
 base=dict(width=320,height=180,frames=24,audio=True)
 variants=[[320,640,1280,1920,3840],[180,360,720,1080,2160],[24,25],[True,False]]
else:
 base=dict(blocked=True,logged=True,alerted=True,normal_allowed=True)
 variants=[[True,False,None,1,'yes']]*2+[[True,False]]*2
for i,v in enumerate(itertools.product(*variants)):
 d=dict(zip(base,v))
 completed=s.run(['python3',str(path)],input=json.dumps(dict(expected=base,observed=d)),text=True,capture_output=True)
 gold=[k for k in base if type(d[k])!=type(base[k]) or d[k]!=base[k]]
 assert json.loads(completed.stdout)==gold and completed.returncode==bool(gold),d
print(i+1,'fixture comparisons passed')
