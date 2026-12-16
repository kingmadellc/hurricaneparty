# HURRICANE PARTY continuity

> **Build 8 follows the Build 7 playtest.** On the build machine, resolve the current handoff from main in a separate checkout. Treat Archives, old briefs, concept sheets and past playtests as context. Where the owner has revised a choice, update the active guide, its affected links and the reference manifest in the same PR. Preserve older decisions. A clean PR establishes repository state only. Verify the packaged game separately.

Read the [current build handoff](Design/Build8/README.md) and [live canon](Design/HURRICANE-PARTY-Canon.md) before content edits, then the relevant [records](Records/), the historical progress.md and DECISIONS.md, Design/Plan.md and Factory/FACTORY.md. The first gate is owner approval of the plan. No M0 implementation before then. In this public engineering shell, no game change before Factory Zero passes, except its isolated proof fixture. The owner runs a separate private playable track in parallel. Follow the actual project’s instructions there. Keep the public checkout separate from the game and never replace the working playable with this shell.

Keep dated evidence and gaps in the PR’s own record. Never rewrite a decision. Append a superseding ID with reason and owner. Propose canon changes first. Keep partner material, private source, raw telemetry, secrets, sealed tests and licensed binaries outside this public repository. Use a common exclusive media lease for capture, render and GPU QA.

Freeze tests and predictions before implementation. Stop and re-plan on failure. Builder writes only its side of Review/builder, a fresh independent reviewer writes Review/reviewer. Only mutually checked artifacts enter Review/shared. Separate implemented, automated, captured visual and human evidence. Follow the factory gates even for tools. Ask the owner before accounts, spending, publishing, visibility changes or deletion.

## Pull requests and dates

- Use `<ID> · <Sentence-case summary>`. Give each PR one ID and one middle dot with a space on each side. Omit colons and em dashes. Examples include `CR-010 · Wordmark round 2, four surfboard I studies` and `M0-004 · Read-only worker preflight with frozen checks`.
- Choose the next unused three-digit number within the relevant series. Use `CR-###` for creative work, `M0-###` for Factory Zero and `OPS-###` for operations. Check open and closed PRs, reserved IDs, factory cards and the [creative index](Design/Creative-Index.md) before assigning one. Keep skipped and superseded IDs retired. CR-011 is permanently skipped. GitHub assigns PR numbers independently.
- Apply exactly one area label when opening a PR, including drafts. Use `creative` for CR and `factory` for M0 or OPS. Use GitHub for live PR status. Record creative selections, superseded work and open questions in the PR’s own record.
- Record all dates as `YYYY-MM-DD` in `America/Los_Angeles`, including during daylight saving time. Convert timestamps before taking the date. Start each decision with `YYYY-MM-DD · ID · `. Correct historical dates by appending a dated note.

## Records for each PR

Give each PR one new folder under `Records/` named for its full title ID, including any revision suffix. The folder is editable within the draft and immutable once merged. To correct a merged entry, use a new ID or revision and link to the entry it supersedes.

- Start `README.md` with `YYYY-MM-DD · ID · Summary`. Include evidence, remaining gaps and links to the PR and supporting files. For creative work, identify the selected artifact and distinguish direction from clearance.
- Add `decisions.md` for new decisions. Use one dated entry per line. Keep distinct decisions even if their IDs match. Link to decisions already recorded elsewhere.
- Add `assets.md` for asset provenance, including private proof hashes. Changes to non-Markdown files under `Art/` require this register. Keep private files out of Git.

The existing `progress.md`, `DECISIONS.md`, `Art/ASSET_LEDGER.md` and `Design/Creative-Index.md` are historical snapshots. Leave them unchanged. Browse the [record folders](Records/) or run `python3 .github/scripts/record_index.py` for a linked index in the ignored `.local/Records.md`. Never commit a generated rollup.
