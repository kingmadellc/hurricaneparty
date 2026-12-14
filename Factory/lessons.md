# Factory lessons

## 2026-12-13 · OPS-001 · Repository hygiene

The 15 open drafts used three inconsistent title formats. The missing CR-011 entry made GitHub creation order look like assignment order. UTC stamps also put two late Pacific decisions on the following day. The checkout and fixture workflows did not inspect PR titles or decision dates.

The [hygiene workflow](../.github/workflows/hygiene.yml) runs on PR creation, edits, reopening, new commits and transition to ready for review. It checks the ID and separator, rejects a second ID, colons and em dashes, and reports line numbers for malformed or impossible calendar dates in DECISIONS.md. A title edit alone reruns the job. Run the same checks locally from the repository root.

```sh
python3 -m unittest discover -s .github/scripts
PR_TITLE='OPS-001 · Repository hygiene and PR conventions' python3 .github/scripts/hygiene.py
```

A valid date cannot reveal the writer’s timezone. Convert the event to America/Los_Angeles before recording its date. Reviewers check the area label and ID availability against the [creative index](../Design/Creative-Index.md), factory cards and PR history. Reserve skipped IDs explicitly. Propose one disposition per open PR and obtain the owner’s approval by name.
