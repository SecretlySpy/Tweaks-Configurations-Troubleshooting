"""300 additional deterministic probes. Run with python -B isolation.py .."""
from pathlib import Path
exec(compile(Path(__file__).with_name("expanded.py").read_text(),"expanded.py","exec"))
import random,operator
rng=random.Random(712)
def add(d,s,k,v):
    return ingest(d,s,k,v,1,"fixture",dtype="exact",authorized=True)
def blocked(fn):
    try:fn()
    except (TypeError,AttributeError):return True
    return False
safe=["Design token library","Secret Santa event","Secret Santa","Secret Santa exchange","Secret Santa party","Design tokens","Design token guide","Design token system","token economy","Secret Garden","token ring","secret menu","ask-first","risk-aware","task-based","disk-space","desk-lamp","flask-app","mask-free","kiosk-mode"]
for i,label in enumerate(safe):
    d={}
    s="Birch"+str(i)
    k="ID"+str(i)
    assert add(d,s,k,"Red")
    check(rejects(lambda:export(d,s,2e9)) and rejects(lambda:merge({},d,scopes=s)))
    row=index(d,s,2)[k]
    check(blocked(lambda:operator.setitem(row["k"],0,"Other")) and recall(d,s,k,2)=="Red")
    check(add(d,s,k.lower(),"Green") and recall(d,s,k,2)=="Red" and recall(d,s,k.lower(),2)=="Green")
    check(add(d,s,"topic",label))
print("80 corrections")
for i in range(50):
    s="Job"+str(i)
    d={}
    for scope in (s,s[:-1],s.lower(),s+"a"):add(d,scope,"x",scope)
    a={}
    merge(a,d,scopes=[s])
    out=decode(export(d,{s},2e9))
    check(a["rows"]==out["rows"] and [r["v"] for r in a["rows"]]==[s])
print("50 scope checks")
for i in range(40):
    d=fixture(i)
    before=encode(d)
    view=index(d,"P",3)
    target=view if i%2 else view["path"]
    check(blocked(lambda:operator.setitem(target,str(i),"mutated")) and encode(d)==before)
print("40 mutation checks")
for label in safe:
    check(not unsafe("  "+label.upper()+"  "))
    check(unsafe(label+" token=synthetic"))
print("40 contextual filters")
for i in range(60):
    d={}
    words=["item"+str(x) for x in rng.sample(range(500),6)]
    for key in words:add(d,"Project",key,key)
    q=rng.choice(words)
    before=search(d,"Project",q,2)
    add(d,"Other",q,"other")
    shuffled=decode(encode(d))
    rng.shuffle(shuffled["rows"])
    check(search(shuffled,"Project",q,2)==before and quality([q],[k for score,k in before])==dict(precision=1,recall=1))
print("60 randomized transformations")
for i in range(30):
    d=fixture(i)
    raw=json.dumps(dict(d,version="1.1.0"))
    old="# Persistent Memory v1.1\n"+hashlib.sha256(raw.encode()).hexdigest()+"\n\n"+raw
    new=decode(old)
    check(decode(encode(new))==new and new["rows"]==d["rows"] and rejects(lambda:decode(old[:-i-1])))
assert count==717
print("30 migration and recovery checks. Total",count)
