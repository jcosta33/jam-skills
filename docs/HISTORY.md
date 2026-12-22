# History and decisions

These skills derive from the MIT-licensed [jcosta33/skills](https://github.com/jcosta33/skills)
catalog at commit `00c895500cf43fe0731b123c8f46123eaeceb46e`. Copyright and license are
preserved in [LICENSE](../LICENSE). Historical records remain in the original repository:

- [Decision archive](https://github.com/jcosta33/skills/tree/00c895500cf43fe0731b123c8f46123eaeceb46e/docs/adrs), including [manual-only skills](https://github.com/jcosta33/skills/blob/00c895500cf43fe0731b123c8f46123eaeceb46e/docs/adrs/0014-every-skill-manual-only.md), [micro-skill revisions](https://github.com/jcosta33/skills/blob/00c895500cf43fe0731b123c8f46123eaeceb46e/docs/adrs/0013-micro-skill-revisions-from-research.md), [WDYT proposal scope](https://github.com/jcosta33/skills/blob/00c895500cf43fe0731b123c8f46123eaeceb46e/docs/adrs/0016-wdyt-judges-any-open-proposal.md), and [second-pass evaluation](https://github.com/jcosta33/skills/blob/00c895500cf43fe0731b123c8f46123eaeceb46e/docs/adrs/0010-skills-measured-as-second-passes.md).
- [Sources](https://github.com/jcosta33/skills/blob/00c895500cf43fe0731b123c8f46123eaeceb46e/docs/sources.md) and [evaluation archive](https://github.com/jcosta33/skills/tree/00c895500cf43fe0731b123c8f46123eaeceb46e/evals).
- Proposal-gate records: [handoff](https://github.com/jcosta33/skills/blob/00c895500cf43fe0731b123c8f46123eaeceb46e/evals/proposal-gate/items/handoff.json), [onward](https://github.com/jcosta33/skills/blob/00c895500cf43fe0731b123c8f46123eaeceb46e/evals/proposal-gate/items/onward.json), [rearm](https://github.com/jcosta33/skills/blob/00c895500cf43fe0731b123c8f46123eaeceb46e/evals/proposal-gate/items/rearm.json), [sitrep](https://github.com/jcosta33/skills/blob/00c895500cf43fe0731b123c8f46123eaeceb46e/evals/proposal-gate/items/sitrep.json), with [results and methods](https://github.com/jcosta33/skills/tree/00c895500cf43fe0731b123c8f46123eaeceb46e/evals/proposal-gate).
- [Second-pass handoff item](https://github.com/jcosta33/skills/blob/00c895500cf43fe0731b123c8f46123eaeceb46e/evals/second-pass/items/handoff.json) and [results and methods](https://github.com/jcosta33/skills/tree/00c895500cf43fe0731b123c8f46123eaeceb46e/evals/second-pass).

## Migration decisions

This catalog groups twelve operations by purpose in documentation while retaining flat,
standalone packages and explicit invocation. Material owner decisions use evidence and existing
authority first, then parent routing and a native picker; missing picker capability leaves an exact
pending decision. The rules are repeated in affected packages so single-package installs work.
Advice is not execution authority. These decisions supersede conflicting source instructions;
the linked original records are unchanged. Links document provenance and are not runtime dependencies.

## Motif skills

The repository moved from `atomic-skills` to `motif-skills` to reflect the small, reusable tasks in this catalog. Skill IDs and invocation rules stay the same.

## Conversational exploration and verification

Added explicit prompts for developing, challenging and summarizing ideas.
Moved the claim audit from Arrangement's `bulletproof` to Motif's `yousure`
because its entire result is a conversational evidence check. The original
procedure and MIT attribution are preserved.

Keep a short description for installer compatibility and a named invocation
guard in the body. Native controls govern selection where supported. Short
descriptions only reduce metadata exposure in other clients.

## Jam skills

The catalog moved from `motif-skills` to `jam-skills` to name the activity of
exploring ideas together. The `goon` skill became `riff` and now explores creative
connections and variations while preserving the original intent.

## Short cues and native invocation controls

`advisor` became `secondopinion`, `rearm` became `catchup` and `scout` became
`fanout`. The Section Lead now checks for shortcuts and unrelated changes
during inspection, so Jam retired `proper`.

This replaces the earlier body guard. Clients select a skill before reading its
instructions. Keep the description short, set both native controls and start
the body with the task. Clients that ignore those controls may still suggest skills.

## Model choice for second opinions

`secondopinion` chooses the advisor's model by the difficulty of the decision and
never selects the host's top tier unless the user asks. A GitHub workflow now runs
the catalog check on pull requests and on main.

## Shorter rules for asking

The skills that may ask a question now carry a short version of the decision rules:
check the evidence first, then a picker with three to five options and a rationale for each. The
full version is `consult` in composition-skills, which can start on its own.

## So far

`recap` became `sofar`, because Claude Code has its own `/recap` command.

## Second audit

`stepback` rebuilds only when the user picks that option, and keeps the old version
recoverable. `sitrep` gives an ETA only when there is a basis for one.

## Handoffs from the record

`handoff` now writes from the record instead of condensing an earlier summary, and copies
limits, holds and permissions word for word. Two 2026 preprints prompted this:

- [Agents Cannot Hand Over What They Have Not Yet Understood](https://arxiv.org/abs/2611.18642).
  Eight agents in a row each inherited a 300-character note. With gpt-6.1-sol on 56 small game
  worlds, writing each note from the full record scored 4.16 of 5, against 3.77 when each writer
  saw only the note before it. One agent that kept its whole history scored 4.41.
- [Facts Without Rules](https://arxiv.org/abs/2608.29028). In 36 synthetic scenarios, squeezing a
  handoff to 25 words kept nearly all the facts but only about 57% of the markers saying how they
  may be used. Vague wording leaked in 73% and 50% of cases on two models. Explicit limits kept
  leaks under 15%.

Both used synthetic tasks. Applying them to coding handoffs is our inference, and the changed
skill has not been tested.
