import unittest,sys,copy,tempfile,subprocess,zipfile,hashlib
from pathlib import Path
base=Path(__file__).resolve().parents[1]
root=base/'AI Skills/Durable Skills/Packaged Skill Files/app-cloner'
sys.path.insert(0,str(root/'scripts'))
from preferences import merge_preferences
class AppContract(unittest.TestCase):
 def test_allowlisted_only(self):
  source={'userSettings':{'theme':'dark','permissionPreset':'Turbo','sandbox':False,'token':'fixture','fontSize':15},'plugins':{'private':'fixture'},'sidecars':['task']}
  dest={'userSettings':{'theme':'light','permissionPreset':'Ask-for-Approval','sandbox':True,'token':'dest-fixture'},'plugins':{'local':'a'},'sidecars':['local-task']}
  out=merge_preferences(source,dest,{'theme','fontSize'})
  self.assertEqual(out['userSettings']['theme'],'dark');self.assertEqual(out['userSettings']['fontSize'],15)
  for key in ('permissionPreset','sandbox','token'): self.assertEqual(out['userSettings'][key],dest['userSettings'][key])
  self.assertEqual(out['plugins'],dest['plugins']);self.assertEqual(out['sidecars'],dest['sidecars'])
  self.assertEqual(dest['userSettings']['theme'],'light')
 def test_forbidden(self):
  for key in ('permissionPreset','sandbox','plugin','apiKey','autoExecutionPolicy','remoteControlEnabled'):
   with self.assertRaises(ValueError):merge_preferences({'userSettings':{key:'x'}},{},{key})
 def test_invalid(self):
  for value in ({'token':'x'},['s'],False,None,'x'*129):
   with self.assertRaises(ValueError):merge_preferences({'userSettings':{'theme':value}},{},{'theme'})
 def test_no_implicit_scope(self):
  for keys in ('theme',[],None):
   with self.assertRaises(ValueError):merge_preferences({'userSettings':{'theme':'dark'}},{},keys)
 def test_missing_keeps_local(self):
  self.assertEqual(merge_preferences({'userSettings':{}},{'userSettings':{'theme':'light'}},{'theme'}),{'userSettings':{'theme':'light'}})
 def test_malformed(self):
  for src,dst in (([],{}),({'userSettings':[]},{}),({}, {'userSettings':None})):
   with self.assertRaises(ValueError):merge_preferences(src,dst,{'theme'})
class Packaging(unittest.TestCase):
 def run_tool(self,*args):
  return subprocess.run([sys.executable,'-B',str(root/'scripts/validate-and-export.py'),*map(str,args)],capture_output=True,text=True)
 def test_compiler_parity(self):
  with tempfile.TemporaryDirectory() as d:
   output=Path(d)/'app-cloner.md'; r=self.run_tool('--compile-unified',output)
   self.assertEqual(r.returncode,0,r.stdout+r.stderr)
   unified=base/'AI Skills/Durable Skills/Unified MD Skill Files/app-cloner.md'
   self.assertEqual(output.read_bytes(),unified.read_bytes())
   self.assertIn(unified.read_text().split('\n---\n',1)[1],(base/'master_command.md').read_text())
 def test_existing_compile_preserved(self):
  with tempfile.TemporaryDirectory() as d:
   out=Path(d)/'existing.md';out.write_text('keep')
   self.assertNotEqual(self.run_tool('--compile-unified',out).returncode,0)
   self.assertEqual(out.read_text(),'keep')
 def test_existing_export_preserved(self):
  with tempfile.TemporaryDirectory() as d:
   out=Path(d)/'app-cloner';out.mkdir();(out/'existing').write_text('keep')
   self.assertNotEqual(self.run_tool('--export',out,'--zip').returncode,0)
   self.assertEqual((out/'existing').read_text(),'keep')
 def test_existing_zip_preserved(self):
  with tempfile.TemporaryDirectory() as d:
   out=Path(d)/'app-cloner';z=out.with_suffix('.zip');z.write_bytes(b'keep')
   self.assertNotEqual(self.run_tool('--export',out,'--zip').returncode,0)
   self.assertEqual(z.read_bytes(),b'keep');self.assertFalse(out.exists())
 def test_fresh_export(self):
  with tempfile.TemporaryDirectory() as d:
   out=Path(d)/'app-cloner';r=self.run_tool('--qa','--export',out,'--zip')
   self.assertEqual(r.returncode,0,r.stderr+r.stdout)
   self.assertEqual(r.stdout.count('[PASS]'),7)
   files={str(Path(root.name)/f.relative_to(root)):f for f in root.rglob('*') if f.is_file()}
   self.assertEqual(len(files),11)
   with zipfile.ZipFile(out.with_suffix('.zip')) as z:
    self.assertEqual(set(z.namelist()),set(files))
    for k,f in files.items():
     self.assertEqual(z.read(k),f.read_bytes())
     self.assertEqual((out/f.relative_to(root)).read_bytes(),f.read_bytes())
 def test_integrated_controls(self):
  for name in ('AIO.md','AGENTS.md','Project-Operating-Directives.md','_INDEX.md','AI Skills/_INDEX.md','master_command.md'):
   self.assertIn('App Cloner (app-cloner.md',(base/name).read_text())
  for name in ('ai-engineering-&-prompt-specialist.md','coding-companion.md','tech-companion.md'):
   self.assertIn('App Cloner (app-cloner.md',(base/'AI Skills/Domain Specialist Skills/Unified MD Skill Files'/name).read_text())
if __name__=='__main__':unittest.main()
