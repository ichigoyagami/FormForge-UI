"""Topology-locked subdivision level exchange for the ZBrush workspace.

Levels 1+ retain the proven Blender Multires reshape path from FormForge 0.44.
Level 0 updates the persistent base cage directly by ordered OBJ vertex ID.
"""

from __future__ import annotations

import hashlib
import json
import os

import bpy
from bpy.props import BoolProperty, EnumProperty, IntProperty, StringProperty
from bpy_extras.io_utils import ExportHelper, ImportHelper
from mathutils import Vector


def _active_mesh(context):
    obj = context.active_object
    return obj if obj and obj.type == "MESH" else None


def _multires_modifier(obj):
    return next((item for item in obj.modifiers if item.type == "MULTIRES"), None)


def _set_active_only(context, obj):
    for selected in tuple(context.selected_objects):
        selected.select_set(False)
    obj.select_set(True)
    context.view_layer.objects.active = obj


def _level_mesh_snapshot(context, obj):
    evaluated = obj.evaluated_get(context.evaluated_depsgraph_get())
    mesh = evaluated.to_mesh()
    try:
        vertices = [tuple(vertex.co) for vertex in mesh.vertices]
        edges = [tuple(edge.vertices) for edge in mesh.edges]
        faces = [tuple(polygon.vertices) for polygon in mesh.polygons]
        return vertices, edges, faces
    finally:
        evaluated.to_mesh_clear()


def _write_stable_obj(filepath, vertices, faces, object_name):
    with open(filepath, "w", encoding="utf-8", newline="\n") as handle:
        handle.write("# FormForge stable subdivision transfer\n")
        handle.write("# Vertex ID is the 1-based order of each v record.\n")
        handle.write(f"o {object_name}_FormForgeTransfer\n")
        for x, y, z in vertices:
            handle.write(f"v {x:.17g} {y:.17g} {z:.17g}\n")
        for face in faces:
            handle.write("f " + " ".join(str(index + 1) for index in face) + "\n")


def _read_obj_vertex_ids(filepath):
    vertices = []
    with open(filepath, "r", encoding="utf-8-sig", errors="replace") as handle:
        for line_number, line in enumerate(handle, 1):
            fields = line.strip().split()
            if not fields or fields[0] != "v":
                continue
            if len(fields) < 4:
                raise RuntimeError(f"Invalid vertex record on line {line_number}")
            try:
                vertices.append(tuple(float(value) for value in fields[1:4]))
            except ValueError as exc:
                raise RuntimeError(
                    f"Invalid vertex coordinate on line {line_number}"
                ) from exc
    return vertices


def _roundtrip_records(obj):
    try:
        records = json.loads(obj.get("formforge_roundtrip_records", "{}"))
    except (TypeError, ValueError):
        records = {}
    return records if isinstance(records, dict) else {}


