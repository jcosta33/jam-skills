# Maintaining this catalog

Keep every skill independently installable in `skills/<id>/`, with its folder name as its ID.
All skills are explicit-only: retain `disable-model-invocation: true` and
`allow_implicit_invocation: false`, and require invocation by name. Keep instructions portable,
short, and bounded by an observable stopping condition. Keep the README catalog current.

For a material owner decision, consult evidence and existing authority first; route unresolved
choices with evidence, alternatives, consequences and a recommendation through active parents.
Only the highest active participant opens a native picker, with the recommendation first and free
text allowed. Avoid duplicate questions and continue independent authorized work. If unavailable,
route to a capable parent or report the exact pending decision; never infer approval from silence.
Maintain applicable decision instructions in each individual skill rather than a shared dependency.

Run `python3 tests/verify_catalog.py` and `git diff --check` for catalog changes. Check the
motivating behavior and report the evidence and limits. Preserve historical records and record new
decisions separately in `docs/HISTORY.md`.
