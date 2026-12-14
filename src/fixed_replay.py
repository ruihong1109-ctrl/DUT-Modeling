"""Locked-camera takes from the same event stream as projector.py."""
import argparse
import json
import os
from contextlib import closing
from dataclasses import dataclass
from math import ceil
from pathlib import Path
import subprocess
import tempfile

import cv2
import numpy as np

import filmplan
import projector
import studiojob
import workbook as wk

OUT = Path('reel/fixed')
SIZE = (1920, 1080)
FINAL = 1476
HEAD, TAIL = 9, 17
RASTERS = {'clean': SIZE, 'ui': (wk.W, wk.H)}
GATE = '01_south_gate'


def steps(*spans):
    """Start on the finished terrain, then skip off-camera work in source order."""
    result = [15]  # last frame of 凌水的地形, before any building
    for span in spans:
        if isinstance(span, tuple):
            result.extend(range(span[0], span[1] + 1))
        else:
            result.append(span)
    return tuple(result)


@dataclass(frozen=True)
class Shot:
    name: str
    place: str
    center: tuple
    width: float
    elevation: float
    azimuth: float
    prefix: tuple
    note: str
    promo: str = ''

    def keys(self, rows, sequence):
        keys = studiojob.fixed_frames(rows, sequence, self.center, self.width,
                                      self.elevation, self.azimuth)
        # The promo's seasonal dressing is a visibility mask, independent of
        # camera and lighting. Preserve the original summer build up to the cut.
        if self.promo and keys[-1][0] == FINAL:
            end = keys[-1]
            season = studiojob.flag(filmplan.registry[self.promo].season)
            keys[-1] = (*end[:2], (end[2] & ~0x700) | season, *end[3:])
        return keys

    def entry(self, file, variant, sequence, seconds, complete_frame):
        return dict(file=file, place=self.place, variant=variant, seconds=seconds,
                    start_step=sequence[0], end_step=sequence[-1],
                    complete_frame=complete_frame, note=self.note)


# Sample the wide shots by visible additions. A uniform stride through all 1476
# steps would spend most of the shot detailing individual rooms and flowers.
CAMPUS = steps(22, 67, 87, 115, 155, 194, 245, 261, 282, 301, 310, 321,
               355, 419, 457, 489, 507, 512, 535, 540, 555, 573, 614, 664, 681,
               725, 733, 758, 771, 801, 840, 901, 941, 948, 961, 973, 984, 1009,
               1041, 1109, 1136, 1137, 1138, 1139, 1184, 1200, 1208, 1214, 1230,
               1238, 1244, 1248, 1255, 1259, 1265, 1269, 1274, 1283, 1288, 1291,
               1297, 1303, 1309, 1314, 1319, 1324, 1328, 1334, 1338, 1344, 1354,
               1364, 1373, 1396, 1404, 1413, 1422, 1426, 1435, 1440, 1444, 1448,
               1452, 1456, 1460, 1461, 1462, 1463, 1464, 1465, 1476)

