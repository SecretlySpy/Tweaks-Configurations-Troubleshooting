"""Owner-bound, scope-limited rollback snapshots. Trusted adapter API.
No automatic provider writes, scheduling, or external file access.
"""
import copy
import hashlib
import json
import re
import time
import uuid
from contextlib import contextmanager
from pathlib import Path

import memory

TTL = 180 * 86400

def _now(now):
    now = time.time() if now is None else now
    memory.require(memory.stamp(now))
    return now

def _digest(value):
    return hashlib.sha256(json.dumps(value, sort_keys=True, ensure_ascii=False,
                                     separators=(",", ":")).encode()).hexdigest()

def _heads(db, scope):
    heads = {}
    for row in db.get("rows", []):
        if row["k"][0] == scope:
            heads[row["k"][1]] = dict(copy.deepcopy(row), parent=None)
    return [heads[key] for key in sorted(heads)]

def _state(db, scope):
    return {"rows": [r for r in db.get("rows", []) if r["k"][0] == scope],
            "deleted": sorted(k for k in db.get("deleted", []) if k[0] == scope)}

def validate_versions(db):
    versions = db["versions"]
    memory.require(type(versions) is list and memory.valid(db.get("owner")))
    ids = set()
    for version in versions:
        memory.require(type(version) is dict and set(version) == {"id", "scope", "created", "heads"})
        ident, scope, at, heads = (version[k] for k in ("id", "scope", "created", "heads"))
        memory.require(type(ident) is str and re.fullmatch("[0-9a-f]{32}", ident)
                       and ident not in ids and memory.valid(scope) and scope == scope.strip()
                       and memory.stamp(at) and type(heads) is list)
        ids.add(ident)
        memory.validate({"owner": db["owner"], "rows": heads})
        memory.require(all(r["k"][0] == scope and r["k"] not in db.get("deleted", [])
                           and r["parent"] is None for r in heads))
    return versions

def _owner(db, owner, scope=None, *, paused=False):
    memory.validate(db)
    if not memory.valid(owner) or db.get("owner") != owner or (db.get("paused") and not paused):
        raise PermissionError("owner mismatch or paused")
    if scope is not None:
        memory.scope_set({scope})

def _prune(db, scopes, now):
    versions = db.setdefault("versions", [])
    if any(v["scope"] in scopes and v["created"] > now for v in versions):
        raise ValueError("clock before checkpoint; verify UTC")
    db["versions"] = [v for v in versions if v["scope"] not in scopes or now-v["created"] < TTL]

@contextmanager
def versioned_transaction(path, *, owner, scopes, now=None):
    """Use for every write on a version-enabled owner ledger.
    Caller verifies actual identity, storage permissions, scopes and consent.
    now is trusted UTC; inject only for tests or a verified clock.
    """
    now = _now(now)
    scopes = memory.scope_set(scopes)
    if not memory.valid(owner):
        raise PermissionError("explicit owner required")
    with memory.transaction(path, _versioned=True) as db:
        if not db and not Path(path).exists():
            db["owner"] = owner
        _owner(db, owner, paused=True)
        _prune(db, scopes, now)
        before = copy.deepcopy(db)
        yield db
        _owner(db, owner, paused=True)
        all_scopes = {r["k"][0] for d in (db, before) for r in d.get("rows", [])}
        all_scopes |= {k[0] for d in (db, before) for k in d.get("deleted", [])}
        changed = {s for s in all_scopes if _state(db, s) != _state(before, s)}
        if not changed <= scopes:
            raise PermissionError("change outside authorized scopes")
        dead = db.get("deleted", [])
        if any(k not in dead for k in before.get("deleted", [])):
            raise PermissionError("cannot undo erasure")
        # Only the wrapper may manage the journal. Erasure strips affected rows.
        expected = copy.deepcopy(before["versions"])
        for ver in expected:
            ver["heads"] = [r for r in ver["heads"] if r["k"] not in dead]
        if db["versions"] != expected:
            raise PermissionError("manual history mutation")
        if before.get("paused"):
            for scope in changed:
                retained = [r for r in _state(before, scope)["rows"] if r["k"] not in dead]
                if retained != _state(db, scope)["rows"]:
                    raise PermissionError("paused; only erasure or resume")
        for scope in sorted(changed):
            old = [r for r in _heads(before, scope) if r["k"] not in dead]
            # Do not persist a checkpoint solely for erasure.
            if _heads(db, scope) != old:
                db["versions"].append({"id": uuid.uuid4().hex, "scope": scope,
                                       "created": now, "heads": old})
        memory.validate(db)

