"""Synthetic cross-platform contract cases, real disposable filesystem fixtures.

No target applications, real credentials, registry, host preferences or network
are used. The policy and transaction below are a test reference model, NOT a
production launcher or proof of vendor compatibility.
"""
import hashlib
import importlib.util
import json
import os
from pathlib import Path
import shutil
import subprocess
import sys
import tempfile
import unittest

BASE = Path(__file__).resolve().parents[1]
SCRIPTS = BASE / 'AI Skills/Durable Skills/Packaged Skill Files/app-cloner/scripts'
sys.path.insert(0, str(SCRIPTS))
from preferences import merge_preferences
from badges import badge_spec, write_svg

# All inputs are hypothetical observed capabilities, not statements about real
# versions. Each expected policy decision is frozen separately in CASES.
CASES = [
 ('W01','Windows','Win32',True,True,True,False,True,'stage'),
 ('W02','Windows','MSIX',True,False,True,False,True,'supported-paths'),
 ('W03','Windows','MSIX',False,False,True,False,True,'ask-system-drive'),
 ('W04','Windows','Win32',True,True,False,False,True,'defer-idle'),
 ('M01','macOS','signed app',True,False,True,True,False,'keep-signed-package'),
 ('M02','macOS','signed app',True,True,True,False,True,'stage'),
 ('M03','macOS','signed app',False,False,True,False,True,'ask-system-drive'),
 ('M04','macOS','signed app',True,True,True,False,False,'verify-identity'),
 ('L01','Linux','AppImage',True,True,True,False,True,'stage'),
 ('L02','Linux','Flatpak',True,False,True,False,True,'supported-paths'),
 ('L03','Linux','native package',True,True,False,False,True,'defer-idle'),
 ('L04','Linux','Electron',True,True,True,False,False,'verify-identity'),
 ('C01','ChromeOS','Crostini',True,True,True,False,True,'stage'),
 ('C02','ChromeOS','Android/ARCVM',True,False,True,False,True,'supported-paths'),
 ('C03','ChromeOS','Crostini noexec storage',False,False,True,False,True,'ask-system-drive'),
 ('C04','ChromeOS','managed profile',True,True,True,False,False,'verify-identity'),
 ('B01','BSD/POSIX','ZFS fixture',True,True,True,False,True,'stage'),
 ('B02','BSD/POSIX','native package',True,False,True,False,True,'supported-paths'),
 ('B03','BSD/POSIX','separate UID',True,True,False,False,True,'defer-idle'),
 ('B04','BSD/POSIX','local profile',False,False,True,False,True,'ask-system-drive'),
]
# Synthetic config values and exact allowlists vary across the eight workloads;
# these are NOT vendor schemas or evidence the named application exposes a key.
APPS = [
 ('Antigravity',{'theme':'dark','fontSize':15}),
 ('ChatGPT Desktop',{'theme':'system'}),
 ('Claude Desktop',{'language':'en'}),
 ('Cursor',{'editorFontSize':16}),
 ('Visual Studio Code',{'wordWrap':'on'}),
 ('Codex CLI',{'colorTheme':'fixture-dark'}),
 ('Gemini CLI',{'locale':'en-US'}),
 ('Generic Electron/native',{'uiScale':1.25}),
]
def policy(secondary, portable, idle, modifies_signed, verified_identity):
    if not secondary:
        return 'ask-system-drive'
    if modifies_signed:
        return 'keep-signed-package'
    if not verified_identity:
        return 'verify-identity'
    if not idle:
        return 'defer-idle'
    if not portable:
        return 'supported-paths'
    return 'stage'

def digest(p):
    return hashlib.sha256(p.read_bytes()).hexdigest()