# First step is the ground / pre-construction state. Each later step includes
# every still-live object in the archive, including intervening unfilmed steps.
SHOTS = (
    Shot(GATE, '南门', (615.7, -773.3, -3.2), 26, 13, -98,
         steps((22, 35), 38, 39, 41, 42, 44, 45, (50, 56)),
         '校名石从基座起砌，六个铜字逐一装上，夏季花台撤下后露出卵石坡，墙后海棠开花。', 'stonegate'),
    Shot('02_main_plaza', '主楼前广场', (262, -289, 8), 206, 33, -90,
         steps((57, 64), 67, 68, 71, 73, 74, 75, 77, 80, 81, 82, 84, (87, 93), 96, 98, 101, 107, 110, 115),
         '主楼与广场成形后，一馆和厚兴楼、厚邦楼在后方立起，两翼的园路、树池与成排树冠接连铺开。'),
    Shot('03_bochuan', '伯川图书馆', (264, -449, 12), 146, 29, -109,
         steps((115, 121), 123, 127, 129, 135, 136, 137, 138, 140, 147, 150, 155, 158, 160, 164, 167,
               170, 181, 184, 187, (188, 192), 206, 210, 215, 221, 226, 232),
         '馆舍与反射池落成后，广场铺上深浅相间的石板，六瓣喷泉、旗台和沿路树列陆续出现。'),
    Shot('04_lingxi', '令希图书馆', (-670, 239, 35), 185, 26, -25,
         steps((574, 587), (589, 592), 596, (598, 601), 606, 608, (610, 613),
               (634, 637), 640, 643, 650, 655, 657, 660, 663),
         '红砖双翼围住玻璃门厅，园路和树岛铺开，远处西场添上跑道、草坪和看台，馆前树木开花。', 'library'),
    Shot('05_haichuan', '经管学院 · 海川楼', (23, 357, 23), 127, 32, -131,
         steps((405, 411), 413, 416, 417, 419, 420, 421, 423, 424, (426, 429),
               431, 433, 435, 436, 445, 450, 454, 458, 461, 463, 465, 467, 469, 476, 489),
         '海川楼六层窗墙和弧形门廊合拢，北侧铺出车道，山脚街坊逐栋升起，近处补上树冠。'),
    Shot('06_octagon', '经管学院 · 八角楼', (21, 266, 20), 86, 33, -128,
         steps((385, 388), (393, 397), 401, 402, 404, 420, 437, 469, 471, 472),
         '八面砖墙和玻璃天窗合拢后，实验翼下的通道接入校园步道，庭院种上乔木，远处添上海涵楼。'),
    Shot('07_auditorium', '学生文化中心 · 礼堂', (449, 94, 22), 264, 31, -151,
         steps((311, 316), 319, 321, 322, 326, 327, 329, 332, 334, 335, 336,
               340, (341, 351), 355, 480, 482, 485),
         '礼堂的树形柱和挑檐就位后，山上礼堂与东山宿舍陆续升起，路旁和山坡逐渐覆满树冠。'),
    Shot('08_haishan', '海山楼', (384, 518, 60), 212, 18, -112,
         steps((283, 289), 292, (293, 301), 302, 303, 305, 307, 308, 310, 478, 479),
         '双塔和连廊建成后，北门与研教楼陆续出现，楼西种下银杏，北山宿舍、街坊和树林铺向远处。'),
    Shot('09_halls', '一馆与二馆', (173, -119, 10), 233, 37, -114,
         steps((246, 251), (253, 255), (257, 260), (262, 267), (269, 271), (275, 277), 282),
         '两座教学馆先后立起，海宇楼与文科综合实验楼补齐周边街景，校道两旁长出树冠，门前玉兰盛开。', 'wings'),
    Shot('10_liuchangchun', '刘长春体育馆', (583, -483, 13), 138, 31, 137,
         steps((490, 493), (495, 497), (499, 502), (504, 507), (522, 525), 534),
         '四片曲面屋盖合拢后，东门一侧铺出篮球场和蓝色网球场，球架、隔网和外围树列依次就位。'),
    Shot('11_stadium', '中心体育场', (463, -509, 3), 259, 52, -176,
         steps((508, 511), (514, 520), (527, 530)),
         '蓝色跑道、四面看台和主席台顶棚建成后，场边树阵延伸到书阳路，南侧校道和东山添上层层树冠。'),
    Shot('12_lake', '凌水湖', (-127, 108, 10), 279, 40, -13,
         steps((814, 819), 826, 827, 830, (833, 836), 838, 841, 843, 846,
               (848, 852), 855, 857, 858, 860, 864, 866, 869, 871, 873, 893, 899,
               901, 942, 943, 945, 946, 947, 948),
         '红拱桥和双檐亭落成后，第五食堂、海涵楼与内燃机实验室沿岸升起，两岸添上步道和林木。'),
    Shot('13_campus_south', '高空大全景 · 由南向北', (-19, 20, 19), 2180, 45, -90, CAMPUS,
         '从南向北俯瞰，主楼、图书馆与体育场先后落位，教学区和山坡林冠铺满校园。'),
    Shot('14_campus_west', '高空大全景 · 由西向东', (-58, 20, 19), 2350, 58, -197, CAMPUS,
         '从西向东俯瞰，湖两岸的楼群、运动场和生活区次第接成完整校区。'),
)


