"""Top-down coordinates. The blade stays edge-on for every lift and press."""

import math

ENDS = (
    1.0,
    2.84,
    4.84,
    7.28,
    9.46,
    11.52,
    13.49,
    15.38,
    17.19,
    18.94,
    20.63,
    22.27,
    23.87,
    25.41,
    27.0,
)
STARTS = (1.0, 3.0, 5.0) + ENDS[3:-1]
BEATS = tuple(zip(STARTS, ENDS[1:]))
assert len(BEATS) == 14


def smooth(a, b, x):
    v = max(0.0, min(1.0, (x - a) / (b - a)))
    return v * v * v * (v * (6.0 * v - 15.0) + 10.0)


def offset(d, s, n, t):
    return (d[0] * s + n[0] * t, d[1] * s + n[1] * t)


def meter(i):
    if i < 2:
        return 1, 0.5, 0.43
    if i < 4:
        return 2, 0.288, 0.424
    return 4, 0.195, 0.61 / 3


def strikes(i):
    begin, end = BEATS[i]
    count, first, period = meter(i)
    return [begin + (first + period * j) * (end - begin) for j in range(count)]


def grid(stage, bounds):
    """Retain the first cuts and fit the final tile pitch to a non-square image."""
    size = max(bounds)

    def divisions(depth, half):
        n = 1 << depth
        if n <= 8 or size == half:
            return n
        # Every band still begins and ends on a seam.
        return max(8 + 4 * (depth - 3), 4 * round(n * half / (4 * size)))

    return divisions((stage + 1) // 2, bounds[0]), divisions(stage // 2, bounds[1])


def motion(t, bounds):
    for i, (start, end) in enumerate(BEATS):
        if t < start:
            return {"stage": i, "playing": 0}
        if t >= end:
            continue
        u = (t - start) / (end - start)
        drops, first, period = meter(i)
        beat = (u - first) / period
        nearest = max(0, min(drops - 1, math.floor(beat + 0.5)))
        phase = beat - nearest
        normal, tangent = (
            ((1, 0), (0, 1)),
            ((0, 1), (-1, 0)),
            ((-1, 0), (0, -1)),
            ((0, -1), (1, 0)),
        )[0 if i == 0 else 1 if i == 1 else (i - 2) % 4]
        reach = bounds[i % 2]
        pieces = grid(i + 1, bounds)[i % 2]
        spacing = (2.0 if (pieces // drops) % 2 else 4.0) * reach / pieces
        step = 2.0 * reach / drops
        # The centreline of one new split per band; adjacent fine cuts develop
        # locally in a short ripple, never before a knife has landed.
        first_line = -reach + 0.5 * step
        if spacing < step:
            first_line -= 0.5 * spacing
        line = first_line
        axial = -950.0
        if i < 2:
            # Set on the centreline from off screen while raised, then descend
            # with no xy travel. Lift fully before withdrawing along the spine.
            rest = (1080.0, 1920.0)[i] + 315.0
            axial += (rest + 950.0) * (1.0 - smooth(0.0, 0.315, u) + smooth(0.696, 1.0, u))
        else:
            # Move only between vertical strokes, with the blade above the gel.
            edge = (1920.0, 1080.0)[i % 2] + 435.0
            enter = 1.0 - smooth(0.0, first - 0.27 * period, u)
            leave = smooth(1.0 - first + 0.27 * period, 1.0, u)
            index = sum(smooth(j + 0.25, j + 0.75, beat) for j in range(drops - 1))
            line += step * index
            line += (-edge - first_line) * enter + (edge - first_line - step * (drops - 1)) * leave
        drop = smooth(-0.439, -0.01, phase) * (1.0 - smooth(0.06, 0.445, phase))
        lift = 1.0 - drop
        base = offset(tangent, axial, normal, line)
        return {
            "stage": i,
            "playing": 1,
            "drops": drops,
            "beat": beat,
            "tangent": tangent,
            "normal": normal,
            "origin": base,
            "spacing": spacing,
            "lift": lift,
            "glint": 0.123 * i + 0.41 * u + 0.259 * lift,
        }
    return {"stage": len(BEATS), "playing": 0}
