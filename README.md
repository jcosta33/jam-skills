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
| Understanding | [wdym](skills/wdym/SKILL.md) | Pause and explain your meaning |
| Understanding | [scout](skills/scout/SKILL.md) | Inspect a target read-only |
| Understanding | [eli5](skills/eli5/SKILL.md) | Explain from first principles |
| Understanding | [sowhat](skills/sowhat/SKILL.md) | Explain the impact |
| Ideation | [idk](skills/idk/SKILL.md) | Develop an unclear idea together |
| Ideation | [etc](skills/etc/SKILL.md) | Extend a list in kind |
| Ideation | [goon](skills/goon/SKILL.md) | Develop one thought further |
| Ideation | [whatif](skills/whatif/SKILL.md) | Explore a changed premise |
| Ideation | [orelse](skills/orelse/SKILL.md) | Offer distinct alternatives |
| Ideation | [steelman](skills/steelman/SKILL.md) | Make the strongest case for an idea |
| Judgment | [wdyt](skills/wdyt/SKILL.md) | Judge an open proposal |
| Judgment | [whynot](skills/whynot/SKILL.md) | Argue against a proposal |
| Judgment | [advisor](skills/advisor/SKILL.md) | Get a blind second opinion |
| Judgment | [gaps](skills/gaps/SKILL.md) | Find consequential omissions |
| Reconsideration | [srsly](skills/srsly/SKILL.md) | Reconsider your last judgment |
| Reconsideration | [stepback](skills/stepback/SKILL.md) | Question the whole approach |
| Reconsideration | [yousure](skills/yousure/SKILL.md) | Verify claims against evidence |
| Reconsideration | [proper](skills/proper/SKILL.md) | Audit and fix shortcuts |
| Direction | [whatsnext](skills/whatsnext/SKILL.md) | Recommend the next step |
| Direction | [rearm](skills/rearm/SKILL.md) | Refresh state and resume |
| Direction | [onward](skills/onward/SKILL.md) | Continue to the stop condition |
| Communication | [sitrep](skills/sitrep/SKILL.md) | Report live status |
| Communication | [tldr](skills/tldr/SKILL.md) | Summarize decision essentials |
| Communication | [recap](skills/recap/SKILL.md) | Recover decisions and open questions |
| Communication | [handoff](skills/handoff/SKILL.md) | Brief a successor |

## Invocation

Name a skill explicitly using your client's syntax. For example, use `$idk`
to explore a vague idea, `$etc` to extend a list or `$goon` to follow one thought.
Use `$srsly` to reconsider a judgment and `$yousure` to verify the underlying facts.

Each package requests manual invocation through
[Claude Code frontmatter](https://code.claude.com/docs/en/skills#control-who-invokes-a-skill)
and [Codex policy](https://developers.openai.com/codex/skills/).
Descriptions stay short for clients that list them. Clients that ignore both
settings may expose the skill or load it automatically. The opening instruction
is an advisory fallback. For strict invisibility, keep packages outside a
client's discovery paths until you verify its behavior.

## Verify

Run `python3 tests/verify_catalog.py` to check the catalog, links, licenses and isolated
package copies. Use the [picker scenarios](tests/picker-scenarios.md) to check behavior
in a client. With the Codex CLI installed, run `python3 -B tests/check_codex_visibility.py`
to check the initial skill list in a disposable home. See [history](docs/HISTORY.md) for provenance and [LICENSE](LICENSE) for terms.

## Related catalogs

Each catalog works independently.

| Catalog | Use | Install |
| --- | --- | --- |
| [arrangement-skills](https://github.com/jcosta33/arrangement-skills) | Repeatable procedures for design, review and coordinating agents. | `npx skills add jcosta33/arrangement-skills -g` |
| [corpus-skills](https://github.com/jcosta33/corpus-skills) | Durable Markdown specs, audits, research and campaign plans. | `npx skills add jcosta33/corpus-skills -g` |