def shot_scene(shot, rows, meshes, objects):
    """Cull near obstructions once for the entire gate take, including shadows."""
    if shot.name != GATE:
        return meshes, objects
    key, = shot.keys(rows, (FINAL,))
    eye = np.array(key[4:7])
    axis = np.array(key[7:10]) - eye
    distance = np.linalg.norm(axis)
    forward = axis / distance
    right = np.cross(forward, (0, 0, 1))
    right /= np.linalg.norm(right)
    up = np.cross(right, forward)
    # Both projections have the same horizontal FOV. Use the taller frustum.
    half_width = 18 / key[10]
    half_height = half_width * max(h / w for w, h in RASTERS.values())
    centers = np.array([np.add(b['lo'], b['hi']) * .5 for b in meshes])

    def obstructs(o):
        transform = np.asarray(o['m']).reshape(3, 4)
        linear, offset = transform[:, :3], transform[:, 3] - eye
        # A large terrain or road box can contain the eye. Test its center.
        if np.linalg.norm(linear @ centers[o['mesh']] + offset) >= distance / 2:
            return False
        # Only inspect the few nearby meshes. Each packed vertex is XYZ plus
        # a normal. Keep off-screen neighbors, including their shadow casters.
        mesh = meshes[o['mesh']]
        vertices = np.memmap(wk.ROOT / 'geometry.bin', mode='r', dtype='<f4',
                             offset=mesh['offset'], shape=(mesh['vertices'], 4))
        delta = np.einsum('ij,kj->ik', vertices[:, :3], linear) + offset
        x, y, z = np.einsum('ij,kj->ki', delta, (right, up, forward))
        return np.any((z >= key[12]) & (z < distance / 2) &
                      (np.abs(x) <= z * half_width) & (np.abs(y) <= z * half_height))

    visible = [o for o in objects if not obstructs(o)]
    print(f'{shot.name}  excluded {len(objects) - len(visible)} near objects', flush=True)
    return meshes, visible


def plan(shot, rows, scene, probe, tmp):
    """Keep the original cut, then test every subsequent event in both viewports."""
    prefix = shot.prefix
    if prefix[-1] == FINAL:
        return prefix, 7, holds(prefix, 7, {})
    candidates = prefix + tuple(range(prefix[-1] + 1, FINAL + 1))
    keys = shot.keys(rows, candidates)
    areas = {}
    job = tmp / 'changes.job'
    for w, h in RASTERS.values():
        studiojob.pack(job, *scene, keys, w, h, 1, 512)
        changes = subprocess.check_output([probe, wk.ROOT, job, '--changes'], text=True)
        for line in changes.splitlines():
            step, pixels = map(int, line.split())
            areas[step] = max(areas.get(step, 0.), pixels / (w * h))
    sequence = prefix + tuple(s for s in range(prefix[-1] + 1, FINAL) if s in areas) + (FINAL,)
    seconds = min(9, max(7, ceil((HEAD + TAIL + 4 * (len(sequence) - 2)) / wk.FPS)))
    return sequence, seconds, holds(sequence, seconds, areas)


def holds(sequence, seconds, areas):
    """Reserve two frames where possible. Let the biggest changes linger longer."""
    body = seconds * wk.FPS - HEAD - TAIL
    sizes = np.array([areas.get(s, 0.) for s in sequence[1:-1]])
    n = len(sizes)
    if not 1 <= n <= body:
        raise ValueError(f'Cannot distribute {n} changes across {body} frames')
    repeats = np.full(n, 2)
    if body < 2 * n:
        repeats[np.argsort(sizes, kind='stable')[:2 * n - body]] = 1
    else:
        weights = 1 + np.minimum(3., np.sqrt(100 * sizes))
        cuts = np.rint((body - 2 * n) * np.cumsum(weights) / weights.sum()).astype(int)
        repeats += np.diff(cuts, prepend=0)
    return [HEAD, *repeats.tolist(), TAIL]


def validate(shot, keys):
    sequence = tuple(k[0] for k in keys)
    if sequence[:len(shot.prefix)] != shot.prefix or sequence[-1] != FINAL:
        raise ValueError(f'Missing original cut or final state in {shot.place}')
    if not all(a < b for a, b in zip(sequence, sequence[1:])):
        raise ValueError(f'Out-of-order steps in {shot.place}')
    if any(wk.ROW[k[0] - 1]['step'] != k[0] for k in keys):
        raise ValueError('Source log no longer matches the step index')
    # Only the final seasonal object mask may change. Include all light flags.
    if len({(k[2] & ~0x700, *k[4:]) for k in keys}) != 1:
        raise ValueError(f'Camera or light changed during {shot.place}')
    if any(k[2] != studiojob.flag('summer') for k in keys[:-1]):
        raise ValueError(f'Unexpected season change in {shot.place}')


