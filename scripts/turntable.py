#!/usr/bin/env python3
"""Perfect-loop turntable: rotates an object (or a pivot empty parenting a collection) 360 deg over
N frames with linear interpolation, so frame N+1 would equal frame 1 (no duplicate frame).

In Blender:  ns = {}; exec(open(PATH).read(), ns)
             ns["turntable"]("Car", seconds=8, fps=30)                  # object
             ns["turntable"](collection="Product", seconds=6)           # whole collection via pivot
Check:       python turntable.py --selftest
"""
import math
import sys

try:
    import bpy
except ImportError:
    bpy = None


def loop_keys(frames, start=1, direction=1):
    """Key at start (0 deg) and at start+frames (360 deg); render range start..start+frames-1."""
    return [(start, 0.0), (start + frames, direction * 2 * math.pi)], (start, start + frames - 1)


def _fcurves(idblock):
    ad = idblock.animation_data
    act = ad.action if ad else None
    if act is None:
        return []
    if hasattr(act, "fcurves"):
        return list(act.fcurves)
    out = []
    for layer in act.layers:
        for strip in layer.strips:
            cb = strip.channelbag(ad.action_slot)
            if cb:
                out.extend(cb.fcurves)
    return out


def turntable(obj=None, collection=None, seconds=8.0, fps=None, start=1, clockwise=False):
    if bpy is None:
        raise RuntimeError("run inside Blender")
    sc = bpy.context.scene
    fps = fps or round(sc.render.fps / sc.render.fps_base)
    frames = round(seconds * fps)
    if collection:
        pivot = bpy.data.objects.new(f"TT_pivot_{collection}", None)
        sc.collection.objects.link(pivot)
        for o in bpy.data.collections[collection].objects:
            if o.parent is None:
                o.parent = pivot
        target = pivot
    else:
        target = bpy.data.objects[obj]
    keys, rng = loop_keys(frames, start, -1 if clockwise else 1)
    base = target.rotation_euler.z
    for f, a in keys:
        target.rotation_euler.z = base + a
        target.keyframe_insert("rotation_euler", index=2, frame=f)
    for fc in _fcurves(target):
        for kp in fc.keyframe_points:
            kp.interpolation = "LINEAR"
    target.rotation_euler.z = base
    sc.frame_start, sc.frame_end = rng
    sc.render.fps, sc.render.fps_base = fps, 1
    return {"object": target.name, "frames": frames, "range": list(rng), "deg_per_frame": round(360 / frames, 4)}


def selftest():
    keys, rng = loop_keys(240, 1)
    assert rng == (1, 240) and keys[1] == (241, 2 * math.pi)
    if bpy is None:
        print("selftest ok (pure checks; Blender checks skipped)")
        return
    bpy.ops.wm.read_factory_settings(use_empty=False)
    sc = bpy.context.scene
    r = turntable("Cube", seconds=4, fps=30)
    cube = bpy.data.objects["Cube"]
    sc.frame_set(61)
    assert abs(math.degrees(cube.rotation_euler.z) - 180) < 1e-3, cube.rotation_euler.z
    sc.frame_set(120)
    assert abs(math.degrees(cube.rotation_euler.z) - 357) < 1e-3
    print("selftest ok: 120-frame loop, 180 deg at frame 61, 357 deg on the last frame (no duplicate) — blender ok")


if __name__ == "__main__":
    if "--selftest" in sys.argv:
        selftest()
