"""From the repository root, run python3 -B src/promo_extra_run.py [--check | --verify]."""
from font_paths import font_path
import argparse
import hashlib
import json
import math
import os
import subprocess
import sys
import tempfile
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont, ImageStat
from filmplan import world
from promo_extra_plan import (ROOT, WIDE, MEDIUM, CLOSE, STILL_NAMES, MOTION, SIZE,
                              STILL_SIZE, SHEET_SIZE, COUNT, moving, still, check_path)

WORK = ROOT / 'preview/promo_extra'
BLENDER = ROOT / 'env/Blender.app/Contents/MacOS/Blender'
STILLS = ROOT / 'reel/stills'
CHECK = ROOT / 'reel/check'
SHEET = STILLS / '_sheet.jpg'
FONT = font_path('Menlo.ttc')


def folder(key):
    return ROOT / 'reel/a' / key


def inventory():
    yield STILLS, [name+'.png' for name in STILL_NAMES], STILL_SIZE
    for key in MOTION:
        yield folder(key), [f'{i:04}.png' for i in range(COUNT)], SIZE


def project(p, target, lens, point):
    dx, dy, dz = [b-a for a,b in zip(p, target)]
    yaw, pitch = math.atan2(dy, dx), math.atan2(dz, math.hypot(dx, dy))
    x,y,z = [b-a for a,b in zip(p, point)]
    forward = x*math.cos(yaw)+y*math.sin(yaw)
    depth = forward*math.cos(pitch)+z*math.sin(pitch)
    assert depth > 0
    return (.5 + lens*(x*math.sin(yaw)-y*math.cos(yaw))/(36*depth),
            .5 - lens*(z*math.cos(pitch)-forward*math.sin(pitch))/(20.25*depth))


