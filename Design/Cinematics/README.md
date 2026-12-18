# Cinematics · Step 1 lock

2026-12-17 · CR-018 · The opener shot list is locked. Step 2 consumes it. No Blender or Unreal scene is opened by this folder.

[Shot list](cs01_opener_shotlist.json) · [Roadmap](../AAA-Cutscenes-and-Multi-Region-Roadmap.md) · [Record](../../Records/CR-018/README.md)

## What is locked

`cs01_opener_shotlist.json` is Cutscene #1, **The Opener**.

| Field | Lock |
|---|---|
| Picture | 1920×1080, 60 fps, 52.0 s, 3,120 frames |
| Shots | `CS01_S01` through `CS01_S07` |
| Frames | Inclusive. Frame N covers `[N/60, (N+1)/60)`. The next shot starts at `frame_end + 1`. |
| Times | `t_start_s` inclusive, `t_end_s` exclusive |
| Phase 0 picture | `CS01_S06` and `CS01_S07`, frames 2520–3119, 10.0 s |
| Match-cut | Last 80 ms, `t = 51.92` to `52.0`, into `Ride::reset()` tick 0 |

Dialogue, lenses, and the three 1.0 s snaps inside `CS01_S04` are in the JSON. Change them with a new record. Do not nudge a frame in the DCC and call the list still locked.

## How Step 2 reads the file

Step 2 builds **one** master scene on MattAW and instances every shot from this list. The host is Blender 5.2.5 EEVEE Next or UE 5.8.4 Sequencer. Both read the same JSON. Neither gets a second lighting setup.

1. Parse the file with a JSON reader. Reject the scene if `format.total_frames` is not 3120 or `format.fps` is not 60.
2. Create one timeline of 3,120 frames at 60 fps. Place a marker at each shot's `frame_start` named with `shots[].id`.
3. Parent cameras, rain, the golden-teal storm rig, rim lights, and shake to that one scene. Shot markers switch constraints and acting. They do not open a new file.
4. Bind Rae to the private `Rae-10.blend` controls named in `cast_rigs`: eye contact, wind blink, asymmetric smile, eye dart. The blend stays on MattAW. It does not enter this repository.
5. Lay scratch VO on `vo[].line` at the shot's `t_start_s`. Frankie stays a radio source. Jo is on camera.
6. Start `mx_surf_punk` at 7.0 s / frame 420. 164 BPM is the cutscene stem.
7. For `CS01_S04`, cut the three snap zooms on `beats[]`. The orbit is one camera. The snaps are inserts inside the same shot.
8. On `CS01_S07`, hold the matched FOV, water height, and yaw across `match_cut_handoff_spec`. The simulation does not advance during those 80 ms.

Phase 0 renders only the shots with `vertical_slice_poc: true`. Hide or mute `CS01_S01`–`CS01_S05` for that pass. The 10.0 s picture is the lock. Leader, handles, and a review slate sit outside the 3,120 frames and are why the roadmap still says a 15 s slice.

## What this folder does not do

- It does not amend [live canon](../HURRICANE-PARTY-Canon.md) or the Build 7 pier-start rule.
- It does not add a video decoder, a `FirstPrint/` source file, or a `.blend`.
- It does not authorize an install, a purchase, or a public clip.
- It does not lock `cs02`–`cs07`. Those ids are reserved in the roadmap table with duration 0 until each gets its own shot list.

## Check the lock

From the repository root:

```bash
python3 -m json.tool Design/Cinematics/cs01_opener_shotlist.json >/dev/null
python3 - <<'PY'
import json
doc = json.load(open("Design/Cinematics/cs01_opener_shotlist.json", encoding="utf-8"))
shots = doc["shots"]
frames = sum(s["frame_count"] for s in shots)
assert frames == doc["format"]["total_frames"] == 3120
assert abs(sum(s["duration_s"] for s in shots) - 52.0) < 1e-9
for prev, shot in zip(shots, shots[1:]):
    assert shot["frame_start"] == prev["frame_end"] + 1
    assert shot["frame_count"] == shot["frame_end"] - shot["frame_start"] + 1
    assert shot["frame_count"] == int(round(shot["duration_s"] * doc["format"]["fps"]))
print("cs01 lock ok", frames, "frames")
PY
```
