2026-12-16 · M0-004 · Read-only worker inventory

[PR #3](https://github.com/kingmadellc/hurricaneparty/pull/3) · [Original snapshot](https://github.com/kingmadellc/hurricaneparty/tree/4ba4cf49447fd95de6ca8b5194a675ecef899be7) · [Historical decisions](decisions.md)

[Manual use](../../Factory/README.md#read-only-worker-inventory) · [Builder](../../Review/builder/M0-004.md) · [Independent review](../../Review/reviewer/M0-004.md)

The reviewed diagnostic and frozen tests remain byte-identical. It checks file and tool markers only. This is no evidence of a successful Windows build, playtest, license, or Factory Zero clearance. The original scope and attempt limits remain in the [card](../../Factory/cards/M0-004.json).

## Original progress at submission

2026-12-12 · Owner authorized bounded continuation at no more than five additional attempts and USD 0 additional spend (D005). Prepared [M0-004](https://github.com/kingmadellc/hurricaneparty/blob/4ba4cf49447fd95de6ca8b5194a675ecef899be7/Review/builder/M0-004.md), a read-only worker inventory, in a verified temporary snapshot of `0e760fe`. Tests were authored independently and frozen before implementation: red on the original source, then 8/8 on the first candidate. A [fresh reviewer](https://github.com/kingmadellc/hurricaneparty/blob/4ba4cf49447fd95de6ca8b5194a675ecef899be7/Review/reviewer/M0-004.md) reproduced them and passed 12 additional probes. Actual Windows CLI smoke returned 1 for both unready targets without state changes. Three M0-004 validation sessions used; no coordinator evaluations or hosted jobs launched. PR #2 is merged, but Factory Zero's target, enforcement, custodian, promotion and human gates remain open. No gameplay or art started; publication approval pending.

2026-12-12 · Owner approved publication of M0-004. Opened [draft PR #3](https://github.com/kingmadellc/hurricaneparty/pull/3) with the reviewed patch at `3a899c0`. Verified all ten published files against the approved snapshot and all other upstream blobs unchanged. Append-only notes record this approval; implementation and frozen test bytes are unchanged. The PR remains draft and unmerged. No further evaluations launched; full M0 remains open.
