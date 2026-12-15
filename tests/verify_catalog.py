#!/usr/bin/env python3
"""Check this catalog's deliberately small, dependency-free packaging contract."""
from pathlib import Path
import re
import shutil
import tempfile

ROOT = Path(__file__).resolve().parents[1]
IDS = set('wdym scout eli5 sowhat idk etc goon whatif orelse steelman wdyt whynot advisor gaps srsly stepback yousure proper whatsnext rearm onward sitrep tldr recap handoff'.split())
EXPECTED = {'SKILL.md', 'agents/openai.yaml', 'LICENSE'}

def check_package(package, name):
    files = {p.relative_to(package).as_posix() for p in package.rglob('*') if p.is_file()}
    assert files == EXPECTED, (name, files)
    assert (package / 'LICENSE').read_bytes() == (ROOT / 'LICENSE').read_bytes(), name
    text = (package / 'SKILL.md').read_text(encoding='utf-8')
    parts = text.split('---\n', 2)
    assert len(parts) == 3 and parts[0] == '', name
    fields = {}
    for line in parts[1].splitlines():
        key, sep, value = line.partition(': ')
        assert sep and key not in fields, (name, line)
        fields[key] = value
    assert set(fields) == {'name', 'description', 'disable-model-invocation'}, (name, fields)
    assert fields['name'] == name and fields['description'], name
    assert fields['description'].startswith('Manual only. '), name
    assert len(fields['description']) <= 64, name
    assert parts[2].strip().split('\n\n')[1] == (
        f'Use only when the user explicitly invokes {name} by name. Otherwise stop.'
    ), name
    assert fields['disable-model-invocation'] == 'true', name
    assert (package / 'agents/openai.yaml').read_text(encoding='utf-8') == 'policy:\n  allow_implicit_invocation: false\n', name
    assert not re.search(r'(?:\.\./|skills/[^\s)]+|/Volumes/|delivery-(?:coder|worker|lead|manager)|gpt-\d)', parts[2], re.I), name


def main():
    skills = ROOT / 'skills'
    assert {p.name for p in skills.iterdir()} == IDS
    readme = (ROOT / 'README.md').read_text(encoding='utf-8')
    links = re.findall(r'\]\((skills/[^)]+/SKILL\.md)\)', readme)
    assert len(links) == len(IDS) and {Path(x).parts[1] for x in links} == IDS
    assert all((ROOT / x).is_file() for x in links)
    with tempfile.TemporaryDirectory(prefix='motif-skills-check-') as temp:
        for name in sorted(IDS):
            original = skills / name
            check_package(original, name)
            installed = Path(temp) / name / 'skills' / name
            installed.parent.mkdir(parents=True)
            shutil.copytree(original, installed)
            check_package(installed, name)
            assert all((original / f).read_bytes() == (installed / f).read_bytes() for f in EXPECTED)
            assert list(installed.parent.iterdir()) == [installed]
    print(f'PASS: {len(IDS)} explicit-only packages, README links, and isolated byte-identical installs')

if __name__ == '__main__':
    main()