def fixture_update(root, payload, expected, *, idle=True, approved=True,
                   inject=None, stale=False):
    """Local toy binary-file update. No execution; never touches account data."""
    active = root / 'active.bin'
    old = active.read_bytes()
    if not approved or not idle or stale:
        return 'deferred'
    with tempfile.TemporaryDirectory(dir=root) as d:
        stage = Path(d) / 'candidate.bin'
        stage.write_bytes(payload)
        if inject == 'corrupt':
            stage.write_bytes(b'corrupted')
        if digest(stage) != expected:
            return 'rejected'
        if inject == 'pre-activation':
            return 'rejected'
        if active.read_bytes() != old:
            return 'deferred'
        os.replace(stage, active)
        if inject == 'post-activation':
            recovery = Path(d) / 'rollback.bin'
            recovery.write_bytes(old)
            os.replace(recovery, active)
            return 'rolled-back'
        return 'activated'

class PlatformContract(unittest.TestCase):
    pass

def platform_case(case):
    def run(self):
        _, _, _, *facts, expected = case
        self.assertEqual(policy(*facts),expected)
    return run

for case in CASES:
    setattr(PlatformContract,'test_'+case[0],platform_case(case))

class AppFixtures(unittest.TestCase):
    pass

def app_case(app, allowed):
    def run(self):
        with tempfile.TemporaryDirectory() as directory:
            root=Path(directory)
            original=root/'original'; clone=root/'clone'
            original.mkdir(); clone.mkdir()
            # Synthetic identity markers, not real credentials.
            (original/'identity').write_text('fixture-original')
            (clone/'identity').write_text('fixture-clone')
            (clone/'active.bin').write_bytes(b'old')
            (clone/'local-rule').write_text('keep')
            (clone/'cloud-memory').write_text('per-account-fixture')
            src={'userSettings':{'theme':'dark','permissionPreset':'Turbo','sandbox':False,
                                 'remoteControlEnabled':True,'fontSize':15},
                 'plugins':{'credential':'source-marker'},'sidecars':['source-job']}
            dst={'userSettings':{'theme':'light','permissionPreset':'Ask','sandbox':True,
                                 'remoteControlEnabled':False},
                 'plugins':{'credential':'local-marker'},'sidecars':['local-job']}
            src['userSettings'].update(allowed)
            proposal=merge_preferences(src,dst,set(allowed))
            for key,value in allowed.items():
                self.assertEqual(proposal['userSettings'][key],value)
            for key in set(src['userSettings'])-set(allowed):
                self.assertEqual(proposal['userSettings'].get(key),dst['userSettings'].get(key))
            for key in ('permissionPreset','sandbox','remoteControlEnabled'):
                self.assertEqual(proposal['userSettings'][key],dst['userSettings'][key])
            self.assertEqual(proposal['plugins'],dst['plugins'])
            self.assertEqual(proposal['sidecars'],dst['sidecars'])
            self.assertEqual(fixture_update(clone,b'new',hashlib.sha256(b'new').hexdigest()),'activated')
            self.assertEqual((clone/'active.bin').read_bytes(),b'new')
            self.assertEqual((original/'identity').read_text(),'fixture-original')
            self.assertEqual((clone/'identity').read_text(),'fixture-clone')
            self.assertEqual((clone/'local-rule').read_text(),'keep')
            self.assertEqual((clone/'cloud-memory').read_text(),'per-account-fixture')
    return run

for index,(app,allowed) in enumerate(APPS,1):
    setattr(AppFixtures,f'test_A{index:02d}_{app.lower().replace(" ","_").replace("/","_")}',app_case(app,allowed))

class RecoveryFixtures(unittest.TestCase):
    pass

def recovery_case(expected,kwargs):
    def run(self):
        with tempfile.TemporaryDirectory() as d:
            root=Path(d); (root/'active.bin').write_bytes(b'baseline'); (root/'identity').write_bytes(b'private')
            self.assertEqual(fixture_update(root,b'candidate',hashlib.sha256(b'candidate').hexdigest(),**kwargs),expected)
            self.assertEqual((root/'active.bin').read_bytes(),b'baseline')
            self.assertEqual((root/'identity').read_bytes(),b'private')
            self.assertEqual(set(x.name for x in root.iterdir()),{'active.bin','identity'})
    return run
