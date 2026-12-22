# Jam skills

Jam gives you short cues to steer an agent mid-conversation. Keep the same
idea on the table and ask the agent to develop it, challenge it or make a
recommendation. Each cue works on its own.

![For the same thread muting proposal, idk clarifies intent, riff suggests a variation, whynot identifies a risk and wdyt recommends a first version.](docs/overview.svg)

## Try a cue

Start a skill by name, such as `/wdyt` in Claude Code or `$wdyt` in Codex. Once
you've discussed an idea, a cue on its own can refer to the conversation so far.

| If you’re thinking… | Try… | What you get back |
| --- | --- | --- |
| Is there another way? | `/orelse` | Alternatives with different tradeoffs. |
| What did we overlook? | `/gaps` | Missing pieces, why they matter and how to address them. |
| I doubt that recommendation. | `/srsly` | A fresh look at the reasoning and a correction or defense. |
| Is that claim actually true? | `/yousure` | A check of the underlying claims against sources or commands. |
| What did we decide? | `/sofar` | Decisions, reasons and open questions. |

## Install

Install the catalog globally or pick one skill.

```sh
npx skills add jcosta33/jam-skills -g
npx skills add jcosta33/jam-skills --skill wdyt -g
```

Run `npx skills update -g` later to get new versions.

## Catalog

| I want to… | Choose a skill |
| --- | --- |
| Understand | [wdym](skills/wdym/SKILL.md) clarify a phrase · [fanout](skills/fanout/SKILL.md) inspect without editing · [eli5](skills/eli5/SKILL.md) start from first principles · [sowhat](skills/sowhat/SKILL.md) explain the impact |
| Develop an idea | [idk](skills/idk/SKILL.md) find the shape · [etc](skills/etc/SKILL.md) extend a list · [riff](skills/riff/SKILL.md) explore an idea · [whatif](skills/whatif/SKILL.md) change a premise |
| Compare options | [orelse](skills/orelse/SKILL.md) find alternatives · [steelman](skills/steelman/SKILL.md) make the best case · [whynot](skills/whynot/SKILL.md) argue against |
| Get a judgment | [wdyt](skills/wdyt/SKILL.md) assess a proposal · [secondopinion](skills/secondopinion/SKILL.md) seek a blind second opinion · [gaps](skills/gaps/SKILL.md) find omissions |
| Take another look | [srsly](skills/srsly/SKILL.md) reconsider · [stepback](skills/stepback/SKILL.md) rethink the approach · [yousure](skills/yousure/SKILL.md) verify claims |
| Move forward | [whatsnext](skills/whatsnext/SKILL.md) choose the next step · [catchup](skills/catchup/SKILL.md) refresh and resume · [onward](skills/onward/SKILL.md) continue to the agreed stopping point |
| Catch up | [sitrep](skills/sitrep/SKILL.md) check live status · [tldr](skills/tldr/SKILL.md) get the essentials · [sofar](skills/sofar/SKILL.md) recover decisions · [handoff](skills/handoff/SKILL.md) brief a successor |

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

## Related projects

Each project works independently.

| Project | Use | Install |
| --- | --- | --- |
| [composition-skills](https://github.com/jcosta33/composition-skills) | Repeatable procedures for design, review and coordinating agents. | `npx skills add jcosta33/composition-skills -g` |
| [corpus-skills](https://github.com/jcosta33/corpus-skills) | Durable Markdown specs, audits, research and epics. | `npx skills add jcosta33/corpus-skills -g` |
| [tracks-cli](https://github.com/jcosta33/tracks-cli) | A CLI that takes a change from an isolated Git worktree through review to merge. | [Build from source](https://github.com/jcosta33/tracks-cli#build-and-set-up) |
