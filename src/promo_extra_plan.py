"""Supplemental camera book. Run python3 -B src/promo_extra_run.py from the repository root."""
import json
import math
from pathlib import Path

from filmplan import FPS, shot
from stillpoints import STILLS

ROOT = Path(__file__).resolve().parents[1]
CANDIDATES = json.loads((ROOT / 'src/cameras.json').read_text())
# These numbered views are the separate inspection cameras in the release, not film cuts.
for name, i in [('northgate', 3), ('northcampus', 4), ('axisgardens', 5),
                ('reading', 8), ('haishan', 10)]:
    CANDIDATES[name] = STILLS[i-1][1:]

WIDE = 'northcampus haishan artair hcwide bridgeplan westall arena3 axisgardens'.split()
MEDIUM = 'northgate hsentry2 octa hclab arteast hcwalk2 redwalk eastarena'.split()
CLOSE = 'basketball hs4 artfoyer music chair hclecture2 hcatrium3 reading'.split()
STILL_NAMES = WIDE + MEDIUM + CLOSE
MOTION = ('sunrise', 'lakesunset', 'nightlibrary')
COUNT = 225
SIZE = (1920, 1080)
STILL_SIZE = (2400, 1350)
SHEET_SIZE = (2080, 1950)
assert len(set(STILL_NAMES)) == 24 and FPS == 30

def still(name):
    p, q, lens = CANDIDATES[name][:3]
    room = name in {'music', 'chair', 'hclecture2', 'hcatrium3', 'reading', 'artfoyer'}
    ss = 41 if name in WIDE else 32 if name in MEDIUM else 24
    # A short focus falloff separates the near armrest from the subsequent rows.
    stop = {'chair': 5.6, 'basketball': 6.3, 'hs4': 8.0}.get(name, 0.)
    return shot('extra_' + name, 1 / FPS, name, p, q, lens, p, q,
                samples=ss, speed=0., clip=.055 if room else .14, stop=stop,
                look='day', dome=int(not room), mist=.097 if name in WIDE else 0.,
                gain={'music': -.23, 'chair': -.21, 'hclecture2': -.17,
                      'reading': .18, 'artfoyer': .4}.get(name, 0.))

def moving(name):
    # Camera and aim receive identical translations. Zero ease and a fixed lens
    # keep angular velocity zero, including the two extra shutter samples.
    if name == 'sunrise':
        eye, aim = (464., -779., 91.), (272., -285., 37.)
        delta, lens, ss, start, clip = (-18., 46.3125, 6.), 34., 41, 1, 2.87
        space = 'global'
    elif name == 'lakesunset':
        # Water surface z=5.86. Translate perpendicular to the horizontal axis.
        eye, aim = (-96.2, 68., 7.8), (-159.2, 161., 13.6)
        delta, lens, ss, start, clip = (6.2, 4.2, 0.), 38., 21, 592, .084
        space = 'global'
    elif name == 'nightlibrary':
        # Library-local frame from shot 29. Keep both brick piers and the steps.
        eye, aim = (0., -133., 5.3), (0., -29., 15.1)
        delta, lens, ss, start, clip = (0., 10., 0.), 34., 43, 1, .084
        space = 'ling'
    else:
        raise KeyError(name)
    def end(v):
        return tuple(a+b for a, b in zip(v, delta))
    return shot(name, COUNT/FPS, name, eye, aim, lens, end(eye), end(aim),
                frame=space, start=start, clip=clip, samples=ss, speed=0.)

def check_path(t):
    assert t.count == COUNT
    at, target, lens, _ = t.here(0)
    step = tuple((b-a)/COUNT for a, b in zip(t.a, t.c))
    previous = at
    for i in range(1, COUNT):
        p, q, f, _ = t.here(i)
        assert abs(math.dist(previous, p) - math.hypot(*step)) < 1e-9
        assert math.dist(tuple(y-x for x, y in zip(p, q)),
                         tuple(y-x for x, y in zip(at, target))) < 1e-9
        assert abs(f-lens) < 1e-9
        previous = p
