# M0-001 recheck · 6ff98b9

**Accept both targeted fixes.** Both tests in `test_regression.Regression` passed on a clean checkout. Joined tokens `1+2` and `0+3` returned 2 without frames. Tab-separated −1 and 2 produced two frames.

The literal-gravity solution uses a closed-form position and cumulative steering independent of the C++ stepper. At tick 157 free fall reaches a height of 156596 µm, below the rising surface level of 157000 µm, triggering contact. All 240 records matched at gravity 68 and seed 17. Changing gravity to 69 produced 240 differences starting at tick 1.

This verifies the specified trace only. No orchestration, Blender, CI or shared stop and budget enforcement retest. Full M0 approval remains open.
