"""Optional local Codex CLI check. Renders prompt input without running a model."""
import json
import os
from pathlib import Path
import shutil
import subprocess
import tempfile

from verify_catalog import IDS, ROOT

with tempfile.TemporaryDirectory() as tmp:
    root = Path(tmp)
    home = root / 'home'
    (home / '.codex').mkdir(parents=True)
    dest = home / '.agents/skills'
    shutil.copytree(ROOT / 'skills', dest)
    control = dest / 'visible-control'
    control.mkdir()
    (control / 'SKILL.md').write_text(
        '---\nname: visible-control\ndescription: Visible control.\n---\n\nTest.\n'
    )
    env = dict(PATH=os.environ['PATH'], HOME=str(home), CODEX_HOME=str(home / '.codex'),
               XDG_CONFIG_HOME=str(home / '.config'))
    result = subprocess.check_output(
        ['codex', 'debug', 'prompt-input', 'Help me flesh out my idea.'],
        env=env, cwd=root, text=True,
    )
    prompt = str(json.loads(result))
    if 'visible-control/SKILL.md' not in prompt:
        raise SystemExit('Inconclusive: Codex did not list the visible control')
    for name in IDS:
        skill = (dest / name / 'SKILL.md').read_text()
        description = skill.split('description: ', 1)[1].splitlines()[0]
        if f'/{name}/SKILL.md' in prompt or description in prompt:
            raise SystemExit(f'Unexpected skill in initial prompt: {name}')
    print(f'PASS: visible control and {len(IDS)} hidden Jam skills in the initial Codex prompt')
