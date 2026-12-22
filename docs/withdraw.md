# Withdrawal process

On a credible bad-entry report (SECURITY.md): identify affected
entries via `docs/data/by-source.json` (source id -> entry ids) or
catalog `sources`, verify against the upstream advisory, remove the
entry directory, hand-delete its two catalog table rows, regenerate
with gen_catalog (slices rebuild automatically), and record the
withdrawal reason in the commit message. Never rewrite history.
