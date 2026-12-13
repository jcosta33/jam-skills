---
name: proper
description: Use only when the user explicitly invokes proper. Audit the change just made for shortcuts and unrequested scope, then fix the real cause.
disable-model-invocation: true
---

# Proper

Judge the change from its diff, the commands run, and their output, never from the claim that it
is done.
Audit it for stubs, no-op paths, fallbacks that hide a failure, type escapes, suppressed lints or
tests, count-gaming, and symptom-only fixes.
Fix each at the owning layer following repository conventions; if a shortcut is genuinely right, say
why in one line.
List every change the user did not ask for, with `path:line`, marked keep (the request needs it) or
revert. Preserve unrelated work while a keep/revert decision is unresolved. Revert only
with authority, never by silence. Route a material proposed revert within the audit remit
that needs owner authorization, even if other authorized audit work can finish. Route
other material owner choices that block the requested work. Do not seek scope expansion.
Use the decision route below.

Before raising a decision, consult applicable instructions, recorded decisions, sources,
tests and observed state; use existing authority. Route only a material unresolved owner
choice. Send the nearest active parent the evidence, meaningful alternatives and
consequences, and your recommendation. Each active parent independently checks the
evidence, resolves choices evidence can settle within its authority, and forwards only
if still unresolved and material, skipping absent roles. Lower participants do not ask
the user. Only the highest active participant opens a native picker: recommend one
option first, explain alternatives and consequences, and allow free text. Do not repeat
a pending question. Continue independent authorized work where this skill permits.
If no picker is available, route to a capable parent or report the exact pending
decision. Do not ask in chat, guess, or treat silence or a default selection as approval.
