# First Print · the first minute on the board

> **Historical record.** Original greybox experiment only. See [the current first encounter](../Build7/Guide.md#the-first-ride) and [Rae’s wardrobe](../../Records/CR-016/README.md). The original delay of Biscuit and earlier costume have been superseded.

**Working M1 brief** · 2026-12-12 · [Storyboard](https://github.com/kingmadellc/hurricaneparty/blob/86e035204b760291a65f6e1168b227b7682090a1/Art/Concept/cold-open/README.md) · [Original measurements](https://github.com/kingmadellc/hurricaneparty/blob/86e035204b760291a65f6e1168b227b7682090a1/Art/Concept/cold-open/Greybox.md) · [Factory Zero status](../../Review/builder/M0-Restart.md)

**Will a rider who already made the easy exit turn around for a better picture?**

Keep the choice visible from the water. The pink reflection leads through the aisle. Amber bulbs lead up the luggage ramp. The fixed chapel camera photographs either route. After landing, show the rider the actual print while they can still steer back. Give them 35 seconds to decide what to do next.

Use this as the first player-facing scene after Factory Zero passes and the owner releases the stop. Keep the [five handling checks](../Plan.md) for flat water, current, surf break, rail and air. This brief records a proposed experiment. There is no playable scene or fun verdict yet.

## Build only what answers the question

| Beat | What the player sees and controls |
|---|---|
| 0–12 s · Choose | Start moving near the pier in early Surge, outside the season clock. Keep the gym visible. Kip’s gold boat passes on the right. Its wake reaches the foot of the stairs. The rider can stay on water or carve onto the ramp. |
| 12–18 s · Commit | Carry momentum over the rain-wet timber. End water thrust and pumping when the intake clears. Only rain wets the upper deck. A pop is optional. Keep the landing visible through the heart. |
| 18–25 s · Land | The board trips a single shutter at the arch. After stable contact, reveal the real frame as a small inset. No cutaway, full-screen flash or instructions. Keep the motor, contact change and shutter audible. |
| 25–60 s · Decide | The rider can continue toward the gym or turn back. Keep the return lane visible. Rearm after clearing the trigger. A miss leaves the next shot available. |

Use a simple boat proxy, one board, one rider and one fixed camera. Reserve Biscuit, the guitar, cargo, rival AI, seasonal rewards, the album and recorded dialogue for later. Use the current [wardrobe reference](https://github.com/kingmadellc/hurricaneparty/blob/862f62f916045ddc7fc9dc5b31a896d4081f708e/Art/Concept/box-art/README.md) and [Twin Fin](https://github.com/kingmadellc/hurricaneparty/blob/489fb6784c99eacfdf0dce263ef1fe11e3bb9369/Art/Concept/props/README.md) silhouette. Skip the retired waterfall and exposed battery concepts.

## Check the lip before dressing the motel

Start from the storyboard’s 75 m approach, 6 m water bypass, 3.5 m wide ramp rising 2.2 m over 8 m, 4 m wide balcony exit, 6 m wide heart opening with 5 m overhead clearance, and 25 m of landing water. The proposed photo plane sits 4 m beyond the lip.

**The 4 m shot has little margin.** For a point leaving a level balcony at height 2.2 m, entering the ramp at 9 m/s, with gravity 9.81 m/s² and no pop, estimate the horizontal speed by energy conservation. Assume still water at the toe height and ignore board size, pitch and wake lift. Loss here is a fraction of entry kinetic energy. The second row assumes a loss of 10%. Actual friction remains unknown.

| Energy lost | Lip speed | Range to water | At 4 m | At 3.5 m |
|---|---:|---:|---|---|
| 0% | 6.15 m/s | 4.12 m | 13 cm above water | 61 cm above water |
| 10% | 5.45 m/s | 3.65 m | Already landed | 18 cm above water |

Reproduce with `u = sqrt(9² × (1 − loss) − 2gh)`, `range = u × sqrt(2h/g)` and `height(x) = h − g × (x/u)² / 2`. At 4 m the loss allowance is only 2.7% of entry energy. Compare 4 m and 3.5 m with identical inputs and move the arch and camera together. Measure actual board clearance and sightlines. If a clean carve needs a compulsory pop, revisit geometry before adjusting handling. Never add a hidden launch impulse.

## Freeze the tests before implementation

| Pass | Expected evidence |
|---|---|
| Neutral water line | Clear the water aisle and record exactly one 10-point print. |
| Wake-assisted carve, no pop | Exit timber, clear the arch in air, record one 30-point print and land in open water. Log toe speed, lip speed, pitch, contact and clearance at capture. |
| Outside or too slow | Outside earns no print. A weak approach returns to water without trapping the rider or snapping to a rail. |
| Trigger boundary and retry | Replay the same input around the crossing tick. Count one shutter per crossing, zero duplicate prints while overlapping and one new print on a clean return. A reset reproduces the approach. |
| Readability | Repeat at minimum field of view, with one-stick controls and reduced flash. Stop if the camera hides the landing or the inset hides the return. |

**First controller session.** Hand over the controller without describing the arch or offering a reward. Record the first route, whether the player recognized the picture, whether they chose a second pass and what they wanted to try. Report voluntary returns among riders who first took the water exit, with both counts. If no one took that exit, the question remains open. Keep an uncut 60-second capture and frame timings under the project’s media rules. The owner must explicitly call the ride fun before M2.
