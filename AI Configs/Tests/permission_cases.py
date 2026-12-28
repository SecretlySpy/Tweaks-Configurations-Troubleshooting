"""Verify approval contract distribution and the frozen scenario evidence links.
Behavioral judgments were made separately by two agents; this is a static test.
"""
import re
import unittest
from pathlib import Path
from registry import BASE, identity, inventory

SKILLS=BASE/'AI Skills'
DURABLE=SKILLS/'Durable Skills'
SOURCE=DURABLE/'Unified MD Skill Files/permission-asker.md'
PACKAGE=DURABLE/'Packaged Skill Files/permission-asker/SKILL.md'

class ApprovalContract(unittest.TestCase):
    def test_identity_and_formats(self):
        self.assertEqual(identity(SOURCE),'permission-asker')
        self.assertEqual(SOURCE.read_bytes(),PACKAGE.read_bytes())
        self.assertIn(SOURCE.read_text().split('\n---\n',1)[1],(BASE/'master_command.md').read_text())
    def test_controls(self):
        for f in [BASE/name for name in ('AIO.md','AGENTS.md','Project-Operating-Directives.md','master_command.md','_INDEX.md','AI Skills/_INDEX.md')]:
            self.assertIn('Permission Asker (permission-asker.md',f.read_text(),str(f))
        for f in SKILLS.glob('Domain Specialist Skills/Packaged Skill Files/*/references/AIO.md'):
            self.assertIn('Permission Asker (permission-asker.md',f.read_text(),str(f))
        self.assertEqual(len(inventory(BASE/'AIO.md')),21)
    def test_core_contract(self):
        body=SOURCE.read_text()
        for phrase in ('do not call tools','standing authorization','strict-format translations',
                       'wait','after approval','session-only reflection','Native','/learn',
                       'material changes','checkpoint','host'):
            self.assertIn(phrase.lower(),body.lower())
    def test_evidence_ids(self):
        rows=re.findall(r'^\| P(\d\d) \|', (BASE/'Tests/Permission Behavior.md').read_text(),re.M)
        self.assertEqual(rows,[f'{n:02d}' for n in range(1,13)])

if __name__=='__main__':unittest.main()
