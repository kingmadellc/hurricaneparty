# Factory Zero · proposed operating design

Purpose: make a claim reproducible from a card, a build and a replay. This is a design. Nothing here is installed.

## Ownership and execution

| Worker | Host and least privilege | Deliverable |
|---|---|---|
| Producer | Private queue service, metadata only | Dedupe requests, assign card ID, dependency, priority and lease |
| Test author | Clean isolated worker before builder access | Red acceptance fixture and frozen open test digest |
| Gameplay and tuning builders | Disposable Windows UE worktrees, scoped candidate branch | C++ or one data diff and builder evidence |
| Art Pipeline | Windows Blender and editor worker, no publishing rights | Export, import, collision, LOD, material and ledger checks |
| Bot runner | Parallel CPU workers, network off | Seed partitions, trace hashes and minimized failures |
| Perf Sentinel | Dedicated Windows GPU station and later each authorized console | Cold and warm timings, PIX and Insights references, capture |
| Player analyst | Private redacted store, no raw identity export | Findings linked to consented sessions and regression proposals |
| Factory Engineer | Tool-only worktree | Root cause, benchmark and improvement card |
| Reviewer | Fresh independent session, clean checkout, no builder writes | Reproduction, counterexample and signed disposition |
| Gatekeeper | Protected trusted coordinator, no model, no candidate code execution | Validate attestations and owner approvals for exact SHA |
| Holdout custodian | Owner-controlled separate service | Signed aggregate verdict only |

No public pull request runs on a persistent privileged runner. Promote a reviewed source digest to an ephemeral worker with no partner secrets. Keep licensed SDKs, logs and builds on access-controlled storage. Owner authorizes runner setup, protection and named reviewers. Until enforced, merge stays manual and blocked on missing evidence.

## Product loop · each change

1. Register immutable card revision with hypothesis, owner, canon version, affected flag, rollback, one primary metric, predicted delta and probability of a specific binary outcome, budgets, risk, frozen criteria and human gates. Example proof: moving gravity to data preserves every checkpoint hash, p=.95. Measure zero deltas and score the outcome.
2. Queue by dependencies then priority then age. One lease per card and base SHA. Expired leases quarantine partial output. Independent test author demonstrates failure on base or a deliberately broken fixture for equivalence. Pin tests, runner image, seed set, content hash and thresholds before granting builder a branch. Bootstrap M0 with manually witnessed tests and signed manifests, then replay them through the completed pipeline.
3. Compile warnings-as-errors. Validate schema migrations, flags off/on, assets and licenses. Run headless fixed inputs and noisy policies in parallel. Join by scenario ID. Compare replay digests, frame summaries, soft locks, score and expected effects. Serialize GPU and media work under one leased lock. Store original uncut capture and traces privately with SHA-256 references.
4. Builder files Review/builder/<card> with implementation, named automatic results, inspected captures, human gaps, prediction error and three weaknesses. A fresh reviewer reproduces from clean state, probes a negative case and writes Review/reviewer/<card>. A disagreement returns to diagnosis. Both accept before promotion to Review/shared. New commits invalidate signatures.
5. Require green open suite, sealed pass, performance, provenance, reviewer and applicable owner signatures. Human approval for feel, eye choice, voice and art even on data-only edits. Reject or requeue failures with replay and reason. Merge only against the tested base. Advance last-verified pointer atomically after identical post-merge checks. Keep previous artifact runnable and flag off by default.

## Isolation and bounded execution

Keep Holdout/ on a private custodian volume outside Git and CI caches. Independent owner samples unseen seeds, route combinations and noisy timing profiles stratified like open tests. Builders, reviewers and agents cannot list it or see logs. A trusted driver streams one tick at a time to an isolated binary with no files shared, outbound network, durable logs or filesystem writes. Measure externally. One evaluation per reviewed digest, throttle related retries by card lineage. Return signed pass/fail and delayed pooled gap only. Audit read denials and a deliberate canary leak attempt with dummy material before enabling. If the open minus sealed success gap grows across two comparable batches, freeze tuning and ask owner to review sampling. Never train on hidden traces.

Proposed Factory/budgets.json fields per loop below. Owner sets signed ceilings. Missing policy, uncertain pricing or unavailable meter denies launch.