class FORGE_OT_multires_roundtrip_export(bpy.types.Operator, ExportHelper):
    bl_idname = "formforge.multires_roundtrip_export"
    bl_label = "Export Subdivision Level"
    bl_description = "Export the visible Multires level for topology-locked editing"
    bl_options = {"REGISTER"}

    filename_ext = ".obj"
    filter_glob: StringProperty(default="*.obj", options={"HIDDEN"})
    file_format: EnumProperty(
        name="Format",
        items=(("OBJ", "Wavefront OBJ", "Stable vertex-ID subdivision exchange"),),
        default="OBJ",
    )
    level: IntProperty(name="Subdivision Level", default=0, min=0, max=12)

    @classmethod
    def poll(cls, context):
        obj = _active_mesh(context)
        return obj is not None and _multires_modifier(obj) is not None

    def invoke(self, context, event):
        obj = _active_mesh(context)
        modifier = _multires_modifier(obj)
        self.level = modifier.sculpt_levels if context.mode == "SCULPT" else modifier.levels
        self.filepath = bpy.path.abspath(f"//{obj.name}_SD{self.level}.obj")
        return ExportHelper.invoke(self, context, event)

    def check(self, _context):
        root, extension = os.path.splitext(self.filepath)
        if extension.lower() != ".obj":
            self.filepath = root + ".obj"
            return True
        return False

    def execute(self, context):
        obj = _active_mesh(context)
        modifier = _multires_modifier(obj)
        if not modifier:
            self.report({"ERROR"}, "The active SubTool has no Multires modifier")
            return {"CANCELLED"}
        if self.level > modifier.total_levels:
            self.report({"ERROR"}, f"Level {self.level} does not exist")
            return {"CANCELLED"}

        original_mode = context.mode
        original_levels = (modifier.levels, modifier.sculpt_levels, modifier.render_levels)
        try:
            if context.mode != "OBJECT":
                bpy.ops.object.mode_set(mode="OBJECT")
            modifier.levels = self.level
            modifier.sculpt_levels = self.level
            _set_active_only(context, obj)
            vertices, edges, faces = _level_mesh_snapshot(context, obj)
            counts = (len(vertices), len(edges), len(faces))
            fingerprint = hashlib.sha256(
                json.dumps({"edges": edges, "faces": faces}, separators=(",", ":")).encode()
            ).hexdigest()
            _write_stable_obj(self.filepath, vertices, faces, obj.name)
            sidecar = self.filepath + ".ffsub.json"
            with open(sidecar, "w", encoding="utf-8") as handle:
                json.dump(
                    {
                        "schema": 2,
                        "object": obj.name,
                        "modifier": modifier.name,
                        "level": self.level,
                        "counts": counts,
                        "topology": fingerprint,
                        "edges": edges,
                        "faces": faces,
                    },
                    handle,
                    separators=(",", ":"),
                )
            records = _roundtrip_records(obj)
            records[str(self.level)] = {"path": self.filepath, "sidecar": sidecar}
            obj["formforge_roundtrip_records"] = json.dumps(records, separators=(",", ":"))
            obj["formforge_roundtrip_path"] = self.filepath
            obj["formforge_roundtrip_format"] = "OBJ"
            obj["formforge_roundtrip_modifier"] = modifier.name
            obj["formforge_roundtrip_level"] = self.level
            obj["formforge_roundtrip_counts"] = counts
            obj["formforge_roundtrip_topology"] = fingerprint
        except (RuntimeError, OSError) as exc:
            self.report({"ERROR"}, f"Subdivision export failed: {exc}")
            return {"CANCELLED"}
        finally:
            modifier.levels, modifier.sculpt_levels, modifier.render_levels = original_levels
            if original_mode == "SCULPT" and context.mode == "OBJECT":
                bpy.ops.object.mode_set(mode="SCULPT")

        self.report({"INFO"}, f"Exported level {self.level}; original SubTool unchanged")
        return {"FINISHED"}


