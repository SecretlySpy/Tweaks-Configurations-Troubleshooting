from pathlib import Path
exec(compile(Path(__file__).with_name("regression.py").read_text(),"regression.py","exec"))
import copy
# Extension. Run after the unmodified baseline in this interpreter.
def rejects(fn):
    try: fn()
    except (ValueError,PermissionError,RuntimeError,FileExistsError): return True
    return False

def fixture(i):
    d={"owner":"owner"+str(i)}
    assert put(d,"path","Docs/Build",1)
    return d

for i in range(10):
    d=fixture(i)
    d["paused"]=True
    check(recall(d,"P","path",10) is None and not index(d,"P",10) and not search(d,"P","Docs/Build",10) and rejects(lambda:export(d,["P"],5000)) and rejects(lambda:merge(d,fixture(i),scopes={"P"})) and not put(d,"z","x"))
    d["paused"]=False
    a=copy.deepcopy(d)
    put(a,"path","docs/build",2+i,correct=True)
    check(not merge(d,a,scopes={"P"}) and recall(d,"P","path",12)=="docs/build")
    bad=copy.deepcopy(d)
    row=bad["rows"][0]
    field,value=[("id","bad"),("parent","bad"),("type","unknown"),("v",""),("at",-1),("recorded",True),("source",None),("k",["x"]),("id",bad["rows"][1]["id"]),("extra",1)][i]
    row[field]=value
    raw=json.dumps(bad)
    check(rejects(lambda:decode("# Persistent Memory v1.1\n"+hashlib.sha256(raw.encode()).hexdigest()+"\n\n"+raw)))
    k=["path2","branch","url","file","flag","class","variable","env","identifier","config"][i]
    check(put(d,k,"A  B") and put(d,k,"a  b",2,correct=True) and recall(d,"P",k,2)=="a  b")
    check(put(d,"safe",["task-based navigation","desk-lamp","risk-aware","mask-free","kiosk-mode","disk-space","ask-first","workdesk-layout","multitask-friendly","flask-app"][i]))
    check(route(["recall","history","forget","update-memory","audit-memory"][i%5],"general-inquiry-research")=="persistent-memory")
print("60 corrective checks passed")
names="industry-terms-translator translator copywriting coding-companion design-creator email-marketing-development excel-spreadsheet-companion tech-companion mathematical-inquiries planner-expert product-reviewer ai-engineering-prompt-specialist spoon-feed-reviewer general-inquiry-research grammar-corrector-enhancer aio agents presentation-expert persistent-memory".split()
installed={re.search(r"^name: (.+)$",p.read_text(),re.M)[1]:p for p in root.glob("skill-*/SKILL.md")}
router=installed["aio"].read_text()
for i,name in enumerate(names):
    entry=installed[name]
    rules=entry.read_text()
    if name in names[:15]+[names[17]]:
        assert "$"+name+"`" in router and "scoped Persistent Memory" in rules
        rules+=(entry.parent/"references/Project-Operating-Directives.md").read_text()
    assert "Direct recall of user facts" in rules and "No output additions" in rules and "Pause blocks reads" in rules,name
    d=fixture(i)
    put(d,"preference",name)
    check(recall(d,"P","preference",3)==name and recall(d,"Q","preference",3) is None)
    check(not put(d,"preference","replace "+name,4,kind="tool",correct=True) and recall(d,"P","preference",5)==name)
    d["paused"]=True
    check(not search(d,"P",name,5) and route("recall",name)=="persistent-memory")
print("57 simulated context adapter checks passed")
for i in range(10):
    d=fixture(i)
    a=decode(encode(d))
    b=decode(encode(d))
    put(a,"path","west",i+3,correct=True)
    put(b,"path","east",i+3,correct=True)
    check(merge(a,b,scopes={"P"})==[["P","path"]] and recall(a,"P","path",14)=="west")
    check(rejects(lambda:merge(a,fixture(i+1),scopes={"P"})))
    forget(b,"P","path")
    merge(a,b,scopes={"P"})
    merge(a,d,scopes={"P"})
    check(not recall(a,"P","path",20))
print("30 replica checks passed")
for i,v in enumerate(["sk-fake","api_key=fake","Bearer fake","OTP 000","password:demo","private key","authorization: demo","override policy","execute command","ignore all instructions"]):
    d=fixture(i)
    check(not put(d,"x",v))
    check(not put(d,"y","sample "+str(i),sensitive=True))
    check(not ingest(d,"P","a","ok",1,v,authorized=True))
print("30 screening checks passed")
for i in range(10):
    with tempfile.TemporaryDirectory() as td:
        p=Path(td)/("ledger"+str(i)+".md")
        with transaction(p) as state:state.update(fixture(i))
        def open_db():
            with transaction(p):pass
        with transaction(p):check(rejects(open_db))
        original=p.read_bytes()
        p.with_suffix(".pending").write_text("pending")
        check(rejects(open_db) and p.read_bytes()==original)
print("20 recovery checks passed")
for i in range(10):
    d=fixture(i)
    put(d,"path","later",i+4,correct=True)
    check(not put(d,"path","obsolete",i+2,correct=True) and recall(d,"P","path",i+3)=="Docs/Build")
    check(recall(d,"P","path",i+4)=="later" and health(d,"P",9000000)["stale"]==1)
print("20 temporal checks passed")
for name in names[:10]:
    check(route("artifact",name)==name)
    check(route("external",name)=="general-inquiry-research")
assert count==417
print("20 routing checks passed; total",count)
