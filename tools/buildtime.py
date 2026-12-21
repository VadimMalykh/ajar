"""Each step's seconds in the build's log: a line "time: <step>: <s> s" when it ends, and a table at the end
(tools/build.py, tools/build_gen.py; task build-cache, 2026-12-21)."""
import time

T0, TIMES = time.time(), []


def timed(what, since):
    TIMES.append((what, time.time() - since))
    print(f"time: {what}: {TIMES[-1][1]:.1f} s", flush=True)


def table():
    print(f"build times (s), {time.time() - T0:.0f} in all:")
    for what, s in sorted(TIMES, key=lambda w: -w[1]):
        if s >= 1 or what in ("maps", "pictures", "sounds", "music", "title", "zip", "squarecheck", "doorfacecheck"):
            print(f"  {s:8.1f}  {what}")
