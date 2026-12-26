"""Read-only registry acceptance. Run with python -B registry.py /path/to/remote-skills. Requires PyYAML."""
import pathlib,sys,importlib.util,yaml
root=pathlib.Path(sys.argv[1])
expected=["agents","ai-engineering-prompt-specialist","aio","coding-companion","copywriting","design-creator","email-marketing-development","excel-spreadsheet-companion","general-inquiry-research","grammar-corrector-enhancer","industry-terms-translator","mathematical-inquiries","persistent-memory","planner-expert","presentation-expert","product-reviewer","spoon-feed-reviewer","tech-companion","translator"]
files=list(root.glob('skill-*/SKILL.md'))
names=[yaml.safe_load(p.read_text().split('---',2)[1])['name'] for p in files]
if sorted(names)!=expected:raise ValueError(('registry mismatch',names,expected))
pm=files[names.index('persistent-memory')].parent
spec=importlib.util.spec_from_file_location('memory',pm/'scripts/memory.py')
m=importlib.util.module_from_spec(spec);spec.loader.exec_module(m)
for name in names:
 for intent,answer in [('artifact',name),('external','general-inquiry-research'),('recall','persistent-memory')]:
  if m.route(intent,name)!=answer:raise ValueError((name,intent))
print('57 deterministic route checks across',len(names),'identities. Behavioral minimum',17*len(names)+72)
