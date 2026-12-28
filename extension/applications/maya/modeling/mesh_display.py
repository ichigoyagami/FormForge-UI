"""Mesh display operations shared by the Maya and Quad Draw interfaces.

These operators own context conversion and data edits so menus do not depend on
Blender operators that only poll successfully in one particular component mode.
"""

from __future__ import annotations

import bpy
import bmesh
from bpy.props import EnumProperty


class FORGE_OT_mesh_display(bpy.types.Operator):
    bl_idname = "formforge.mesh_display"
    bl_label = "Mesh Display"
    bl_options = {"REGISTER", "UNDO"}

    action: EnumProperty(items=(
        ("REVERSE_NORMALS", "Reverse Normals", "Reverse selected faces, or all faces in Object mode"),
        ("SOFTEN_EDGES", "Soften Edges", "Clear sharpness and use smooth face shading"),
        ("HARDEN_EDGES", "Harden Edges", "Mark selected edges sharp"),
    ))

    @classmethod
    def poll(cls, context):
        return context.active_object is not None and context.active_object.type == "MESH"

    def execute(self, context):
        obj = context.active_object
        was_edit = obj.mode == "EDIT"
        if was_edit:
            bm = bmesh.from_edit_mesh(obj.data)
        else:
            bm = bmesh.new()
            bm.from_mesh(obj.data)

        try:
            if self.action == "REVERSE_NORMALS":
                faces = [face for face in bm.faces if face.select] if was_edit else list(bm.faces)
                if not faces:
                    self.report({"WARNING"}, "No faces selected")
                    return {"CANCELLED"}
                bmesh.ops.reverse_faces(bm, faces=faces)
            else:
                edges = [edge for edge in bm.edges if edge.select] if was_edit else list(bm.edges)
                if not edges:
                    self.report({"WARNING"}, "No edges selected")
                    return {"CANCELLED"}
                hard = self.action == "HARDEN_EDGES"
                for edge in edges:
                    edge.smooth = not hard
                if not hard:
                    faces = [face for face in bm.faces if face.select] if was_edit else list(bm.faces)
                    for face in faces:
                        face.smooth = True

            bm.normal_update()
            if was_edit:
                bmesh.update_edit_mesh(obj.data, loop_triangles=True, destructive=False)
            else:
                bm.to_mesh(obj.data)
                obj.data.update()
        finally:
            if not was_edit:
                bm.free()

        label = dict(
            REVERSE_NORMALS="Normals reversed",
            SOFTEN_EDGES="Edges softened",
            HARDEN_EDGES="Edges hardened",
        )[self.action]
        self.report({"INFO"}, label)
        return {"FINISHED"}


CLASSES = (FORGE_OT_mesh_display,)


def register():
    for cls in CLASSES:
        bpy.utils.register_class(cls)


def unregister():
    for cls in reversed(CLASSES):
        bpy.utils.unregister_class(cls)
