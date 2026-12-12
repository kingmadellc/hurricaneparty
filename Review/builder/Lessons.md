# M0 engineering lessons

- Discovery failed when the subprocess lost the module search path. Set PYTHONPATH in the evaluator and test from the repository root.
- A compiler stream can split a joined sign into two integers. Validate complete tokens. Reviewer counterexample now runs in test_separator.
- A frozen digest alone could preserve a bad initial result. The analytic oracle compares every tick and reports the first difference. The reviewer independently observed 240 mismatches for gravity 69 starting at tick 1.
- The first hosted Blender failure hid its traceback. Print Blender diagnostics on failure and install NumPy explicitly. Do not infer root cause from return code alone.
- Shared cap enforcement is missing. Account for local and CI attempts together manually and suspend this batch at five. Require trusted persistent coordination before unattended execution.

- 2026-12-12 · M0-004: a Visual Studio directory and a UE descriptor do not establish a usable Windows worker. Report executable and explicit version/header markers separately from build and runtime evidence. Keep inventory read-only so a missing worker can be diagnosed without launching an evaluation or invoking Xbox CLI.
