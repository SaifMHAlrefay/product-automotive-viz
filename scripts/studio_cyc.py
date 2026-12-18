#!/usr/bin/env python3
"""Seamless cyc backdrop: floor + curved cove + back wall at real size, smooth shaded.

In Blender:  ns = {}; exec(open(PATH).read(), ns)
             ns["studio_cyc"](width=24, depth=16, height=8, radius=3.5)      # car-sized studio
             ns["studio_cyc"](width=3, depth=2.5, height=1.5, radius=0.6)     # tabletop product
Check:       python studio_cyc.py --selftest
"""
import math
import sys

try:
    import bpy
    import bmesh
except ImportError:
    bpy = None


def profile(depth, height, radius, segments=16):
    """2D (y, z) profile: floor from front to cove start, quarter circle, wall up."""
    pts = [(-depth / 2, 0.0), (depth / 2 - radius, 0.0)]
    cy, cz = depth / 2 - radius, radius
    for i in range(1, segments):
        a = -math.pi / 2 + (math.pi / 2) * i / segments
        pts.append((cy + radius * math.cos(a), cz + radius * math.sin(a)))
    pts += [(depth / 2, radius), (depth / 2, height)]
    return pts


def studio_cyc(width=24.0, depth=16.0, height=8.0, radius=3.5, segments=16, name="Studio_Cyc", grey=0.18, roughness=0.6):
    """grey: 0.18 mid-grey (moody car studio, controllable); ~0.8 for white e-commerce looks."""
    if bpy is None:
        raise RuntimeError("run inside Blender")
    prof = profile(depth, height, radius, segments)
    bm = bmesh.new()
    left = [bm.verts.new((-width / 2, y, z)) for y, z in prof]
    right = [bm.verts.new((width / 2, y, z)) for y, z in prof]
    for i in range(len(prof) - 1):
        bm.faces.new((left[i], right[i], right[i + 1], left[i + 1]))
    bm.normal_update()
    me = bpy.data.meshes.new(name)
    bm.to_mesh(me)
    bm.free()
    for p in me.polygons:
        p.use_smooth = True
    ob = bpy.data.objects.new(name, me)
    bpy.context.scene.collection.objects.link(ob)
    mat = bpy.data.materials.get("Cyc_Matte") or bpy.data.materials.new("Cyc_Matte")
    if not mat.node_tree or not mat.node_tree.nodes.get("Principled BSDF"):
        try:
            mat.use_nodes = True
        except Exception:
            pass
    bsdf = mat.node_tree.nodes.get("Principled BSDF") if mat.node_tree else None
    if bsdf:
        bsdf.inputs["Base Color"].default_value = (grey, grey, grey, 1)
        bsdf.inputs["Roughness"].default_value = roughness
    ob.data.materials.append(mat)
    return {"object": ob.name, "faces": len(me.polygons), "size_m": [width, depth, height], "cove_radius_m": radius}


def selftest():
    p = profile(10, 6, 2.5, 8)
    assert p[0] == (-5, 0) and p[-1] == (5, 6)
    assert all(math.isclose(math.dist(q, (2.5, 2.5)), 2.5, rel_tol=1e-9) for q in p[2:-2])
    if bpy is None:
        print("selftest ok (pure checks; Blender checks skipped)")
        return
    bpy.ops.wm.read_factory_settings(use_empty=True)
    r = studio_cyc()
    ob = bpy.data.objects[r["object"]]
    zs = [v.co.z for v in ob.data.vertices]
    assert min(zs) == 0 and abs(max(zs) - 8) < 1e-6 and r["faces"] == 18, r
    print(f"selftest ok: cyc {r['size_m']} m with {r['faces']} faces and smooth {r['cove_radius_m']} m cove — blender ok")


if __name__ == "__main__":
    if "--selftest" in sys.argv:
        selftest()
