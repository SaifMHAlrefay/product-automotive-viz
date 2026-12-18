#!/usr/bin/env python3
"""Automotive studio rig around a target: overhead light ceiling, two side strip lights at waist
height, two rear rim kickers. All area lights, in collection "Studio_Lights" (replaced on rerun).

In Blender:  ns = {}; exec(open(PATH).read(), ns)
             ns["car_studio_lights"]("Car", car_length=4.6, car_width=2.0, ceiling_w=1200)
Check:       python car_studio_lights.py --selftest
"""
import math
import sys

try:
    import bpy
    from mathutils import Vector
except ImportError:
    bpy = None


def layout(length=4.6, width=2.0, height=1.2):
    """Light specs relative to the car centre (x = length axis)."""
    return [
        dict(name="Ceiling", loc=(0, 0, height + 2.6), size=(length * 1.3, width * 1.6), power_k=1.0, aim=(0, 0, 0)),
        dict(name="Strip_L", loc=(0, width / 2 + 2.2, 0.9), size=(length * 1.2, 0.25), power_k=0.35, aim=(0, 0, 0.6)),
        dict(name="Strip_R", loc=(0, -width / 2 - 2.2, 0.9), size=(length * 1.2, 0.25), power_k=0.35, aim=(0, 0, 0.6)),
        dict(name="Rim_L", loc=(-length / 2 - 2.5, width / 2 + 1.5, 1.6), size=(0.6, 1.5), power_k=0.5, aim=(0, 0, 0.7)),
        dict(name="Rim_R", loc=(-length / 2 - 2.5, -width / 2 - 1.5, 1.6), size=(0.6, 1.5), power_k=0.5, aim=(0, 0, 0.7)),
    ]


def car_studio_lights(target=None, car_length=4.6, car_width=2.0, car_height=1.2, ceiling_w=1000.0):
    if bpy is None:
        raise RuntimeError("run inside Blender")
    bpy.context.view_layer.update()
    sc = bpy.context.scene
    t = sc.objects.get(target) if isinstance(target, str) else target
    origin = Vector(t.matrix_world.translation) if t else Vector((0, 0, 0))
    yaw = t.matrix_world.to_euler().z if t else 0.0
    rot = Vector((0, 0, 1))
    col = bpy.data.collections.get("Studio_Lights")
    if col:
        for ob in list(col.objects):
            d = ob.data
            bpy.data.objects.remove(ob)
            if d and d.users == 0:
                bpy.data.lights.remove(d)
    else:
        col = bpy.data.collections.new("Studio_Lights")
        sc.collection.children.link(col)
    made = []
    for spec in layout(car_length, car_width, car_height):
        ld = bpy.data.lights.new(f"Studio_{spec['name']}", "AREA")
        ld.shape = "RECTANGLE"
        ld.size, ld.size_y = spec["size"]
        ld.energy = ceiling_w * spec["power_k"]
        ob = bpy.data.objects.new(f"Studio_{spec['name']}", ld)
        col.objects.link(ob)
        loc = Vector(spec["loc"])
        loc.rotate(__import__("mathutils").Matrix.Rotation(yaw, 3, rot))
        ob.location = origin + loc
        aim = origin + Vector(spec["aim"])
        ob.rotation_euler = (aim - ob.location).to_track_quat("-Z", "Y").to_euler()
        made.append({"name": ob.name, "W": round(ld.energy), "size": spec["size"]})
    return {"collection": col.name, "lights": made}


def selftest():
    L = layout()
    assert len(L) == 5 and L[0]["loc"][2] > 3 and L[1]["loc"][1] > 0 > L[2]["loc"][1]
    if bpy is None:
        print("selftest ok (pure checks; Blender checks skipped)")
        return
    bpy.ops.wm.read_factory_settings(use_empty=False)
    car_studio_lights("Cube")
    r = car_studio_lights("Cube", ceiling_w=800)
    col = bpy.data.collections["Studio_Lights"]
    bpy.context.view_layer.update()
    ceil = bpy.data.objects["Studio_Ceiling"]
    down = ceil.matrix_world.to_quaternion() @ Vector((0, 0, -1))
    assert len(col.objects) == 5 and down.z < -0.99 and ceil.data.energy == 800, (len(col.objects), down)
    print("selftest ok: 5 studio lights, ceiling points down at 800 W, rerun replaces rig — blender ok")


if __name__ == "__main__":
    if "--selftest" in sys.argv:
        selftest()
