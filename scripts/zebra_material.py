#!/usr/bin/env python3
"""Zebra (stripe reflection) check: an emission material whose stripes follow the reflection
vector, so kinks and bumps in a surface show as broken or wobbly stripe lines.
Apply temporarily (it remembers and restores the original materials).

In Blender:  ns = {}; exec(open(PATH).read(), ns)
             saved = ns["apply_zebra"](["CarBody"], stripes=12)   # look at the viewport/render
             ns["restore"](saved)
Check:       python zebra_material.py --selftest
"""
import sys

try:
    import bpy
except ImportError:
    bpy = None


def stripe_frequency(stripes):
    """Wave-texture Scale for ~`stripes` black/white pairs across the reflection vector's Z range (-1..1).
    Blender's wave texture uses sin(20 * scale * z), so pairs = 20 * scale * 2 / (2*pi) = 20*scale/pi."""
    if stripes <= 0:
        raise ValueError("stripes must be positive")
    return stripes * 3.141592653589793 / 20


def make_zebra(stripes=12):
    mat = bpy.data.materials.get("ZEBRA_check") or bpy.data.materials.new("ZEBRA_check")
    try:
        mat.use_nodes = True
    except Exception:
        pass
    nt = mat.node_tree
    nt.nodes.clear()
    tc = nt.nodes.new("ShaderNodeTexCoord")
    wave = nt.nodes.new("ShaderNodeTexWave")
    wave.wave_type, wave.bands_direction = "BANDS", "Z"
    wave.inputs["Scale"].default_value = stripe_frequency(stripes)
    ramp = nt.nodes.new("ShaderNodeValToRGB")
    ramp.color_ramp.interpolation = "CONSTANT"
    ramp.color_ramp.elements[1].position = 0.5
    em = nt.nodes.new("ShaderNodeEmission")
    out = nt.nodes.new("ShaderNodeOutputMaterial")
    nt.links.new(tc.outputs["Reflection"], wave.inputs["Vector"])
    nt.links.new(wave.outputs["Fac"], ramp.inputs["Fac"])
    nt.links.new(ramp.outputs["Color"], em.inputs["Color"])
    nt.links.new(em.outputs["Emission"], out.inputs["Surface"])
    return mat


def apply_zebra(object_names, stripes=12):
    if bpy is None:
        raise RuntimeError("run inside Blender")
    mat = make_zebra(stripes)
    saved = {}
    for n in object_names:
        ob = bpy.data.objects[n]
        saved[n] = [s.material.name if s.material else None for s in ob.material_slots]
        if not ob.material_slots:
            ob.data.materials.append(mat)
        for s in ob.material_slots:
            s.material = mat
    return saved


def restore(saved):
    for n, mats in saved.items():
        ob = bpy.data.objects[n]
        if not any(mats):
            ob.data.materials.clear()
            continue
        for s, m in zip(ob.material_slots, mats):
            s.material = bpy.data.materials.get(m) if m else None


def selftest():
    assert abs(stripe_frequency(20) - 3.14159265) < 1e-6
    if bpy is None:
        print("selftest ok (pure checks; Blender checks skipped)")
        return
    bpy.ops.wm.read_factory_settings(use_empty=False)
    cube = bpy.data.objects["Cube"]
    orig = cube.material_slots[0].material.name
    saved = apply_zebra(["Cube"], 12)
    assert cube.material_slots[0].material.name == "ZEBRA_check"
    links = {(l.from_node.bl_idname, l.from_socket.name) for l in bpy.data.materials["ZEBRA_check"].node_tree.links}
    assert ("ShaderNodeTexCoord", "Reflection") in links
    restore(saved)
    assert cube.material_slots[0].material.name == orig
    print("selftest ok: zebra uses the reflection vector; original material restored — blender ok")


if __name__ == "__main__":
    if "--selftest" in sys.argv:
        selftest()