class FORGE_OT_multires_roundtrip_import(bpy.types.Operator, ImportHelper):
    bl_idname = "formforge.multires_roundtrip_import"
    bl_label = "Reimport Subdivision Level"
    bl_description = "Reimport ordered vertex positions into the recorded subdivision level"
    bl_options = {"REGISTER", "UNDO"}

    filename_ext = ".obj"
    filter_glob: StringProperty(default="*.obj", options={"HIDDEN"})
    file_format: EnumProperty(
        name="Format",
        items=(("OBJ", "Wavefront OBJ", "Stable vertex-ID subdivision exchange"),),
        default="OBJ",
    )
    remove_imported_source: BoolProperty(default=True)

    @classmethod
    def poll(cls, context):
        obj = _active_mesh(context)
        return obj is not None and _multires_modifier(obj) is not None

    def invoke(self, context, event):
        obj = _active_mesh(context)
        saved_path = obj.get("formforge_roundtrip_path", "")
        if saved_path:
            self.filepath = saved_path
        return ImportHelper.invoke(self, context, event)

    def execute(self, context):
        target = _active_mesh(context)
        modifier = _multires_modifier(target)
        if not modifier:
            self.report({"ERROR"}, "The active SubTool has no Multires modifier")
            return {"CANCELLED"}

        selected_sidecar = self.filepath + ".ffsub.json"
        if not os.path.isfile(selected_sidecar):
            self.report({"ERROR"}, "Select an OBJ previously exported by FormForge")
            return {"CANCELLED"}
        try:
            with open(selected_sidecar, "r", encoding="utf-8") as handle:
                transfer = json.load(handle)
            expected = tuple(transfer["counts"])
            edges = [tuple(edge) for edge in transfer["edges"]]
            faces = [tuple(face) for face in transfer["faces"]]
            level = int(transfer["level"])
        except (OSError, KeyError, TypeError, ValueError) as exc:
            self.report({"ERROR"}, f"Invalid FormForge subdivision record: {exc}")
            return {"CANCELLED"}
        if level > modifier.total_levels:
            self.report({"ERROR"}, "The recorded subdivision level no longer exists")
            return {"CANCELLED"}

        original_mode = context.mode
        original_levels = (modifier.levels, modifier.sculpt_levels, modifier.render_levels)
        imported_objects = []
        try:
            if context.mode != "OBJECT":
                bpy.ops.object.mode_set(mode="OBJECT")
            positions = _read_obj_vertex_ids(self.filepath)
            if len(positions) != expected[0]:
                raise RuntimeError(
                    f"Vertex-ID mismatch: level {level} expects {expected[0]} vertices, "
                    f"but the OBJ contains {len(positions)}."
                )

            if level == 0:
                base_vertices = target.data.vertices
                if len(base_vertices) != len(positions):
                    raise RuntimeError(
                        f"Base cage has {len(base_vertices)} vertices; OBJ has {len(positions)}."
                    )
                old_positions = [vertex.co.copy() for vertex in base_vertices]
                deltas = [
                    Vector(position) - old_positions[index]
                    for index, position in enumerate(positions)
                ]
                shape_keys = getattr(target.data, "shape_keys", None)
                if shape_keys:
                    for key_block in shape_keys.key_blocks:
                        if len(key_block.data) != len(deltas):
                            raise RuntimeError(
                                f"Shape key '{key_block.name}' does not match the base cage"
                            )
                    for key_block in shape_keys.key_blocks:
                        for index, delta in enumerate(deltas):
                            key_block.data[index].co += delta
                for index, position in enumerate(positions):
                    base_vertices[index].co = position
                target.data.update()
                context.view_layer.update()
            else:
                source_mesh = bpy.data.meshes.new(f"{target.name}_SD{level}_Transfer")
                source_mesh.from_pydata(positions, edges, faces)
                source_mesh.update()
                source = bpy.data.objects.new(source_mesh.name, source_mesh)
                context.collection.objects.link(source)
                imported_objects = [source]

                modifier.levels = level
                modifier.sculpt_levels = level
                for selected in tuple(context.selected_objects):
                    selected.select_set(False)
                source.select_set(True)
                target.select_set(True)
                context.view_layer.objects.active = target
                bpy.ops.object.multires_reshape(modifier=modifier.name)
                if self.remove_imported_source:
                    bpy.data.objects.remove(source, do_unlink=True)
                    imported_objects.remove(source)
        except (RuntimeError, OSError) as exc:
            for imported in imported_objects:
                if imported.name in context.scene.objects:
                    bpy.data.objects.remove(imported, do_unlink=True)
            _set_active_only(context, target)
            self.report({"ERROR"}, f"Subdivision reimport cancelled: {exc}")
            return {"CANCELLED"}
        finally:
            modifier.levels, modifier.sculpt_levels, modifier.render_levels = original_levels
            _set_active_only(context, target)
            if original_mode == "SCULPT" and context.mode == "OBJECT":
                bpy.ops.object.mode_set(mode="SCULPT")

        if level == 0:
            self.report({"INFO"}, "Base level 0 updated; higher Multires detail retained")
        else:
            self.report({"INFO"}, f"Level {level} updated by stable vertex IDs; UVs ignored")
        return {"FINISHED"}


CLASSES = (
    FORGE_OT_multires_roundtrip_export,
    FORGE_OT_multires_roundtrip_import,
)
