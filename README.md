# Jam skills

Give your agent a short cue for the conversation you want. Use `$idk` when you have
a hunch, `$riff` when an idea has promise, or `$whynot` when you want someone to
argue the other side.

![One conversation moves from defining a CSV export to exploring a row preview, challenging the cost and deciding to keep filters but defer the preview.](docs/overview.svg)

## Try a cue

Each cue works on its own. Name it explicitly using your client's syntax.

| When you're thinking… | Try… |
| --- | --- |
| I know the problem, but the idea is fuzzy. | `$idk People keep copying rows out of reports. What do they need?` |
| There's something here worth exploring. | `$riff Show how many rows will be exported before I click.` |
| I want the strongest objection. | `$whynot Argue against adding that preview.` |
| I doubt the conclusion. | `$srsly Reconsider your recommendation to defer the preview.` |
| I doubt the premise. | `$yousure Does counting rows actually require a second query?` |

## Install

Install the catalog globally or pick one skill.

```sh
npx skills add jcosta33/jam-skills -g
npx skills add jcosta33/jam-skills --skill wdyt -g
```

## Catalog

| I want to… | Choose a skill |
| --- | --- |
| Understand | [wdym](skills/wdym/SKILL.md) clarify a phrase · [fanout](skills/fanout/SKILL.md) inspect without editing · [eli5](skills/eli5/SKILL.md) start from first principles · [sowhat](skills/sowhat/SKILL.md) explain the impact |
| Develop an idea | [idk](skills/idk/SKILL.md) find the shape · [etc](skills/etc/SKILL.md) extend a list · [riff](skills/riff/SKILL.md) explore an idea · [whatif](skills/whatif/SKILL.md) change a premise |
| Compare options | [orelse](skills/orelse/SKILL.md) find alternatives · [steelman](skills/steelman/SKILL.md) make the best case · [whynot](skills/whynot/SKILL.md) argue against |
| Get a judgment | [wdyt](skills/wdyt/SKILL.md) assess a proposal · [secondopinion](skills/secondopinion/SKILL.md) seek a blind second opinion · [gaps](skills/gaps/SKILL.md) find omissions |
| Take another look | [srsly](skills/srsly/SKILL.md) reconsider · [stepback](skills/stepback/SKILL.md) rethink the approach · [yousure](skills/yousure/SKILL.md) verify claims |
| Move forward | [whatsnext](skills/whatsnext/SKILL.md) choose the next step · [catchup](skills/catchup/SKILL.md) refresh and resume · [onward](skills/onward/SKILL.md) continue to the agreed stopping point |
| Catch up | [sitrep](skills/sitrep/SKILL.md) check live status · [tldr](skills/tldr/SKILL.md) get the essentials · [recap](skills/recap/SKILL.md) recover decisions · [handoff](skills/handoff/SKILL.md) brief a successor |

<details>
<summary>How manual invocation works across clients</summary>

Each package requests manual invocation through
[Claude Code frontmatter](https://code.claude.com/docs/en/skills#control-who-invokes-a-skill)
and [Codex policy](https://developers.openai.com/codex/skills/).
Descriptions stay short for clients that list them. Clients that ignore both
settings may expose the skill or load it automatically. For strict invisibility,
keep packages outside a
client's discovery paths until you verify its behavior.

Each package includes its own instructions and MIT license.

</details>

## Verify

Run `python3 tests/verify_catalog.py` to check the catalog, links, licenses and isolated
package copies. Use the [picker scenarios](tests/picker-scenarios.md) to check behavior
in a client. With the Codex CLI installed, run `python3 -B tests/check_codex_visibility.py`
to check the initial skill list in a disposable home. See [history](docs/HISTORY.md) for provenance and [LICENSE](LICENSE) for terms.

## Related catalogs

Each catalog works independently.

| Catalog | Use | Install |
| --- | --- | --- |
| [composition-skills](https://github.com/jcosta33/composition-skills) | Repeatable procedures for design, review and coordinating agents. | `npx skills add jcosta33/composition-skills -g` |
| [corpus-skills](https://github.com/jcosta33/corpus-skills) | Durable Markdown specs, audits, research and campaign plans. | `npx skills add jcosta33/corpus-skills -g` |
