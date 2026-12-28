import unittest,tempfile,time,copy
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'AI Skills/Durable Skills/Packaged Skill Files/persistent-memory/scripts'))
from memory import ingest,recall,forget,decode,export,transaction,merge
from versions import versioned_transaction, list_versions, preview_restore, restore, cleanup, read_versions, TTL

class Versions(unittest.TestCase):
 def setUp(self):
  self.tmp=tempfile.TemporaryDirectory();self.addCleanup(self.tmp.cleanup)
  self.p=Path(self.tmp.name)/'memory.md';self.t=int(time.time())+5
 def tx(self,now=None,scope='P',owner='O'):
  return versioned_transaction(self.p,owner=owner,scopes={scope},now=self.t if now is None else now)
 def write(self,v,now=None):
  with self.tx(now) as db:
   self.assertTrue(ingest(db,'P','theme',v,self.t if now is None else now,'fixture',authorized=True,correct=True))
 def load(self):return decode(self.p.read_text())
 def listing(self,now=None):return list_versions(self.load(),'O','P',self.t if now is None else now)
 def test_restore(self):
  self.write('blue');self.write('green',self.t+1)
  db=self.load();v=self.listing(self.t+1)[0]['id']
  plan=preview_restore(db,'O','P',v,self.t+1)
  with self.tx(self.t+2) as work:restore(work,'O','P',v,plan['base'],self.t+2,approved=True)
  self.assertEqual(recall(self.load(),'P','theme',self.t+2),'blue')
  self.assertEqual(recall(self.load(),'P','theme',self.t+1),'green')
 def test_expiry(self):
  self.write('blue'); self.assertEqual(len(self.listing(self.t+TTL-1)),1)
  self.assertEqual(self.listing(self.t+TTL),[])
  cleanup(self.p,owner='O',scopes={'P'},now=self.t+TTL)
  self.assertEqual(self.load()['versions'],[])
  self.assertEqual(recall(self.load(),'P','theme',self.t+TTL),'blue')
 def test_forget(self):
  self.write('blue');self.write('green',self.t+1)
  with self.tx(self.t+2) as db:forget(db,'P','theme')
  db=self.load();self.assertNotIn('blue',str(db));self.assertNotIn('green',str(db))
  for v in db['versions']:self.assertFalse(v['heads'])
 def test_no_export(self):
  self.write('blue');self.assertNotIn('versions',decode(export(self.load(),{'P'},self.t+2000)))
 def test_scope_owner(self):
  self.write('blue')
  with self.assertRaises(PermissionError):
   with self.tx(owner='other'):pass
  with self.assertRaises(PermissionError):
   with self.tx() as db:ingest(db,'Q','x','v',self.t,'fixture',authorized=True)
  with self.assertRaises(PermissionError):
   list_versions(self.load(),'other','P',self.t)
 def test_noop_abort(self):
  self.write('blue');before=self.p.read_bytes()
  with self.tx():pass
  self.assertEqual(before,self.p.read_bytes())
  with self.assertRaises(RuntimeError):
   with self.tx() as db:raise RuntimeError()
  self.assertEqual(before,self.p.read_bytes())
 def test_stale_and_unapproved(self):
  self.write('blue'); self.write('green',self.t+1)
  v=self.listing(self.t+1)[0]['id'];plan=preview_restore(self.load(),'O','P',v,self.t+1)
  self.write('orange',self.t+2)
  for approved in (False,True):
   with self.assertRaises((PermissionError,ValueError)):
    with self.tx(self.t+3) as db:restore(db,'O','P',v,plan['base'],self.t+3,approved=approved)
 def test_restore_empty(self):
  self.write('blue');v=self.listing()[0]['id'];plan=preview_restore(self.load(),'O','P',v,self.t)
  with self.tx(self.t+1) as db:restore(db,'O','P',v,plan['base'],self.t+1,approved=True)
  self.assertIsNone(recall(self.load(),'P','theme',self.t+1))
  self.assertIn(['P','theme'],self.load()['deleted'])
 def test_old_transaction(self):
  self.write('blue')
  with self.assertRaises(PermissionError):
   with transaction(self.p):pass
 def test_paused(self):
  self.write('blue')
  with self.tx(self.t+1) as db:db['paused']=True
  with self.assertRaises(PermissionError):self.listing(self.t+1)
  cleanup(self.p,owner='O',scopes={'P'},now=self.t+TTL)
  self.assertTrue(self.load()['paused'])
 def test_read_maintenance(self):
  self.write('blue')
  self.assertEqual(read_versions(self.p,owner='O',scope='P',now=self.t+TTL),[])
  self.assertEqual(self.load()['versions'],[])
 def test_expired_restore(self):
  self.write('blue');v=self.listing()[0]['id']
  with self.assertRaises(ValueError):
   preview_restore(self.load(),'O','P',v,self.t+TTL)
 def test_scope_cleanup(self):
  self.write('blue')
  with self.tx(scope='Q') as db:ingest(db,'Q','topic','fixture-Q',self.t,'fixture',authorized=True)
  cleanup(self.p,owner='O',scopes={'P'},now=self.t+TTL)
  self.assertEqual([v['scope'] for v in self.load()['versions']],['Q'])
  self.assertEqual(recall(self.load(),'Q','topic',self.t+TTL),'fixture-Q')
 def test_tamper(self):
  self.write('blue');before=self.p.read_bytes()
  with self.assertRaises(PermissionError):
   with self.tx() as db:db['versions']=[]
  self.assertEqual(before,self.p.read_bytes())
  with self.assertRaises(ValueError):decode(before.decode().replace('blue','green'))
 def test_clock(self):
  self.write('blue')
  with self.assertRaises(ValueError):cleanup(self.p,owner='O',scopes={'P'},now=self.t-1)
 def test_merge_deletion_and_export(self):
  self.write('blue');self.write('green',self.t+1)
  private=self.load()
  with self.assertRaises(ValueError):merge(private,copy.deepcopy(private),scopes={'P'})
  remote={'owner':'O','deleted':[['P','theme']]}
  with self.tx(self.t+2) as db:merge(db,remote,scopes={'P'})
  self.assertNotIn('blue',str(self.load()))
  self.assertNotIn('green',str(self.load()))
 def test_pause_and_resume(self):
  self.write('blue')
  with self.tx(self.t+1) as db:db['paused']=True
  with self.assertRaises(PermissionError):
   with self.tx(self.t+2) as db:
    db['paused']=False
    ingest(db,'P','theme','green',self.t+2,'fixture',authorized=True,correct=True)
  with self.tx(self.t+3) as db:db['paused']=False
  self.assertEqual(recall(self.load(),'P','theme',self.t+3),'blue')
 def test_lock(self):
  self.write('blue');self.p.with_suffix('.lock').touch()
  with self.assertRaises(FileExistsError):cleanup(self.p,owner='O',scopes={'P'},now=self.t+TTL)
 def test_missing_cleanup(self):
  with self.assertRaises(FileNotFoundError):cleanup(self.p,owner='O',scopes={'P'},now=self.t)
  self.assertFalse(self.p.exists())
if __name__=='__main__':unittest.main()