def render(renderer, tmp, scene, keys, size):
    """Read exactly one BGRA image per key, with no disk image sequence."""
    w, h = size
    job = tmp / 'fixed.job'
    aa, shadow = (4, 2816) if w >= wk.W else (1, 512)
    studiojob.pack(job, *scene, keys, w, h, aa, shadow)
    with (tmp / 'studio.log').open('w+') as log, subprocess.Popen(
            [renderer, wk.ROOT, job], stdout=subprocess.PIPE, stderr=log) as stage:
        for k in keys:
            raw = stage.stdout.read(w * h * 4)
            if len(raw) != w * h * 4:
                rc = stage.wait()
                log.seek(0)
                if rc == 3 and renderer == 'env/studio':
                    raise RuntimeError('Metal 设备不可用（env/studio 退出码 3），请参阅 reel/fixed/RUN.md')
                raise RuntimeError(f'Short frame at step {k[0]} (exit {rc})\n{log.read()[-1500:]}')
            yield np.frombuffer(raw, np.uint8).reshape(h, w, 4)
        if stage.stdout.read(1) or stage.wait():
            log.seek(0)
            raise RuntimeError(f'Studio stream error\n{log.read()[-1500:]}')


def compose(session, step, view):
    return session.frame(step, wk.START[step - 1], view, fixed=True) if session else view


def segment(path, still_frames):
    # Start on a high-quality I frame, suppress residuals on identical repeats.
    # Match the track timebase so concatenation can't round a cut to milliseconds.
    cmd = projector.x264(path)
    cmd[cmd.index('-x264-params') + 1] += f':zones=0,0,q=18/1,{still_frames - 1},q=51'
    cmd[-1:-1] = ['-movie_timescale', '30000']
    if still_frames == HEAD:
        cmd[-1:-1] = ['-force_key_frames', f'expr:eq(n,{HEAD})', '-forced-idr', '1']
    return subprocess.Popen(cmd, stdin=subprocess.PIPE)


def still(path, picture, count):
    with segment(path, count) as enc:
        for _ in range(count):
            projector.submit(enc.stdin, picture)
        enc.stdin.close()
        if enc.wait():
            raise RuntimeError(f'Failed to encode {path.name}')


def encode(movie, keys, views, variant, repeats, final):
    """Compare full BGRA frames before compression, including the complete UI."""
    session = wk.Session() if variant == 'ui' else None
    tmp = movie.parent
    reference = []
    pending = 0
    with segment(tmp / 'body.mp4', HEAD) as enc:
        for view, key, repeat in zip(views, keys, repeats):
            frame = compose(session, key[0], view)
            small = cv2.resize(frame[:, :, :3], (160, 90), interpolation=cv2.INTER_AREA)
            reference.extend([small] * repeat)
            # A later edit may undo a temporary match. Only the continuous
            # matching suffix counts, even if it starts before step 1476.
            if np.array_equal(frame, final):
                pending += repeat
                continue
            for _ in range(pending):
                projector.submit(enc.stdin, final)
            pending = 0
            for _ in range(repeat):
                projector.submit(enc.stdin, frame)
        enc.stdin.close()
        if enc.wait() or len(reference) != sum(repeats):
            raise RuntimeError(f'Incomplete encode of {movie.name}')
    if pending < TAIL:
        error = np.count_nonzero(np.any(frame != final, axis=2))
        raise ValueError(f'{movie.name}: {error} pixels differ from isolated step {FINAL}')

    # A separate closed GOP prevents the encoder from slowly refining the
    # stationary image. The independent render goes through the same conversion.
    still(tmp / 'end.mp4', frame, pending)
    still(tmp / 'control.mp4', final, pending)
    parts = tmp / 'segments.txt'
    parts.write_text('file body.mp4\nfile end.mp4\n', encoding='ascii')
    subprocess.run(['env/ffmpeg', '-nostdin', '-y', '-v', 'error', '-f', 'concat', '-i', parts,
                    '-c', 'copy', '-video_track_timescale', '30000', '-movflags', '+faststart',
                    movie], check=True)
    return reference, len(reference) - pending


