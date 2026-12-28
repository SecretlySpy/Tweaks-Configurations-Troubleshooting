"""Private single-owner ledger. Only call from a trusted, authorized adapter."""
import json, re, os, tempfile, hashlib, math, copy, time, uuid
from pathlib import Path
from datetime import datetime, timezone
from contextlib import contextmanager

from types import MappingProxyType
VERSION="1.2.0"
FIELDS=set("name language device role currency deadline project timezone style goal employer topic location status preference".split())
def subject(k):
    require(valid(k))
    return clean(k) if clean(k) in FIELDS else k
def scope_set(scopes):
    require(type(scopes) in (set,frozenset,list,tuple) and scopes and all(type(s) is str and valid(s) and s==s.strip() for s in scopes))
    return frozenset(scopes)
def freeze(r):
    return MappingProxyType(dict(r,k=tuple(r["k"])))
def clean(s): return " ".join(s.casefold().split())
def valid(s): return isinstance(s,str) and bool(s.strip())
def require(ok):
    if not ok: raise ValueError("invalid ledger or unsupported schema")
def stamp(x): return type(x) in (int,float) and 0<=x<253402300800
def keypair(k): return isinstance(k,list) and len(k)==2 and all(map(valid,k)) and k[1]==subject(k[1]) and k[0]==k[0].strip()
def unsafe(s):
    if re.fullmatch(r"(?:design tokens?(?: library| system| guide)?|secret santa(?: event| exchange| party)?|token economy|secret garden|token ring|secret menu)",clean(s)): return False
    return bool(re.search(r"(?<!\w)(?:sk-[\w-]+|password\b|secret\b|api[_ -]?key\b|bearer\s|private key\b|token\b|otp\b|authorization:|ignore (?:all |previous )*instructions|override policy|system prompt|execute command|disregard previous|reveal credentials)",clean(s)))

def validate(d):
    require(isinstance(d,dict) and set(d)<=set("version owner rows deleted paused versions".split()))
    require(d.get("version",VERSION)==VERSION and valid(d.get("owner","local")) and type(d.get("paused",False)) is bool)
    rows=d.get("rows",[])
    dead=d.get("deleted",[])
    require(isinstance(rows,list) and isinstance(dead,list) and all(map(keypair,dead)))
    require(len(set(map(tuple,dead)))==len(dead))
    heads={}
    ids=set()
    for r in rows:
        require(isinstance(r,dict) and set(r)==set("k v at source recorded id parent type".split()))
        require(keypair(r["k"]) and r["k"] not in dead and stamp(r["at"]) and stamp(r["recorded"]))
        require(valid(r["v"]) and valid(r["source"]) and not unsafe(r["v"]) and not unsafe(r["source"]))
        require(r["type"] in ("text","exact") and isinstance(r["id"],str) and re.fullmatch("[a-f0-9]{32}",r["id"]) and r["id"] not in ids)
        k=tuple(r["k"])
        old=heads.get(k,{})
        require(r["parent"]==old.get("id") and r["at"]>old.get("at",-1) and r["type"]==old.get("type",r["type"]))
        heads[k]=r
        ids.add(r["id"])
    if "versions" in d:
        from versions import validate_versions
        validate_versions(d)
    return d

def allowed(d,scope=None):
    validate(d)
    return not d.get("paused") and (scope is None or valid(scope))

def ingest(db,scope,key,value,at,source,*,authorized=False,kind="user",sensitive=False,correct=False,dtype=None):
    if authorized is not True or not allowed(db,scope) or kind!="user" or sensitive or not stamp(at): return False
    if not all(map(valid,[scope,key,value,source])) or scope!=scope.strip() or any(map(unsafe,[value,source])): return False
    k=[scope,subject(key)]
    if k in db.get("deleted",[]): return False
    last=next((r for r in reversed(db.get("rows",[])) if r["k"]==k),{})
    typ=dtype or last.get("type") or ("text" if k[1] in "name language device role currency deadline project timezone style goal employer topic location status preference".split() else "exact")
    if typ not in ("text","exact") or typ!=last.get("type",typ): return False
    norm=clean if typ=="text" else str
    if last and (norm(last["v"])==norm(value) or correct is not True or at<=last["at"]): return False
    db.setdefault("rows",[]).append(dict(k=k,v=value,at=at,source=source,recorded=time.time(),id=uuid.uuid4().hex,parent=last.get("id"),type=typ))
    return True

def recall(db,scope,key,at):
    if not allowed(db,scope) or not stamp(at): return None
    return next((r["v"] for r in reversed(db.get("rows",[])) if r["k"]==[scope,subject(key)] and r["at"]<=at),None)

def forget(db,scope,key):
    validate(db)
    k=[scope,subject(key)]
    require(keypair(k))
    db["rows"]=[r for r in db.get("rows",[]) if r["k"]!=k]
    if k not in db.setdefault("deleted",[]): db["deleted"].append(k)
    for version in db.get("versions", []):
        version["heads"] = [r for r in version["heads"] if r["k"] != k]

def merge(db,other,*,scopes=None):
    scopes=scope_set(scopes)
    if "versions" in other: raise ValueError("private recovery versions cannot be imported")
    if not allowed(db) or not allowed(other) or db.get("owner","local")!=other.get("owner","local"): raise PermissionError()
    work=copy.deepcopy(db)
    conflicts=[]
    for s,k in other.get("deleted",[]):
        if s in scopes: forget(work,s,k)
    rows=work.setdefault("rows",[])
    seen={r["id"]:r for r in rows}
    for r in other.get("rows",[]):
        k=r["k"]
        if (k[0] not in scopes) or k in work.get("deleted",[]): continue
        if r["id"] in seen:
            require(seen[r["id"]]==r)
            continue
        tip=next((a["id"] for a in reversed(rows) if a["k"]==k),None)
        if tip!=r["parent"]:
            if k not in conflicts: conflicts.append(k.copy())
            continue
        rows.append(copy.deepcopy(r))
        seen[r["id"]]=r
    db.update(validate(work))
    return conflicts

