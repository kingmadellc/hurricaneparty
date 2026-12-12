"""Independent analytic solution for seed 17 and literal gravity 68 um/tick²."""
def literal():
    # At tick 156 free fall leaves 167272 um above datum, at 157 only 156596.
    # The rising surface first supports the marker at tick 157.
    for t in range(1, 241):
        axis = 0 if t <= 120 else 1 if t <= 150 else -1
        steering = max(0, min(30, t - 120)) - max(0, t - 150)
        yield dict(tick=t, seed=17, axis=axis,
                   x_um=1000*steering + 517*max(0, t - 156),
                   z_um=max(t*1000, 1000000 - 34*t*(t+1)),
                   vz_um_tick=-68*t if t < 157 else 0, water_um=t*1000,
                   current_um_tick=517, contact=t >= 157)