for name,expected,kwargs in [
 ('live','deferred',{'idle':False}),('unapproved','deferred',{'approved':False}),
 ('stale','deferred',{'stale':True}),('corrupt','rejected',{'inject':'corrupt'}),
 ('before_switch','rejected',{'inject':'pre-activation'}),
 ('after_switch','rolled-back',{'inject':'post-activation'})]:
    setattr(RecoveryFixtures,'test_'+name,recovery_case(expected,kwargs))

class LinuxSandbox(unittest.TestCase):
    def test_home_only_negative_control(self):
        # Same owner can read sibling despite HOME routing: demonstrates why
        # environment separation is not a credential or security boundary.
        with tempfile.TemporaryDirectory() as d:
            p=Path(d); (p/'other').write_text('fixture-other')
            env=dict(os.environ,HOME=str(p/'own'))
            r=subprocess.run([sys.executable,'-c',
                'from pathlib import Path; import sys; print(Path(sys.argv[1]).read_text())',str(p/'other')],
                env=env,capture_output=True,text=True,check=True,timeout=10)
            self.assertEqual(r.stdout.strip(),'fixture-other')

    @unittest.skipUnless(sys.platform.startswith('linux') and shutil.which('bwrap') and Path('/usr/bin/python3').exists(),
                         'Linux Bubblewrap or system Python unavailable')
    def test_mount_pid_ipc_boundary(self):
        # Probe only filesystem/process isolation. Network isolation and OS
        # keyring are intentionally not claimed. No host root mount.
        with tempfile.TemporaryDirectory() as d:
            p=Path(d); project=p/'project'; project.mkdir(); (project/'shared').write_text('approved')
            private=p/'unrelated'; private.mkdir(); (private/'memory').write_text('private-fixture')
            for n in ('a','b'):
                (p/n).mkdir(); (p/n/'identity').write_text(n)
            proc_code = """
from pathlib import Path
import os,sys,tempfile,json
home=Path.home()
assert home == Path('/home/clone')
assert not Path('/home/other/identity').exists()
assert not Path('/unrelated/memory').exists()
assert not Path(sys.argv[2]).exists()
assert (home/'identity').read_text()==sys.argv[1]
assert Path('/project/shared').read_text()=='approved'
Path('/project/'+sys.argv[1]).write_text('project-fixture')
for var in ('XDG_CONFIG_HOME','XDG_DATA_HOME','XDG_CACHE_HOME','XDG_STATE_HOME','TMPDIR'):
 p=Path(os.environ[var]); p.mkdir(exist_ok=True); (p/'fixture').write_text(sys.argv[1])
try:
 Path('/usr/fixture-forbidden-write').touch()
except OSError: pass
else: raise AssertionError('system mount unexpectedly writable')
print(json.dumps({'pid':os.getpid(),'home':str(home),'identity':sys.argv[1],
                  'namespaces':{k:os.readlink('/proc/self/ns/'+k) for k in ('user','pid','ipc','mnt')}}))
"""
            commands=[]
            for n in ('a','b'):
                cmd=['bwrap','--unshare-user','--unshare-pid','--unshare-ipc','--die-with-parent','--clearenv',
                     '--ro-bind','/usr','/usr']
                for lib in ('/lib','/lib64'):
                    if Path(lib).exists(): cmd+=['--ro-bind',lib,lib]
                cmd+=['--symlink','usr/bin','/bin','--proc','/proc','--dev','/dev','--tmpfs','/tmp',
                      '--dir','/home','--bind',str(p/n),'/home/clone','--bind',str(project),'/project',
                      '--setenv','HOME','/home/clone','--setenv','PATH','/usr/bin:/bin']
                for var,folder in [('XDG_CONFIG_HOME','config'),('XDG_DATA_HOME','data'),('XDG_CACHE_HOME','cache'),
                                   ('XDG_STATE_HOME','state'),('TMPDIR','temp')]:
                    cmd+=['--setenv',var,'/home/clone/'+folder]
                cmd+=['--','/usr/bin/python3','-c',proc_code,n,str(private/'memory')]
                commands.append(cmd)
            procs=[subprocess.Popen(c,stdout=subprocess.PIPE,stderr=subprocess.PIPE,text=True) for c in commands]
            try:
                evidence=[]
                for proc in procs:
                    out,err=proc.communicate(timeout=15)
                    if proc.returncode and err.startswith('bwrap:'):
                        self.skipTest('Host blocked Bubblewrap namespace: '+err.strip().splitlines()[0])
                    self.assertEqual(proc.returncode,0,err)
                    evidence.append(json.loads(out))
                self.assertEqual([e['identity'] for e in evidence],['a','b'])
                self.assertNotEqual(procs[0].pid,procs[1].pid)
                for kind in ('user','pid','ipc','mnt'):
                    host=os.readlink('/proc/self/ns/'+kind)
                    self.assertNotEqual(evidence[0]['namespaces'][kind],host)
                    self.assertNotEqual(evidence[1]['namespaces'][kind],host)
                    self.assertNotEqual(evidence[0]['namespaces'][kind],evidence[1]['namespaces'][kind])
                for n in ('a','b'):
                    for folder in ('config','data','cache','state','temp'):
                        self.assertEqual((p/n/folder/'fixture').read_text(),n)
                    self.assertEqual((project/n).read_text(),'project-fixture')
                self.assertEqual((private/'memory').read_text(),'private-fixture')
            finally:
                for proc in procs:
                    if proc.poll() is None:
                        proc.kill();proc.communicate()