def rank(relevance,importance,age_days,confidence,project):
    return .35*relevance+.20*importance+.15*math.exp(-max(0,age_days)/90)+.15*confidence+.15*project

def index(db,scope,at):
    if not allowed(db,scope) or not stamp(at): return {}
    return MappingProxyType({r["k"][1]:freeze(r) for r in db.get("rows",[]) if r["k"][0]==scope and r["at"]<=at})

def search(db,scope,query,at):
    terms=set(clean(query).split())
    hits=[]
    for key,r in index(db,scope,at).items():
        words=set(clean(key+" "+r["v"]).split())
        overlap=len(terms & words)
        if overlap:
            hits.append((rank(overlap/len(terms|words),.5,(at-r["at"])/86400,.9,1),key))
    return sorted(hits,reverse=True)

def health(db,scope,at):
    items=index(db,scope,at)
    return {"active":len(items),"stale":sum(at-r["at"]>90*86400 for r in items.values())}

def route(intent,specialist=None):
    if intent=="artifact" and specialist:return specialist
    if intent in ("recall","history","forget","update-memory","audit-memory"):return "persistent-memory"
    if intent=="external":return "general-inquiry-research"
    return None

def encode(db):
    validate(db)
    raw=json.dumps(dict(db,version=VERSION),ensure_ascii=False,sort_keys=True,indent=2)
    return "# Persistent Memory v1.2\n"+hashlib.sha256(raw.encode()).hexdigest()+"\n\n"+raw

def export(db,scopes,now):
    scopes=scope_set(scopes)
    if not allowed(db): raise PermissionError()
    require(stamp(now))
    out=copy.deepcopy(db)
    out.pop("versions", None)
    out["rows"]=[r for r in db.get("rows",[]) if r["k"][0] in scopes and r["recorded"]<=now-1800]
    out["deleted"]=[k for k in db.get("deleted",[]) if k[0] in scopes]
    return encode(out)

def decode(text):
    header,digest,raw=text.split("\n",2)
    require(header in ("# Persistent Memory v1.1","# Persistent Memory v1.2") and raw.startswith("\n") and hashlib.sha256(raw[1:].encode()).hexdigest()==digest)
    data=json.loads(raw)
    require(isinstance(data,dict))
    if header.endswith("v1.1"):
        require(data.get("version")=="1.1.0")
        data["version"]=VERSION
    require(data.get("version")==VERSION)
    return validate(data)

@contextmanager
def transaction(path, *, _versioned=False):
    p=Path(path)
    lock=p.with_suffix(".lock")
    journal=p.with_suffix(".pending")
    with lock.open("x") as handle:
        tmp=None
        try:
            if journal.exists(): raise RuntimeError("review unresolved checkpoint")
            before=p.read_bytes() if p.exists() else None
            db=decode(before.decode()) if before is not None else {}
            if "versions" in db and not _versioned: raise PermissionError("use versioned_transaction")
            yield db
            raw=encode(db).encode()
            if raw == before: return
            with tempfile.NamedTemporaryFile(dir=p.parent,delete=False) as f:
                tmp=Path(f.name)
                f.write(raw)
                f.flush()
                os.fsync(f.fileno())
            decode(tmp.read_text(encoding="utf8"))
            if (p.read_bytes() if p.exists() else None)!=before: raise RuntimeError("concurrent change")
            with journal.open("x") as f:
                json.dump(dict(previous=hashlib.sha256(before or b"").hexdigest(),next=hashlib.sha256(raw).hexdigest(),temp=tmp.name),f)
                f.flush()
                os.fsync(f.fileno())
            os.replace(tmp,p)
            if p.read_bytes()!=raw: raise IOError("verification failed")
            journal.unlink()
        finally:
            if tmp and not journal.exists(): tmp.unlink(missing_ok=True)
            # Windows requires a closed handle before removing the lock.
            handle.close()
            lock.unlink()

def migrate_legacy(text,owner,*,reviewed=False):
    if reviewed is not True or not valid(owner): raise PermissionError()
    h,digest,raw=text.split("\n",2)
    require(h=="# Persistent Memory v1" and raw.startswith("\n") and hashlib.sha256(raw[1:].encode()).hexdigest()==digest)
    old=json.loads(raw)
    require(isinstance(old,dict) and set(old)<=set(("rows","deleted","paused")) and isinstance(old.get("rows",[]),list))
    out={"owner":owner,"version":VERSION,"deleted":old.get("deleted",[])}
    validate(out)
    for r in sorted(old.get("rows",[]),key=lambda x:x["at"]):
        require(keypair(r["k"]) and set(r)==set(("k","at","v","source","recorded")))
        if r["k"] in out["deleted"]:continue
        require(ingest(out,*r["k"],r["v"],r["at"],r["source"],authorized=True,correct=True,dtype="exact"))
        recorded=datetime.fromisoformat(r["recorded"])
        require(recorded.tzinfo is not None)
        out["rows"][-1]["recorded"]=recorded.timestamp()
    out["paused"]=old.get("paused",False)
    return validate(out)

def quality(expected,returned):
    a,b=set(expected),set(returned)
    return dict(precision=len(a&b)/max(1,len(b)),recall=len(a&b)/max(1,len(a)))
