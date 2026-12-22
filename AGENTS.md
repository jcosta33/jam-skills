# Maintaining this catalog

Keep every skill independently installable in `skills/<id>/`, with its folder name as its ID
and a byte-identical copy of the root MIT LICENSE inside each package.
All skills are explicit-only: retain `disable-model-invocation: true` and
`allow_implicit_invocation: false`, and require invocation by name. Keep instructions portable,
short, and bounded by an observable stopping condition. Keep the README catalog current.

For a material owner choice or materially unresolved referent, consult applicable instructions,
recorded decisions, sources, tests and observed state; use existing authority first. Send the
nearest active parent evidence, alternatives, consequences and a recommendation. Each active
parent independently checks the evidence, resolves choices evidence can settle within its
authority, and forwards only if still unresolved and material, skipping absent roles. Lower
participants do not ask the user. Only the highest active participant opens a native picker,
with three to five options or as many as it allows, recommendation first, a one-line rationale
for each, and free text allowed. Do not repeat a pending question; continue independent
authorized work where the skill permits. If no picker is available, route to a capable parent or
report the exact pending decision; never infer approval from silence or a default selection.
Keep a short version of these rules in each skill that may ask, rather than a shared dependency.
The full version is `consult` in composition-skills.

Run `python3 tests/verify_catalog.py` and `git diff --check` for catalog changes. Check the
motivating behavior and report the evidence and limits. Preserve historical records and record new
decisions separately in `docs/HISTORY.md`.
