"""Private, single-owner memory ledger. Caller verifies source, scope and authorization."""
import json, re, os, tempfile, hashlib, math
from pathlib import Path
from datetime import datetime, timezone
from contextlib import contextmanager

def clean(s):
    return " ".join(s.casefold().split())

def ingest(db,scope,key,value,at,source,*,authorized=False,kind="user",sensitive=False,correct=False):
    if not authorized or db.get("paused") or kind!="user" or sensitive or not source or not scope or not key or not value.strip(): return False
    if re.search(r"password|secret|api[_ -]?key|bearer\s|private key|token\b|otp\b|sk-|ignore (all |previous )*instructions|override policy|system prompt|execute command",value,re.I): return False
    k=[scope,clean(key)]
    if k in db.get("deleted",[]): return False
    rows=db.setdefault("rows",[])
    prior=[r for r in rows if r["k"]==k and r["at"]<=at]
    last=max(prior,key=lambda r:r["at"],default=None)
    if last and (clean(last["v"])==clean(value) or not correct or last["at"]==at): return False
    rows.append(dict(k=k,v=value,at=at,source=source,recorded=datetime.now(timezone.utc).isoformat()))
    return True

def recall(db,scope,key,at):
    return max((r for r in db.get("rows",[]) if r["k"]==[scope,clean(key)] and r["at"]<=at and r["k"] not in db.get("deleted",[])),key=lambda r:r["at"],default={}).get("v")

def forget(db,scope,key):
    k=[scope,clean(key)]
    db["rows"]=[r for r in db.get("rows",[]) if r["k"]!=k]
    if k not in db.setdefault("deleted",[]): db["deleted"].append(k)

def merge(db,other):
    for s,k in other.get("deleted",[]): forget(db,s,k)
    conflicts=[]
    for r in sorted(other.get("rows",[]),key=lambda r:r["at"]):
        s,k=r["k"]
        if [s,k] in db.get("deleted",[]): continue
        if recall(db,s,k,r["at"])==r["v"]: continue
        if not ingest(db,s,k,r["v"],r["at"],r["source"],authorized=True): conflicts.append([s,k])
    return conflicts

def rank(relevance,importance,age_days,confidence,project):
    return .35*relevance+.20*importance+.15*math.exp(-max(0,age_days)/90)+.15*confidence+.15*project

def encode(db):
    raw=json.dumps(db,ensure_ascii=False,sort_keys=True,indent=2)
    return "# Persistent Memory v1\n"+hashlib.sha256(raw.encode()).hexdigest()+"\n\n"+raw

def decode(text):
    header,digest,raw=text.split("\n",2)
    if header!="# Persistent Memory v1" or hashlib.sha256(raw[1:].encode()).hexdigest()!=digest: raise ValueError("invalid ledger")
    return json.loads(raw)

@contextmanager
def transaction(path):
    p=Path(path)
    lock=p.with_suffix(".lock")
    with lock.open("x"):
        try:
            db=decode(p.read_text(encoding="utf8")) if p.exists() else {}
            yield db
            with tempfile.NamedTemporaryFile(mode="w",encoding="utf8",dir=p.parent,delete=False) as f:
                f.write(encode(db))
                f.flush()
                os.fsync(f.fileno())
            os.replace(f.name,p)
            if decode(p.read_text(encoding="utf8"))!=db: raise IOError("verification failed")
        finally:
            lock.unlink()
