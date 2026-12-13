# Atomic skills

Twelve portable, independently installable conversational skills. Invoke a skill by its ID;
ordinary paraphrases do not select one. Each package contains its own instructions and a copy of the MIT license, and requires
no sibling package. Inspect instructions before installing them.

## Catalog

| Purpose | Skill | Operation |
| --- | --- | --- |
| Understanding | [wdym](skills/wdym/SKILL.md) | Pause and explain |
| Understanding | [scout](skills/scout/SKILL.md) | Learn read-only and report |
| Understanding | [rearm](skills/rearm/SKILL.md) | Refresh state and resume |
| Judgment | [wdyt](skills/wdyt/SKILL.md) | Judge an open proposal |
| Judgment | [advisor](skills/advisor/SKILL.md) | Obtain one blind second opinion |
| Judgment | [stepback](skills/stepback/SKILL.md) | Question the approach |
| Judgment | [proper](skills/proper/SKILL.md) | Audit and fix the change |
| Direction | [whatsnext](skills/whatsnext/SKILL.md) | Recommend the next step |
| Direction | [onward](skills/onward/SKILL.md) | Continue to the stop condition |
| Communication | [sitrep](skills/sitrep/SKILL.md) | Report live status |
| Communication | [tldr](skills/tldr/SKILL.md) | Summarize decision essentials |
| Communication | [handoff](skills/handoff/SKILL.md) | Prepare a successor brief |

## Local installation and verification

Copy any one package to a skill directory recognized by your client. For a disposable example:

```sh
install_root=$(mktemp -d)
mkdir -p "$install_root/skills"
cp -R skills/wdym "$install_root/skills/"
cat "$install_root/skills/wdym/SKILL.md"
rm -r "$install_root"
python3 tests/verify_catalog.py
```

The verification copies each package separately into disposable roots and validates the copies,
including each package license against the root LICENSE.
It checks packaging, not client invocation or picker behavior. See [scenario walkthroughs](tests/picker-scenarios.md).
The [history](docs/HISTORY.md) records provenance and decisions. Licensed under [MIT](LICENSE).