def preflight():
    assert Path.cwd() == ROOT and os.access(BLENDER, os.X_OK)
    scene = max((ROOT/'build').glob('release*.blend'), key=lambda p:p.stat().st_mtime_ns)
    assert scene.stat().st_size > 0 and scene.resolve().parent == ROOT / 'build'
    print('SCENE', scene.name, flush=True)
    assert all(len(g) == 8 for g in (WIDE, MEDIUM, CLOSE))
    ImageFont.truetype(FONT, 20)
    shots = {}
    for log in (ROOT/'reel/a').glob('*/render.jsonl'):
        if log.parent.name not in MOTION:
            shots[log.parent.name] = [json.loads(line) for line in log.read_text().splitlines()]
    views = set()
    for name in STILL_NAMES:
        t = still(name)
        assert t.count == 1 and t.look == 'day'
        p, q, lens, dist = t.here(0)
        assert lens > 0 and dist > t.clip
        views.add((p,q,lens))
        for rows in shots.values():
            assert all(math.dist(row['camera'][0], p) > .25 for row in rows), name
    assert len(views) == 24
    print('STILL_PLAN', len(views), 'REFERENCE_TAKES', len(shots))
    for key, ref in zip(MOTION, ('daybreak', 'lakewide', 'library')):
        t = moving(key)
        check_path(t)
        assert {row['ss'] for row in shots[ref]} == {t.samples}
        assert all(tuple(row['size']) == SIZE for row in shots[ref])
        if key == 'lakesunset':
            center = t.here(COUNT//2)[0]
            az = math.atan2(189.01-center[1], -199.45-center[0])
            for i in range(t.count):
                p,q,l,_ = t.here(i)
                assert 1 <= p[2]-5.86 <= 2
                sun = (p[0]+150*math.cos(az), p[1]+150*math.sin(az),
                       p[2]+150*math.tan(math.radians(9.717)))
                sx,sy = project(p,q,l,sun)
                bx,by = project(p,q,l,(-199.45,189.01,27.128))
                assert abs(sx-bx) < .035 and .05 < sy < by-.04
                for point in [(-199.45,189.01,27.128), (-118.94,118.64,6.82),
                              (-118.94,118.64,12.4), (-142.66,110.94,6.81)]:
                    u,v = project(p,q,l,point)
                    assert .04 < u < .96 and .04 < v < .96, (i,point,u,v)
        if key == 'nightlibrary':
            for i in range(t.count):
                p,q,l,_ = t.here(i)
                for point in [(33.61,-30,28.32), (-33.61,-30,28.32), (0,-90.413,.071),
                              (-25.741,-68.517,6.0), (25.741,-68.517,6.0)]:
                    u,v = project(p,q,l,world('ling',point))
                    assert .04 < u < .96 and .04 < v < .96, (i,point,u,v)
        print('TRACK', key, t.count, 'SS', t.samples, 'METRES', round(math.dist(t.a,t.c),2))
    return scene


def validate(path, size):
    with Image.open(path) as im:
        assert im.size == size and im.mode == 'RGB', path
        assert im.format == ('PNG' if path.suffix == '.png' else 'JPEG'), path
        im.verify()
    with Image.open(path) as im:
        im.load()
        thumb = im.resize((96,54))
        assert max(ImageStat.Stat(thumb).stddev) > 2, path
        return hashlib.sha256(thumb.tobytes()).digest()


def audit(directory, names, size, partial=False):
    found = {p.name for p in directory.glob('*.png')}
    assert not found.difference(names), (directory, found.difference(names))
    if not partial:
        assert found == set(names), (directory, len(found), len(names))
    seen = set()
    for name in sorted(found):
        path = directory/name
        assert not path.is_symlink(), path
        digest = validate(path, size)
        assert digest not in seen, ('duplicate', path)
        seen.add(digest)
    return len(found)


def sheet():
    out = Image.new('RGB', SHEET_SIZE, '#10191f')
    draw = ImageDraw.Draw(out)
    font = ImageFont.truetype(FONT, 20)
    for i, name in enumerate(STILL_NAMES):
        x, y = 12 + 518*(i%4), 10 + 323*(i//4)
        path = STILLS / (name+'.png')
        with Image.open(path) as frame:
            out.paste(frame.resize((496,279), Image.Resampling.LANCZOS), (x,y))
        draw.text((x+2,y+285), path.name, font=font, fill='#f6f4ee')
    return out


def jpg(path, size, make, verify):
    if not verify and not path.exists():
        path.parent.mkdir(exist_ok=True, parents=True)
        with tempfile.TemporaryDirectory(dir=WORK) as tmp:
            temp = Path(tmp)/path.name
            with make() as picture:
                picture.save(temp, 'JPEG', quality=96, subsampling=0)
            validate(temp, size)
            os.link(temp, path)
    validate(path, size)


def launch(scene, key):
    scratch = Path(tempfile.mkdtemp(prefix=key+'-', dir=WORK))
    env = dict(os.environ, PYTHONDONTWRITEBYTECODE='1', CYCLES_METAL_DISABLE_BINARY_ARCHIVES='1')
    for var, sub in [('TMPDIR','tmp'), ('XDG_CACHE_HOME','cache'),
                     ('BLENDER_USER_CONFIG','config'), ('BLENDER_USER_SCRIPTS','scripts'),
                     ('BLENDER_USER_DATAFILES','datafiles')]:
        (scratch/sub).mkdir()
        env[var] = str(scratch/sub)
    for var in ('WINDOWS','LUX'):
        env.pop(var, None)
    log = scratch/'blender.log'
    print('START', key, log.relative_to(ROOT), flush=True)
    command = [str(BLENDER), '-b', '--factory-startup', '-t', '6', '--python-exit-code', '2',
               str(scene), '-P', str(ROOT/'src/promo_extra_render.py'), '--', key, str(scratch)]
    with log.open('x') as fp, subprocess.Popen(command, stdout=subprocess.PIPE,
                                               stderr=subprocess.STDOUT, env=env) as process:
        for line in process.stdout:
            msg = line.decode('utf8', errors='replace')
            fp.write(msg)
            if msg.startswith(('FRAME ', 'CAMERA ', 'LIGHT ', 'LX_GLAZING ', 'Writing:', 'Error:')):
                fp.flush()
                print(msg, end='', flush=True)
        if process.wait():
            raise SystemExit(f'Blender exit {process.returncode}, see {log}')


def run():
    parser = argparse.ArgumentParser(description=__doc__)
    group = parser.add_mutually_exclusive_group()
    group.add_argument('--check', action='store_true', help='Check configuration without rendering')
    group.add_argument('--verify', action='store_true', help='Read and check all delivered images')
    args = parser.parse_args()
    scene = preflight()
    if args.check:
        return
    if not args.verify:
        WORK.mkdir(parents=True, exist_ok=True)
        # Resume only our own batch, with the same source scene and camera plan.
        signature = hashlib.sha256()
        for path in sorted((ROOT/'src').glob('promo_extra_*.py')) + [ROOT/'src/cameras.json', scene]:
            with path.open('rb') as fp:
                for chunk in iter(lambda: fp.read(4*1024**2), b''):
                    signature.update(chunk)
        batch = WORK / (signature.hexdigest()+'.batch')
        if not batch.exists():
            existing = [p for d,_,_ in inventory() for p in d.glob('*.png')]
            existing.extend(p for p in [SHEET, *(CHECK/(k+'.jpg') for k in MOTION)] if p.exists())
            if existing:
                raise SystemExit(f'Unrelated output exists, refusing to mix batches: {existing[0]}')
            with batch.open('x') as fp:
                fp.write(scene.name+'\n')
    for directory, names, size in inventory():
        stage = directory.name
        if not args.verify and audit(directory, names, size, partial=True) < len(names):
            launch(scene, stage)
        count = audit(directory, names, size)
        print('VERIFIED', stage, count, size, flush=True)
        if directory == STILLS:
            jpg(SHEET, SHEET_SIZE, sheet, args.verify)
            if not args.verify:
                print('STILLS_DONE', flush=True)
        else:
            middle = directory / f'{COUNT//2:04}.png'
            jpg(CHECK/(stage+'.jpg'), SIZE, lambda: Image.open(middle), args.verify)
    print('VERIFIED_ALL', flush=True)


if __name__ == '__main__':
    run()
