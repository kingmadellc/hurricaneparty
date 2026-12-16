# HURRICANE PARTY

[Canon](Design/HURRICANE-PARTY-Canon.md) · [Plan](Design/Plan.md) · [Factory](Factory/FACTORY.md) · [Project records](Records/) · [Earlier progress](progress.md)

Factory Zero is in progress. This branch contains a headless engineering fixture and an unverified UE 5.8 project shell. There is no playable build yet.

## Open fixture on Linux

From the repository root with Python 3.11+, g++ with C++20, Blender with FBX and NumPy, and Git LFS:

- Run `python3 Factory/run.py eval` to reserve one local attempt, compile with warnings as errors, check replays and round-trip a marker. Outputs stay under ignored .local/attempt-N. Inspect scorecard.json, replay.jsonl and blender.log.
- Run `python3 Factory/run.py stop` from a second terminal to inhibit launches and interrupt this checkout’s coordinator-managed worker. Leave STOP in place pending owner review. Remote CI jobs require separate cancellation. This is local bootstrap only.
- Run `PYTHONPATH=Factory python3 -m unittest discover Factory/tests -v` for targeted diagnostics. This command cannot issue a pass marker or promote a build.
- Feed the compiled probe a seed and gravity in micrometres per tick squared, e.g. `.local/attempt-1/probe 17 68 < Factory/inputs.log`. Each line supplies an axis (-1, 0, 1) and a positive tick count. Reset by launching a fresh process. One compact JSON snapshot per tick. Compare with Factory/baseline.py. Incomplete output from any failed job is invalid.

## Build standards

Use stable-width arithmetic for simulation, explicit units, ordered state updates and schema-versioned inputs. No engine timing, presentation data or global random streams in authoritative steps. Follow Epic conventions at module boundaries. Keep SDK material, binaries and real telemetry out of Git. LFS covers .blend, .uasset and .umap. Use disposable workspaces for candidate builds.

## Outstanding integration gates

An authorized Windows worker must validate UE 5.8 project generation, Editor and Game targets, local MCP, GDK PC packaging and marker import. Confirm installed plugin IDs on that worker. Run only xbox --skill first, then owner sign-in and a documented read-only JSON query. Keep outputs private. A custodian must independently provision isolated holdout and enforce budget and stop state across workers. No public runner gets that access. See the plan for performance, replay and review gates.