def list_versions(db, owner, scope, now=None):
    now = _now(now)
    _owner(db, owner, scope)
    return [{"id": v["id"], "created": v["created"], "expires": v["created"]+TTL}
            for v in reversed(db.get("versions", []))
            if v["scope"] == scope and 0 <= now-v["created"] < TTL]

def _chosen(db, owner, scope, ident, now):
    if not any(v["id"] == ident for v in list_versions(db, owner, scope, now)):
        raise ValueError("missing, expired or inaccessible version")
    return next(v for v in db["versions"] if v["id"] == ident)

def preview_restore(db, owner, scope, ident, now=None):
    now = _now(now)
    v = _chosen(db, owner, scope, ident, now)
    old = {r["k"][1]: r["v"] for r in v["heads"]}
    new = {r["k"][1]: r["v"] for r in _heads(db, scope)}
    keys = sorted(k for k in old.keys() | new.keys() if old.get(k) != new.get(k))
    return {"id": ident, "scope": scope, "changed_keys": keys,
            "base": _digest([_state(db, scope), v])}

def restore(db, owner, scope, ident, base, now=None, *, approved=False):
    """Restore as a NEW correction. Invoke within versioned_transaction."""
    if approved is not True:
        raise PermissionError("explicit restore approval required")
    now = _now(now)
    plan = preview_restore(db, owner, scope, ident, now)
    if plan["base"] != base:
        raise ValueError("stale preview")
    snap = _chosen(db, owner, scope, ident, now)
    before = {r["k"][1]: r for r in snap["heads"]}
    work = copy.deepcopy(db)
    current = {r["k"][1]: r for r in _heads(work, scope)}
    for key in plan["changed_keys"]:
        if key not in before:
            memory.forget(work, scope, key)
        else:
            row = before[key]
            if key in current and current[key]["at"] >= now:
                raise ValueError("restore requires a later effective UTC time")
            if not memory.ingest(work, scope, key, row["v"], now,
                                 "restore-"+ident, authorized=True, correct=True,
                                 dtype=row["type"]):
                raise ValueError("restore rejected; review erasure, type or normalized equality")
    db.update(memory.validate(work))

def read_versions(path, *, owner, scope, now=None):
    """Read authorized recovery metadata and atomically purge expired versions."""
    if not Path(path).is_file():
        raise FileNotFoundError(path)
    now = _now(now)
    with versioned_transaction(path, owner=owner, scopes={scope}, now=now) as db:
        return list_versions(db, owner, scope, now)

def cleanup(path, *, owner, scopes, now=None):
    """Run from an authorized maintenance job or on access. No scheduler installed."""
    if not Path(path).is_file():
        raise FileNotFoundError(path)
    with versioned_transaction(path, owner=owner, scopes=scopes, now=now):
        pass

if __name__ == "__main__":
    import argparse
    parser = argparse.ArgumentParser(description="Purge expired private recovery versions. Run only through an authorized owner adapter.")
    parser.add_argument("--cleanup", required=True, type=Path, help="owner-bound private ledger path")
    parser.add_argument("--owner", required=True, help="verified opaque owner ID")
    parser.add_argument("--scope", required=True, action="append", help="verified exact scope; repeat as needed")
    args = parser.parse_args()
    cleanup(args.cleanup, owner=args.owner, scopes=set(args.scope))
    print("Authorized scope cleanup completed; no snapshot contents emitted.")
