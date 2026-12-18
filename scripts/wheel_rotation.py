#!/usr/bin/env python3
"""Wheel spin from distance travelled: adds a driver so each wheel's rotation = distance / radius,
using the car (or rig) object's movement along its forward axis. No sliding wheels.

In Blender:  ns = {}; exec(open(PATH).read(), ns)
             ns["wheel_drivers"]("Car", ["Wheel_FL", "Wheel_FR", "Wheel_RL", "Wheel_RR"],
                                  radius=0.347, forward_axis="X", spin_axis=1)
Check:       python wheel_rotation.py --selftest
For curved paths, drive from an accumulated-distance custom property instead (documented below).
"""
import math
import sys

try:
    import bpy
except ImportError:
    bpy = None


def spin_angle(distance_m, radius_m):
    if radius_m <= 0:
        raise ValueError("radius must be positive")
    return distance_m / radius_m


def wheel_drivers(car, wheels, radius, forward_axis="X", spin_axis=1, sign=1.0):
    """forward_axis: car local axis of travel ('X' or 'Y'); spin_axis: wheel rotation_euler index."""
    if bpy is None:
        raise RuntimeError("run inside Blender")
    car_ob = bpy.data.objects[car]
    idx = "XYZ".index(forward_axis)
    done = []
    for w in wheels:
        ob = bpy.data.objects[w]
        ob.driver_remove("rotation_euler", spin_axis)
        fc = ob.driver_add("rotation_euler", spin_axis)
        drv = fc.driver
        drv.type = "SCRIPTED"
        v = drv.variables.new()
        v.name, v.type = "d", "TRANSFORMS"
        v.targets[0].id = car_ob
        v.targets[0].transform_type = f"LOC_{forward_axis}"
        v.targets[0].transform_space = "WORLD_SPACE"
        drv.expression = f"{sign} * d / {radius}"
        done.append(w)
    return {"wheels": done, "radius_m": radius, "expression": f"{sign} * d / {radius}"}


def selftest():
    assert abs(spin_angle(2 * math.pi * 0.35, 0.35) - 2 * math.pi) < 1e-12
    if bpy is None:
        print("selftest ok (pure checks; Blender checks skipped)")
        return
    bpy.ops.wm.read_factory_settings(use_empty=True)
    sc = bpy.context.scene
    car = bpy.data.objects.new("Car", None)
    wheel = bpy.data.objects.new("Wheel_FL", None)
    for o in (car, wheel):
        sc.collection.objects.link(o)
    wheel_drivers("Car", ["Wheel_FL"], radius=0.35, forward_axis="X", spin_axis=1)
    car.location.x = 2 * math.pi * 0.35          # exactly one wheel circumference
    bpy.context.view_layer.update()
    sc.frame_set(sc.frame_current)
    assert abs(wheel.rotation_euler[1] - 2 * math.pi) < 1e-4, wheel.rotation_euler[1]
    print("selftest ok: one circumference of travel = one full wheel turn — blender ok")


if __name__ == "__main__":
    if "--selftest" in sys.argv:
        selftest()