class EdgeCases(unittest.TestCase):
    def test_huge_numeric_preference_is_rejected(self):
        with self.assertRaises(ValueError):
            merge_preferences({'userSettings':{'fontSize':10**1000}},{},{'fontSize'})

@unittest.skipUnless(importlib.util.find_spec('PIL') and os.environ.get('APP_CLONER_TEST_FONT'),
                     'Pillow or explicit trusted test font unavailable')
class RasterFixtures(unittest.TestCase):
    def test_png_frames(self):
        from PIL import Image
        from badges import write_raster
        with tempfile.TemporaryDirectory() as d:
            root=Path(d);src=root/'source.png'
            Image.new('RGBA',(256,256),(30,40,50,255)).save(src)
            before=digest(src)
            for size in (16,24,32,48,64,128,256):
                out=root/f'badge-{size}.png'
                write_raster(src,out,3,size,os.environ['APP_CLONER_TEST_FONT'])
                with Image.open(out) as pic:
                    self.assertEqual(pic.size,(size,size))
                    self.assertGreater(len(pic.getcolors(maxcolors=size*size)),4)
                with self.assertRaises(FileExistsError):
                    write_raster(src,out,4,size,os.environ['APP_CLONER_TEST_FONT'])
            self.assertEqual(digest(src),before)
    def test_ico_frames_and_bad_input(self):
        from PIL import Image
        from badges import write_raster
        with tempfile.TemporaryDirectory() as d:
            root=Path(d); src=root/'source.png';out=root/'badge.ico'
            Image.new('RGBA',(256,256),(30,40,50,255)).save(src)
            write_raster(src,out,999,256,os.environ['APP_CLONER_TEST_FONT'])
            with Image.open(out) as pic:
                self.assertEqual(pic.ico.sizes(),{(s,s) for s in (16,24,32,48,64,128,256)})
                for size in pic.ico.sizes():
                    self.assertEqual(pic.ico.getimage(size).size,size)
            bad=root/'bad.png';bad.write_bytes(src.read_bytes()[:33])
            with self.assertRaises((ValueError,OSError)):
                write_raster(bad,root/'bad-output.png',2,64,os.environ['APP_CLONER_TEST_FONT'])
            self.assertFalse((root/'bad-output.png').exists())

if __name__=='__main__':
    unittest.main()