def viewport(frame, variant):
    if variant == 'clean':
        return frame
    h, w = frame.shape[:2]
    top = h * wk.HEAD // SIZE[1]
    return frame[top:top + h * wk.H // SIZE[1], :w * wk.W // SIZE[0]]


def verify(movie, variant, reference, complete_frame):
    """Decode the whole H.264 stream. Inspect the viewport even on UI takes."""
    frames = len(reference)
    cap = cv2.VideoCapture(str(movie))
    control = cv2.VideoCapture(str(movie.parent / 'control.mp4'))
    try:
        props = tuple(cap.get(k) for k in (cv2.CAP_PROP_FRAME_WIDTH, cv2.CAP_PROP_FRAME_HEIGHT,
                                            cv2.CAP_PROP_FPS, cv2.CAP_PROP_FRAME_COUNT))
        codec = int(cap.get(cv2.CAP_PROP_FOURCC)).to_bytes(4, 'little')
        if codec not in (b'avc1', b'h264') or props != (*SIZE, wk.FPS, frames):
            raise ValueError((movie, codec, props))
        ok, target = control.read()
        if not ok or not cap.set(cv2.CAP_PROP_POS_FRAMES, complete_frame - 1):
            raise ValueError(f'Cannot read final reference for {movie.name}')
        for i in range(complete_frame - 1, frames):
            ok, actual = cap.read()
            if not ok or np.array_equal(actual, target) != (i >= complete_frame):
                raise ValueError(f'Final state mismatch in {movie.name} at frame {i}')
    finally:
        control.release()
        cap.release()
    w, h = 640, 360
    filters = (f'blackframe=amount=98:threshold=32,scale={w}:{h}:flags=area:'
               'in_color_matrix=bt709,format=bgr24')
    cmd = ['env/ffmpeg', '-nostdin', '-hide_banner', '-nostats', '-xerror',
           '-err_detect', 'explode', '-i', str(movie), '-filter_threads', '2',
           '-vf', filters, '-fps_mode', 'passthrough', '-f', 'rawvideo', 'pipe:1']
    samples = []
    worst = 0.
    with tempfile.TemporaryFile(dir=movie.parent) as log, subprocess.Popen(
            cmd, stdout=subprocess.PIPE, stderr=log) as decoder:
        for i, expected in enumerate(reference):
            raw = decoder.stdout.read(w * h * 3)
            if len(raw) != w * h * 3:
                break
            frame = np.frombuffer(raw, np.uint8).reshape(h, w, 3)
            if i in (0, frames // 2, frames - 1):
                samples.append(frame)
            thumb = cv2.resize(frame, (160, 90), interpolation=cv2.INTER_AREA)
            worst = max(worst, float(cv2.absdiff(thumb, expected).mean()))
            gray = cv2.cvtColor(viewport(thumb, variant), cv2.COLOR_BGR2GRAY)
            if gray.mean() < 35 or gray.std() < 3 or worst > 10:
                raise ValueError(f'Check picture at {movie.name} frame {i}, error {worst:.2f}')
        extra = decoder.stdout.read()
        rc = decoder.wait()
        log.seek(0)
        message = log.read().decode(errors='replace')
    if rc or extra or len(samples) != 3 or 'pblack:' in message:
        raise ValueError(f'Failed FFmpeg decode or black frame in {movie.name}\n{message[-1500:]}')
    first, middle, last = (viewport(f, variant) for f in samples)
    change = (cv2.absdiff(first, last).max(axis=2) > 20).mean()
    if change < .05:
        raise ValueError(f'Insufficient visible growth in {movie.name}: {change:.2%}')
    for a, b in ((first, middle), (middle, last)):
        if (cv2.absdiff(a, b).max(axis=2) > 20).mean() < .01:
            raise ValueError(f'Check build pacing in {movie.name}')
    contact = movie.with_name(f'contact_{movie.stem}.jpg')
    if not cv2.imwrite(str(contact), np.hstack(samples), [cv2.IMWRITE_JPEG_QUALITY, 96]):
        raise OSError(contact)
    print(f'{movie.name}  {frames} frames  complete_frame={complete_frame}  '
          f'final diff=0 px  change {change:.1%}  max MAE {worst:.2f}', flush=True)


def merge_manifest(path, entries):
    """Refresh the selected files in place, preserving order and extra fields."""
    if not path.exists():
        return entries
    current = json.loads(path.read_text(encoding='utf-8'))
    updates = {Path(item['file']).name: item for item in entries}
    for item in current:
        update = updates.pop(Path(item['file']).name, None)
        if update is not None:
            item.update(update)
    current.extend(updates.values())
    return current


def run(proof, only=None):
    cv2.setNumThreads(1)
    folder = OUT / 'proof' if proof else OUT
    folder.mkdir(parents=True, exist_ok=True)
    # Before Metal is available the top-level manifest points to real proofs.
    # A later proof run must never replace a full-resolution catalog.
    catalog = folder if proof and (only or any(OUT.glob('*.mp4'))) else OUT
    meshes, objects, rows = studiojob.stock(wk.ROOT)
    if len(rows) != FINAL or rows[-1]['step'] != FINAL:
        raise ValueError('Unexpected event log endpoint')
    entries = []
    with tempfile.TemporaryDirectory(dir=folder) as work:
        tmp = Path(work)
        probe = tmp / 'fixed_probe'
        subprocess.run(['clang++', '-O3', '-std=c++17', 'src/fixed_probe.cpp', '-o', probe],
                       check=True, env=dict(os.environ, TMPDIR=str(tmp.resolve())))
        renderer = probe if proof else 'env/studio'
        for shot in SHOTS:
            if only and shot.name != only:
                continue
            scene = shot_scene(shot, rows, meshes, objects)
            sequence, seconds, repeats = plan(shot, rows, scene, probe, tmp)
            keys = shot.keys(rows, sequence)
            validate(shot, keys)
            if sum(repeats) != wk.FPS * seconds or min(repeats) < 1:
                raise ValueError(f'Invalid timing for {shot.place}')
            print(f'{shot.name}  {len(keys)} steps (+{len(keys) - len(shot.prefix)})  '
                  f'{seconds}s  end_step={sequence[-1]}', flush=True)
            if shot.name == GATE:
                sample = [keys[0], keys[len(keys)//2], keys[-1]]
                images = list(render(renderer, tmp, scene, sample, (160, 90)))
                if np.array_equal(images[0], images[-1]) or any(im[:, :, :3].std() < 3 for im in images):
                    raise ValueError('No image or no visible growth in the 160x90 probe')
                if proof and not cv2.imwrite(str(tmp / 'probe_160x90.jpg'), np.hstack(images)[:, :, :3]):
                    raise OSError('Could not save framing probe')
                print('160x90 preflight passed', flush=True)
            for variant, raster in RASTERS.items():
                movie = tmp / f'{shot.name}_{variant}.mp4'
                # Fresh process, single key, no accumulated depth or old panel.
                final_view, = render(renderer, tmp, scene, shot.keys(rows, (FINAL,)), raster)
                final = compose(wk.Session() if variant == 'ui' else None, FINAL, final_view)
                if proof and shot.name == GATE and variant == 'clean':
                    old_key = shot.keys(rows, (shot.prefix[-1],))
                    before, = render(renderer, tmp, scene, old_key, raster)
                    if not cv2.imwrite(str(tmp / 'gate_before_after.jpg'),
                                       np.hstack([before, final])[:, :, :3],
                                       [cv2.IMWRITE_JPEG_QUALITY, 96]):
                        raise OSError('Could not save gate comparison')
                with closing(render(renderer, tmp, scene, keys, raster)) as views:
                    reference, complete = encode(movie, keys, views, variant, repeats, final)
                verify(movie, variant, reference, complete)
                file = str((folder / movie.name).relative_to(catalog))
                entries.append(shot.entry(file, variant, sequence, seconds, complete))
        # Stage the catalog before replacing anything. Only the selected files
        # exist in this run's temporary directory, even with a full catalog.
        path = tmp / 'manifest.json'
        manifest = merge_manifest(catalog / path.name, entries) if only else entries
        path.write_text(json.dumps(manifest, ensure_ascii=False, indent=2) + '\n', encoding='utf-8')
        for entry in entries:
            movie = tmp / Path(entry['file']).name
            movie.replace(folder / movie.name)
        if proof and (not only or only == GATE):
            for name in ('probe_160x90.jpg', 'gate_before_after.jpg'):
                (tmp / name).replace(folder / name)
        for sheet in tmp.glob('contact_*.jpg'):
            sheet.replace(catalog / sheet.name)
        path.replace(catalog / path.name)
    print(f'{len(entries)} clips verified in {folder}', flush=True)


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--proof', action='store_true',
                        help='CPU-only framing proof in reel/fixed/proof/ (simplified shading)')
    parser.add_argument('--only', choices=[shot.name for shot in SHOTS],
                        help='Render both variants of just this camera and merge its catalog entries')
    args = parser.parse_args()
    run(args.proof, args.only)