| Loop / window | CPU core hours | GPU hours | API USD | Iterations | Wall minutes |
|---|---:|---:|---:|---:|---:|
| Product / card lineage | 8 | 1 | 0 | 5 | 120 |
| Player / intake batch | 2 | 0 | 0 | 2 | 30 |
| Factory / week | 6 | 1 | 0 | 3 | 90 |

These assume owned compute and existing sessions. Paid agents require approval first. Reserve worst-case tokens, compute and elapsed time transactionally before dispatch, including retries and child jobs. Enforce OS quotas and provider limits. Heartbeat every 10 s, expire after 30 s, cancel siblings on exhaustion, preserve evidence and report remaining work. Proposed single command `factory stop` sets a durable global inhibit, revokes leases and merge capability, cancels queued/running CI and local process trees, fences late uploads and pins consumers to last verified. Test during build and promotion. Resume only after owner review. Never erase work or rewrite Git.

## Player loop · each session batch

Local owner sessions first, then approved private Playtest, then retail. Default offline. Obtain purpose-specific consent before upload. No child telemetry in family tests. Schema v0 includes random session ID, build, hardware class, scenario, config, flags, seed, input ticks, event, state hash, timings, feedback marker, consent version and expiry. No voice, account names, addresses or free-form personal data. Encrypt in transit and at rest. Restrict replay access. Reject invalid schema, duplicate IDs and broken hashes. Proposed review at 30 days for raw evidence and 90 for aggregates. Track holds, exports and backups separately. Owner handles deletion and consent withdrawal.

Bind intake to registered build and independently observed launch, controls, observableState, isolatedReset, boundedJourney and evidenceCapture. Require cold start, input response, bridge snapshot, two identical resets, timed pickup-to-bank and matching trace plus capture. Reject a missing artifact or mismatched ID. Group failures by first divergent tick and state. Each finding links evidence, frequency, severity, reproduction, proposed red test and card within one cycle. For taste reports retain the human question beside a measurable proxy. Randomize approved cohorts by persistent assignment and compare matched difficulty and hardware, report uncertainty. Never automatically publish or enroll.

## Factory loop · weekly and after failure

Record cause, escape, human intervention, revert reason and prediction residual. On second occurrence block that class until a factory improvement lands. Every tool, instruction or test revision takes its own card through the same gates with before/after measurements on fixed fixtures. Only the owner changes protected criteria, scoring, guardrails or holdout via a new logged decision. At each milestone ship one reviewed improvement and remeasure.

For tuning, back up one versioned file every iteration. Establish variability over three identical evaluations. Change one parameter, compare paired seeds against the frozen baseline. Keep only improvements beyond maximum baseline spread with all guardrails green. Restore prior candidate on regression. Stop after three negligible trials or earlier budget limit. Explore current, drag, style decay or rival aggression. Board changes remain owner-only decisions.

Weekly scorecard by build, hardware and policy: median and p90 card-to-verified time, human minutes/accept, escaped detectable defects/all detectable defects, reverts/merges by cause, runtime p95, inconsistent repeats/identical reruns, pooled open–sealed gap, spend vs caps, owner ratings and trends. Show denominators and unknowns for empty samples. Track haul median, extraction and crash rates separately. Log prediction before outcome, Brier = mean squared probability error by role/category, plus measured numeric delta vs forecast. Publish internally with top lessons and next experiment.

First retro times the gravity card from red fixture to acceptance, counts manual steps and spend, replays ten times, injects one bad default, one denied holdout read and one stop during promotion. Measure detection and halt latency. Candidate improvement: first-divergence report. Compare diagnosis minutes with and without it on matched faults, require identical detection. If ineffective, reject and re-plan.

## Review clarifications · M0

A human-found reproducible escape stays open until a runnable regression fails against the affected build and passes against the fix within one cycle. Preserve subjective judgments with the owner. Freeze median haul, extraction and crash predictions before every balance trial. Score numeric errors and their predeclared probability events separately for all three.

Post-merge sealed verification means checking the custodian signature and identity of the exact tested artifact again. A digest change requires a new review. Test interruption between merge and verification. The last verified pointer remains authoritative until the atomic advance.
