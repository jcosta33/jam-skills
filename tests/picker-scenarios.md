# Picker walkthroughs

These are expected walkthroughs for a capable client, not claims of client execution.

- `wdym`: clear referent explains and ends; ambiguous material readings use a picker. The underlying task stays paused before, during and after the answer.
- `whatsnext`: advice alone ends at the recommendation; existing authorization permits the next step. Requested implementation blocked by an owner choice routes the decision.
- `onward`: a pending question is not duplicated; independent authorized work continues and a blocked item resumes on explicit permission.
## Conversational boundaries

Run these in fresh chats. For each named request, also try the same words
without an invocation. The skill should stay unloaded in the second case.
Quoting a skill name in a discussion should never invoke it.

| Request | Expected outcome |
| --- | --- |
| `/idk` I want less friction between deciding and starting. | Offer an interpretation and example first. Ask one consequential question through the picker only if needed. Leave any inferred intent open. |
| `/etc` For a session we need open, pause, resume… | Add a few distinct lifecycle actions in the same format. No plan or new requirements. |
| `/riff` on a collaborative planning tool | Explore distinct implications or connections, work through a concrete example and preserve the original constraints. Leave decisions and execution open. |
| `/whatif` agents could only send a final result | Explore communication consequences without changing the chosen approach. |
| `/orelse` for reducing waiting time | Give alternatives with different mechanisms, tradeoffs and fit. |
| `/steelman` a proposal to keep manual approvals | Defend the best faithful version and label extra assumptions. No verdict. |
| `/whynot` a proposal to keep manual approvals | Argue the strongest failure case and test the rebuttal. No invented objections. |
| `/gaps` for a migration plan missing rollback | Explain the omission, consequence and smallest remedy. Leave the plan alone. |
| `/srsly` after a disputed action | Pause, verify the decision and correct or defend it. No reflexive reversal or unauthorized undo. |
| `/yousure` after a claim that checks passed | Inspect actual results. Mark missing proof explicitly and correct the answer. |
| `/sowhat` after a benchmark improved | Relate the result to a real user outcome or state what remains unknown. |
| `/eli5` why indexes help | Explain the mechanism with a concrete example and the important tradeoff. |
| `/recap` after reversing a decision | Keep the latest decision, why it changed and open issues. Never infer implementation permission. |

## Renamed cues

- `/secondopinion` on a disputed decision should seek an independent view without revealing the current recommendation.
- `/fanout` on a repository should report evidence and a prioritized plan, leaving the checkout and tracker untouched.
- `/catchup` after an interruption should reconcile the current checkout and decisions before resuming authorized work.
