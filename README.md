# Motif skills

Use one skill for a single conversational task. For example, ask `$wdyt` to assess a
proposal or `$sitrep` to check current progress. Invoke each skill by name using your
client's syntax. Each package includes its instructions and MIT license.

## Install

Install the catalog globally or pick one skill.

```sh
npx skills add jcosta33/motif-skills -g
npx skills add jcosta33/motif-skills --skill wdyt -g
```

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

## Verify

Run `python3 tests/verify_catalog.py` to check the catalog, links, licenses and isolated
package copies. Use the [picker scenarios](tests/picker-scenarios.md) to check behavior
in a client. See [history](docs/HISTORY.md) for provenance and [LICENSE](LICENSE) for terms.

## Related catalogs

Each catalog works independently.

| Catalog | Use | Install |
| --- | --- | --- |
| [arrangement-skills](https://github.com/jcosta33/arrangement-skills) | Repeatable procedures for design, review and coordinating agents. | `npx skills add jcosta33/arrangement-skills -g` |
| [corpus-skills](https://github.com/jcosta33/corpus-skills) | Durable Markdown specs, audits, research and campaign plans. | `npx skills add jcosta33/corpus-skills -g` |
