"""
Blender 5.x Raytraced 3D Branded Hero Packshot (60-frame Transparent RGBA Turntable)
Renders a glossy beveled 3D product box with metallic gold trim, orbit ring, studio strip lights,
and your transparent brand logo cleanly mapped onto the top lid.

Usage:
  blender --background --python hero_packshot_3d.py -- --logo /path/to/logo.png --out /path/to/out_dir
"""
import argparse
import math
import os
import sys
import bpy
from mathutils import Vector


def parse_args():
    argv = sys.argv[sys.argv.index("--") + 1 :] if "--" in sys.argv else []
    p = argparse.ArgumentParser()
    p.add_argument("--logo", required=True, help="Transparent PNG brand logo")
    p.add_argument("--out", required=True, help="Output folder for frame_0001.png..frame_0060.png")
    p.add_argument("--frames", type=int, default=60)
    return p.parse_args(argv)


def main():
    args = parse_args()
    os.makedirs(args.out, exist_ok=True)
    bpy.ops.wm.read_factory_settings(use_empty=True)
    scene = bpy.context.scene

    scene.render.engine = "BLENDER_EEVEE"
    if hasattr(scene.eevee, "use_raytracing"):
        scene.eevee.use_raytracing = True
    if hasattr(scene.eevee, "taa_render_samples"):
        scene.eevee.taa_render_samples = 32
    scene.render.film_transparent = True
    scene.render.resolution_x = 1080
    scene.render.resolution_y = 1080
    scene.render.fps = 30
    scene.frame_start = 1
    scene.frame_end = args.frames
    scene.render.image_settings.file_format = "PNG"
    scene.render.image_settings.color_mode = "RGBA"
    scene.view_settings.view_transform = "AgX"
    scene.view_settings.look = "AgX - High Contrast"

    def make_pbr(name, color, metallic=0.0, rough=0.25, coat=0.75):
        m = bpy.data.materials.new(name)
        m.use_nodes = True
        b = m.node_tree.nodes["Principled BSDF"]
        b.inputs["Base Color"].default_value = (*color, 1.0)
        b.inputs["Metallic"].default_value = metallic
        b.inputs["Roughness"].default_value = rough
        if "Coat Weight" in b.inputs:
            b.inputs["Coat Weight"].default_value = coat
        return m

    mat_box = make_pbr("BrandBox", (0.42, 0.012, 0.018), metallic=0.0, rough=0.28, coat=0.8)
    mat_gold = make_pbr("MetallicGold", (0.98, 0.74, 0.20), metallic=0.96, rough=0.14, coat=0.0)

    # Logo decal material
    mat_logo = bpy.data.materials.new("BrandLogo")
    mat_logo.use_nodes = True
    nt = mat_logo.node_tree
    nt.nodes.clear()
    out = nt.nodes.new("ShaderNodeOutputMaterial")
    bsdf = nt.nodes.new("ShaderNodeBsdfPrincipled")
    bsdf.inputs["Roughness"].default_value = 0.15
    tex = nt.nodes.new("ShaderNodeTexImage")
    tex.image = bpy.data.images.load(args.logo)
    tex.extension = "CLIP"
    nt.links.new(tex.outputs["Color"], bsdf.inputs["Base Color"])
    nt.links.new(tex.outputs["Alpha"], bsdf.inputs["Alpha"])
    nt.links.new(bsdf.outputs["BSDF"], out.inputs["Surface"])

    root = bpy.data.objects.new("HeroRig", None)
    scene.collection.objects.link(root)

    bpy.ops.mesh.primitive_cube_add(size=1.0, location=(0, 0, -0.35))
    box = bpy.context.active_object
    box.scale = (2.25, 2.25, 0.34)
    bpy.ops.object.transform_apply(scale=True)
    bev = box.modifiers.new("Bevel", "BEVEL")
    bev.width = 0.035
    bev.segments = 4
    box.data.materials.append(mat_box)
    bpy.ops.object.shade_smooth()
    box.parent = root

    bpy.ops.mesh.primitive_cube_add(size=1.0, location=(0, 0, -0.22))
    rim = bpy.context.active_object
    rim.scale = (2.28, 2.28, 0.045)
    bpy.ops.object.transform_apply(scale=True)
    rim.data.materials.append(mat_gold)
    bpy.ops.object.shade_smooth()
    rim.parent = root

    bpy.ops.mesh.primitive_plane_add(size=1.0, location=(0, -0.04, -0.174))
    decal = bpy.context.active_object
    decal.scale = (1.80, 0.90, 1.0)
    bpy.ops.object.transform_apply(scale=True)
    decal.data.materials.append(mat_logo)
    decal.parent = root

    bpy.ops.mesh.primitive_torus_add(
        major_radius=1.74, minor_radius=0.026, major_segments=64, minor_segments=16,
        location=(0, 0, 0.06), rotation=(math.radians(20), math.radians(-14), 0),
    )
    ring = bpy.context.active_object
    ring.data.materials.append(mat_gold)
    bpy.ops.object.shade_smooth()
    ring.parent = root

    for name, loc, rot, energy, col in [
        ("KeyStrip", (3.6, -3.8, 3.8), (52, 0, 42), 520, (1.0, 0.94, 0.86)),
        ("RimGold", (-3.5, 3.2, 3.5), (55, 0, -135), 680, (1.0, 0.78, 0.38)),
        ("Fill", (-3.4, -2.6, 1.4), (72, 0, -50), 190, (1.0, 0.45, 0.45)),
    ]:
        ld = bpy.data.lights.new(name, type="AREA")
        ld.energy, ld.size, ld.color = energy, 2.4, col
        lo = bpy.data.objects.new(name, ld)
        lo.location = loc
        lo.rotation_euler = tuple(math.radians(a) for a in rot)
        scene.collection.objects.link(lo)

    cam_d = bpy.data.cameras.new("Cam")
    cam_d.lens = 52
    cam = bpy.data.objects.new("Cam", cam_d)
    cam.location = (0.0, -5.2, 2.55)
    cam.rotation_euler = (Vector((0, 0, 0.08)) - cam.location).to_track_quat("-Z", "Y").to_euler()
    scene.collection.objects.link(cam)
    scene.camera = cam

    for f in range(1, args.frames + 1):
        t = (f - 1) / max(1, args.frames - 1)
        root.rotation_euler = (math.radians(8 + math.sin(t * math.pi) * 6), math.radians(math.sin(t * math.pi * 2) * 5), math.radians(-26 + t * 52))
        root.location = (0, 0, math.sin(t * math.pi * 2.0) * 0.09)
        root.keyframe_insert(data_path="rotation_euler", frame=f)
        root.keyframe_insert(data_path="location", frame=f)
        ring.rotation_euler = (math.radians(20), math.radians(-14), math.radians(t * 180))
        ring.keyframe_insert(data_path="rotation_euler", frame=f)

    scene.render.filepath = os.path.join(args.out, "frame_")
    bpy.ops.render.render(animation=True)
    print(f"Rendered {args.frames} transparent RGBA frames -> {args.out}")


if __name__ == "__main__":
    main()
