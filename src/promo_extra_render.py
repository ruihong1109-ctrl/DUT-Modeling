"""Blender -b worker, called by promo_extra_run.py. Never saves a blend file."""
import json
import math
import os
import sys
import time
from pathlib import Path

sys.dont_write_bytecode = True
sys.path.insert(0, str(Path(__file__).resolve().parent))
from render_threads import render_threads
import bpy
from mathutils import Vector
import filmrender
import light
import promo_extra_light as lighting
from promo_extra_plan import (ROOT, STILL_NAMES, SIZE, STILL_SIZE, MOTION,
                              check_path, moving, still)
from rig import poses
from season import allowed

D = bpy.data


def local_actions(s):
    # Restore uncut source time, in particular for water and birds. Shot 19
    # only ran for 180 frames, and its next cut would reset the lake motion.
    for table in (D.objects, D.shape_keys, D.materials, D.meshes, D.lights):
        for block in table:
            for owner in (block, getattr(block, 'node_tree', None)):
                ad = getattr(owner, 'animation_data', None)
                if not ad or not ad.action or not ad.action.name.startswith('镜头 · '):
                    continue
                raw = D.actions.get('原段 · ' + ad.action.name.split(' · ', 1)[1])
                if raw:
                    old_slot = ad.action_slot.identifier if ad.action_slot else ''
                    ad.action = raw
                    fits = list(ad.action_suitable_slots)
                    same = [sl for sl in fits if sl.identifier == old_slot]
                    if same or fits:
                        ad.action_slot = (same or fits)[0]
    for ob in s.objects:
        tag = ob.get('季相', '')
        if tag.startswith(('+', '-')):
            ad = ob.animation_data
            if ad and ad.action:
                for layer in ad.action.layers:
                    for strip in layer.strips:
                        for bag in strip.channelbags:
                            for curve in bag.fcurves:
                                if curve.data_path in ('hide_render', 'hide_viewport'):
                                    curve.mute = True
            ob.hide_render = ob.hide_viewport = not allowed(tag, 'summer')


def setup(s, size, motion):
    # Only the in-memory scene is changed. A new 36 mm camera cannot inherit
    # any of the film's focal length, rack focus, or shot-switch keys.
    assert len(s.objects) > 20000 and s.render.fps / s.render.fps_base == 30
    assert not bpy.utils.blend_paths(absolute=False, packed=False)
    for marker in list(s.timeline_markers):
        s.timeline_markers.remove(marker)
    cam = D.objects.new('补渲 · 镜头', D.cameras.new('补渲 · 36 mm'))
    cam.data.sensor_width = 36.
    cam.data.sensor_fit = 'HORIZONTAL'
    s.collection.objects.link(cam)
    s.camera = cam
    local_actions(s)
    lighting.prepare(s)
    # No titles, stamps or recognizable freestanding text in the shot.
    signs = ('令希 · DUT 图书馆', '令希 · 圆形校徽浮雕', '令希 · 书页底托和埋件',
             '绿篱 · DUT 字样', '校友 · 双语庭院标识', '校友 · 西露台伞面和二层挑檐字',
             '捐赠墙 · ', '新北门 · 校名', '海川楼 · 广场 · 经管学院石材标志',
             '北广场 · 红色题名石', '湖名石 · ')
    for ob in s.objects:
        if ob.type == 'FONT' or ob.name.startswith(signs) or '南门题字' in ob.name:
            ob.hide_render = True
    light.setup(s, *size)
    r = s.render
    r.use_stamp = r.use_sequencer = r.use_border = False
    r.image_settings.file_format = 'PNG'
    r.image_settings.color_mode = 'RGB'
    r.image_settings.color_depth = '8'
    r.image_settings.compression = 13
    r.threads_mode = 'FIXED'
    r.threads = render_threads()
    r.use_file_extension = True
    r.use_motion_blur = motion
    r.motion_blur_shutter = .409
    r.motion_blur_position = 'CENTER'
    light.engine(s, 'CYCLES', 16)
    if s.cycles.device == 'GPU':
        devices = bpy.context.preferences.addons['cycles'].preferences.devices
        if not any(d.use and d.type == 'METAL' for d in devices):
            s.cycles.device = 'CPU'
    c = s.cycles
    if c.device == 'CPU':
        c.denoising_use_gpu = False
    c.adaptive_threshold = .046
    c.pixel_filter_type = 'BLACKMAN_HARRIS'
    c.filter_width = 1.55
    c.use_light_tree = True
    c.transparent_max_bounces = 8
    return cam


def render(s, cam, t, motion, folder, scratch):
    s.cycles.samples = t.samples
    s.cycles.adaptive_min_samples = max(3, min(8, t.samples//3))
    if motion:
        check_path(t)
        poses(cam, t, t.start)
    else:
        cam.rotation_mode = 'XYZ'
        filmrender.focus(cam, t, 0)
    lighting.illuminate(s, t)
    ev = s.view_settings.exposure
    print('CAMERA', t.name, s.cycles.device, t.samples, t.count, flush=True)
    for i in range(t.count):
        key = f'{i:04}' if motion else t.name[len('extra_'):]
        path = folder / (key + '.png')
        if path.exists():
            continue
        s.frame_set(t.timeline(i) if motion else 64)
        p, q, lens, distance = t.here(i)
        assert s.camera == cam and math.dist(cam.location, p) < .0011
        assert abs(cam.data.lens - lens) < .0001
        assert abs(s.view_settings.exposure - ev) < .0001
        aim = cam.matrix_world.to_quaternion() @ Vector((0, 0, -1))
        assert aim.dot((Vector(q) - Vector(p)).normalized()) > .99999
        temp = scratch / (key + '.png')
        s.render.filepath = str(temp)
        begin = time.perf_counter()
        result = bpy.ops.render.render(write_still=True)
        duration = time.perf_counter() - begin
        assert result == {'FINISHED'} and s.camera == cam and temp.stat().st_size > 12000
        # Atomic publication that cannot replace another session's file.
        os.link(temp, path)
        temp.unlink()
        record = dict(take=t.name, frame=i, datetime=time.time(), seconds=round(duration, 5),
                      size=list(SIZE if motion else STILL_SIZE), ss=t.samples,
                      camera=[p, q, lens, distance], bytes=path.stat().st_size)
        print('FRAME', t.name, i, 'TIME', round(duration, 3), flush=True)
        with (scratch / 'render.jsonl').open('a') as log:
            log.write(json.dumps(record) + '\n')


if __name__ == '__main__':
    mode, tmp = sys.argv[sys.argv.index('--')+1:]
    assert Path.cwd() == ROOT and mode in ('stills', *MOTION)
    motion = mode in MOTION
    folder = ROOT / 'reel' / ('a/' + mode if motion else 'stills')
    scratch = Path(tmp).resolve()
    assert scratch.parent == ROOT / 'preview/promo_extra'
    scene = D.scenes['凌水 · 大连理工大学']
    bpy.context.window.scene = scene
    camera = setup(scene, SIZE if motion else STILL_SIZE, motion)
    folder.mkdir(parents=True, exist_ok=True)
    if motion:
        render(scene, camera, moving(mode), True, folder, scratch)
    else:
        for name in STILL_NAMES:
            render(scene, camera, still(name), False, folder, scratch)
