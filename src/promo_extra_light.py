"""Lighting in scene-linear space, using the film's skies, AgX and Cycles sun."""
from math import atan2, degrees, radians, cos, sin
import bpy
from mathutils import Vector

import afterlight
import atmosphere
import light
from filmplan import world

D = bpy.data
SUN = '秋日 · 主日光'


def prepare(s):
    # The release rig keys exposure, the mist graph, sun, window emission and
    # street lights at cuts. Disconnect these only in this unsaved process.
    s.animation_data_clear()
    if s.node_tree:
        s.node_tree.animation_data_clear()
    s.world = D.worlds.new('补渲 · 天光')
    sun, = [o for o in s.objects if o.type == 'LIGHT' and o.data.type == 'SUN']
    sun.animation_data_clear()
    sun.data.animation_data_clear()
    sun.name = SUN
    assert D.objects[SUN] == sun
    for lamp in D.lights:
        if lamp.get('暮色'):
            lamp.animation_data_clear()
    for m in D.materials:
        if m.get('入夜') and m.node_tree:
            m.node_tree.animation_data_clear()
    afterlight.apply('day')


def dome(s, mode, azimuth, sky_energy, tint, irradiance, solar_rgb, haze, mist, exposure):
    # Rotate the existing equirectangular radiance map about world Z. The solar
    # disc, direct light and specular reflections share the new world vector.
    original = atmosphere.config[mode]
    label, native, elevation = original[:3]
    atmosphere.config[mode] = (label, azimuth, elevation, sky_energy, irradiance,
                               solar_rgb, haze, exposure)
    try:
        v = atmosphere.horizon(s, mode)
        atmosphere.mist(s, mode, mist)
    finally:
        atmosphere.config[mode] = original
    tree = s.world.node_tree
    sky = next(n for n in tree.nodes if n.type == 'TEX_ENVIRONMENT')
    new, link = tree.nodes.new, tree.links.new
    direction = new('ShaderNodeTexCoord')
    outward = new('ShaderNodeVectorMath')
    outward.operation = 'SCALE'
    outward.inputs['Scale'].default_value = -1.
    link(direction.outputs['Normal'], outward.inputs[0])
    rotate = new('ShaderNodeVectorRotate')
    rotate.rotation_type = 'Z_AXIS'
    rotate.inputs['Angle'].default_value = radians(native - azimuth)
    link(outward.outputs[0], rotate.inputs['Vector'])
    link(rotate.outputs['Vector'], sky.inputs['Vector'])
    destinations = [wire.to_socket for wire in sky.outputs[0].links]
    grade = new('ShaderNodeMixRGB')
    grade.blend_type = 'MULTIPLY'
    grade.inputs[0].default_value = 1.
    grade.inputs[2].default_value = (*tint, 1.)
    link(sky.outputs[0], grade.inputs[1])
    for socket in destinations:
        link(grade.outputs[0], socket)
    sun = D.objects[SUN]
    if irradiance:
        assert (sun.rotation_euler.to_quaternion() @ Vector((0, 0, 1))).dot(v) > .99999
    else:
        assert sun.data.energy == 0


def emission(material, color, strength):
    shader = material.node_tree.nodes['Principled BSDF']
    shader.inputs['Emission Color'].default_value = (*color, 1.)
    shader.inputs['Emission Strength'].default_value = strength


def library(s):
    afterlight.install(s)
    afterlight.apply('twilight')
    # The lx* glazing is not part of afterlight.glass(). Keep the transparent
    # lobby and reading rooms visible through the original Fresnel mix.
    for key, power in [('lxLobby', .39), ('lxUltra', .78), ('lxBlue', 1.03)]:
        emission(D.materials[key], (1., .60, .243), power)
    # Stable room groups on the two brick piers. One value per room, shared by
    # the upper and lower window panes. Dark rooms retain the original glass.
    variants = {}
    lit = total = 0
    for ob in s.objects:
        if ob.type != 'MESH' or not ob.name.startswith('令希 · '):
            continue
        mesh = ob.data
        glass = {i:m for i,m in enumerate(mesh.materials)
                 if m and m.name.startswith('lxReflection')}
        if not glass:
            continue
        for face in mesh.polygons:
            m = glass.get(face.material_index)
            if m is None or abs(face.normal.z) > .2 or face.area < .08:
                continue
            x, y, z = ob.matrix_world @ face.center
            u = (x+690.7)*cos(radians(77.1)) + (y-243.5)*sin(radians(77.1))
            room = round(u / 2.2)
            level = int((z-27.4-4.969) // 4.241)
            seed = afterlight.seed(f'LX/{room}/{level}')
            total += 1
            if seed % 100 >= 84:
                continue
            lit += 1
            k = (seed // 100) % 4
            key = (m.name, k)
            if key not in variants:
                copy = variants[key] = m.copy()
                copy.name = f'补渲 · 阅览室 {k} · {m.name}'
                emission(copy, (1., .49 + k*.055, .154 + k*.051),
                         (.81, 1.29, 1.93, 1.12)[k])
                copy.cycles.emission_sampling = 'NONE'
            copy = variants[key]
            if mesh.materials.find(copy.name) == -1:
                mesh.materials.append(copy)
            face.material_index = mesh.materials.find(copy.name)
    print('LX_GLAZING', lit, total, flush=True)
    assert total and lit / total > .65
    emission(D.materials['令希 · 乳白灯罩'], (1., .611, .271), 11.)
    # The six globe clusters are modeled in lxstairs.stone(). Mount the light
    # below each opaque crown so the globes do not block the ground illumination.
    for side in (-1, 1):
        for x, y, base, height in [(12.512, -37.755, 2.642, 3.54),
                                   (24.316, -33.264, 3.373, 3.265),
                                   (25.741, -68.517, 2.283, 3.596)]:
            bulb = D.lights.new('补渲 · 庭灯', 'POINT')
            bulb.energy = 315.
            bulb.color = (1., .565, .227)
            bulb.shadow_soft_size = .52
            lamp = D.objects.new(bulb.name, bulb)
            s.collection.objects.link(lamp)
            lamp.location = world('ling', (side*x, y-.24, base+height-.44))


def illuminate(s, t):
    light.design(s, 'day')
    if t.name == 'sunrise':
        dome(s, 'dusk', 54., .405, (1., .94, .89), 5.65, (1., .548, .215),
             (.962, .621, .371), .142, .29)
    elif t.name == 'lakesunset':
        p, _, _, _ = t.here(t.count//2)
        az = degrees(atan2(189.01-p[1], -199.45-p[0]))
        dome(s, 'vesper', az, .38, (1.42, .727, .356), 6.31, (1., .406, .105),
             (.98, .446, .166), .192, .112)
        D.objects[SUN].data.angle = radians(.73)
    elif t.name == 'nightlibrary':
        dome(s, 'twilight', 12., .193, (.24, .44, .94), 0., (1., 1., 1.),
             (.014, .032, .085), 0., .235)
        library(s)
    else:
        if t.dome:
            atmosphere.horizon(s, 'day')
        atmosphere.mist(s, 'day', t.mist)
        s.view_settings.exposure += t.gain
    print('LIGHT', t.name, tuple(D.objects[SUN].location),
          D.objects[SUN].data.energy, s.view_settings.exposure, flush=True)
