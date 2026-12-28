"""Generate and verify the repository package views without changing canonical sources."""
import sys
from urllib.parse import quote
from registry import BASE, identity

skills = BASE / 'AI Skills'
remote = 'https://github.com/SecretlySpy/Tweaks-Configurations-Troubleshooting/blob/main/AI%20Configs/'
write = sys.argv[1:] == ['--write']
sources = sorted(skills.glob('*/Unified MD Skill Files/*.md'))
paths = {p.name: quote(p.relative_to(BASE).as_posix()) for p in sources}


def verify(path, data):
    if write:
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_bytes(data)
    if path.read_bytes() != data:
        raise ValueError(f'Content drift in {path}')


def portable(text):
    # Resolve cross-skill links without registering another copy of the peer.
    for filename, target in paths.items():
        text = text.replace('](' + filename + ')', '](' + remote + target + ')')
        text = text.replace('](' + target + ')', '](' + remote + target + ')')
        text = text.replace("](" + target + "#", "](" + remote + target + "#")
    return text.replace('](AI%20Skills/_INDEX.md)', '](' + remote + 'AI%20Skills/_INDEX.md)').replace('](_INDEX.md)', '](' + remote + '_INDEX.md)')


for p in sources:
    name = identity(p)
    folder = p.parents[1] / 'Packaged Skill Files' / name
    text = p.read_bytes().decode()
    if name in ('cybersec-pentester-specialist', 'video-creator'):
        import re
        entry, *parts = re.split(r'\n<a id="' + name + r'-[a-z0-9-]+"></a>\n\n', text)
        modules = sorted([f for f in folder.glob('*/*.md') if f.name not in ('AIO.md','AGENTS.md','Project-Operating-Directives.md')])
        if len(parts) != len(modules) or len(parts) != 10:
            raise ValueError('Missing specialist modules')
        for module, part in zip(modules, parts):
            anchor = name + '-' + module.stem
            if text.count('<a id="' + anchor + '"></a>') != 1 or '(#'+anchor+')' not in entry:
                raise ValueError('Broken inline reference '+anchor)
            entry = entry.replace('(#'+anchor+')', '('+module.relative_to(folder).as_posix()+')')
            verify(module,part.removesuffix('\n').encode())
        if text.split('\n---\n',1)[1] not in (BASE/'master_command.md').read_text():
            raise ValueError('Master drift '+name)
        text = entry
    if name == 'app-cloner':
        import subprocess
        import tempfile
        from pathlib import Path
        with tempfile.TemporaryDirectory() as temp:
            compiled = Path(temp) / 'app-cloner.md'
            subprocess.run([sys.executable, '-B', str(folder / 'scripts/validate-and-export.py'),
                            '--qa', '--compile-unified', str(compiled)], check=True)
            if compiled.read_bytes() != p.read_bytes():
                raise ValueError('App Cloner compiler drift')
        if text.split('\n---\n', 1)[1] not in (BASE / 'master_command.md').read_text(encoding='utf-8'):
            raise ValueError('App Cloner compilation drift')
        continue
    if name == 'local-ai-stack':
        import re
        def inline(value):
            return re.sub(r'\]\((?:\./)?(?:references/)?([\w-]+)\.md\)', r'](#las-\1)', value)
        source, manuals = text.split('\n\n<!-- Portable references -->', 1)
        if source != inline((folder / 'SKILL.md').read_text(encoding='utf-8')):
            raise ValueError('Local AI Stack entry drift')
        if len(list((folder / 'references').glob('*.md'))) != 6 or not (folder / 'scripts/validate-and-export.py').is_file():
            raise ValueError('Incomplete Local AI Stack package')
        for ref in (folder / 'references').glob('*.md'):
            if inline(ref.read_text(encoding='utf-8')) not in manuals:
                raise ValueError(f'Manual drift in {ref}')
        if text.split('\n---\n', 1)[1] not in (BASE / 'master_command.md').read_text(encoding='utf-8'):
            raise ValueError('Local AI Stack compilation drift')
        continue
    if name in ('persistent-memory', 'permission-asker'):
        if text.split('\n---\n', 1)[1] not in (BASE / 'master_command.md').read_text(encoding='utf-8'):
            raise ValueError(f'Compilation drift in {name}')
    if name in ('permission-asker', 'anti-ai-slop', 'intelligence-efficiency-maxxing'):
        verify(folder / 'SKILL.md', text.encode())
        continue
    if name == 'persistent-memory':
        text = text.replace('Use the complete `AI Skills/Durable Skills/Packaged Skill Files/persistent-memory/` directory under the `AI Configs` GitHub directory or the `AI Configs + Skills` Google Drive folder as bundle root. If a host requires an installation archive, create one temporarily from this directory. ', '')
    else:
        for control in ['AIO.md', 'AGENTS.md', 'Project-Operating-Directives.md']:
            text = text.replace('../../../' + control, 'references/' + control)
            verify(folder / 'references' / control, portable((BASE / control).read_bytes().decode()).encode())
        text = portable(text)
    verify(folder / 'SKILL.md', text.encode())
print(len(sources), 'source/package pairs verified')
