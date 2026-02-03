bl_info = {
    "name": "Grid Cube & Merge Tool",
    "author": "",
    "version": (1, 0, 0),
    "blender": (3, 0, 0),
    "location": "View3D > Sidebar > Grid Cubes",
    "description": "Create grid cubes and merge meshes with shared faces",
    "category": "Object",
}
import bpy
import bmesh
import math



def show_popup(message, title="Warning"):
    def draw(self, context):
        self.layout.label(text=message)

    bpy.context.window_manager.popup_menu(draw, title=title, icon='ERROR')


class GridCubeProperties(bpy.types.PropertyGroup):
    n: bpy.props.IntProperty(
        name="N",
        description="Number of cubes (<20)",
        default=4,
        min=1
    )



class OBJECT_OT_create_grid_cubes(bpy.types.Operator):
    bl_idname = "object.create_grid_cubes"
    bl_label = "Create Grid Cubes"

    def execute(self, context):
        n = context.scene.grid_cube_props.n

        if n >= 20:
            show_popup("The number is out of range (must be < 20)")
            return {'CANCELLED'}

        col_name = "Grid_Cubes"
        if col_name not in bpy.data.collections:
            cube_col = bpy.data.collections.new(col_name)
            context.scene.collection.children.link(cube_col)
        else:
            cube_col = bpy.data.collections[col_name]

        m = math.ceil(math.sqrt(n))
        cube_size = 2.0
        spacing = cube_size

        count = 0
        for i in range(m):
            for j in range(m):
                if count >= n:
                    break

                bpy.ops.mesh.primitive_cube_add(
                    size=2,
                    location=(i * spacing, j * spacing, 0)
                )

                obj = context.active_object
                if obj.name not in cube_col.objects:
                    cube_col.objects.link(obj)
                for col in obj.users_collection:
                    if col != cube_col:
                        col.objects.unlink(obj)

                count += 1

        return {'FINISHED'}


class OBJECT_OT_delete_selected(bpy.types.Operator):
    bl_idname = "object.delete_selected_cubes"
    bl_label = "Delete Selected"

    @classmethod
    def poll(cls, context):
        return context.mode == 'OBJECT' and context.selected_objects

    def execute(self, context):
        bpy.ops.object.mode_set(mode='OBJECT')
        bpy.ops.object.delete()
        return {'FINISHED'}



class OBJECT_OT_merge_meshes(bpy.types.Operator):
    bl_idname = "object.merge_meshes_with_face"
    bl_label = "Merge Meshes"

    @classmethod
    def poll(cls, context):
        return (
            context.mode == 'OBJECT' and
            len([o for o in context.selected_objects if o.type == 'MESH']) >= 2
        )

    def execute(self, context):
        meshes = [o for o in context.selected_objects if o.type == 'MESH']

        # Ensure Object Mode
        bpy.ops.object.mode_set(mode='OBJECT')

        # Set active object
        context.view_layer.objects.active = meshes[0]

        # Join meshes
        bpy.ops.object.join()

        obj = context.active_object

        # Switch to Edit Mode
        bpy.ops.object.mode_set(mode='EDIT')

        bm = bmesh.from_edit_mesh(obj.data)
        bm.faces.ensure_lookup_table()

        face_map = {}
        faces_to_delete = []

        for face in bm.faces:
            key = frozenset(tuple(v.co) for v in face.verts)
            if key in face_map:
                faces_to_delete.append(face)
            else:
                face_map[key] = face

        if not faces_to_delete:
            bpy.ops.object.mode_set(mode='OBJECT')
            self.report({'WARNING'}, "Meshes do not share a common face")
            return {'CANCELLED'}

        bmesh.ops.delete(bm, geom=faces_to_delete, context='FACES')
        bmesh.ops.remove_doubles(bm, verts=bm.verts, dist=0.0001)

        bmesh.update_edit_mesh(obj.data)
        bpy.ops.object.mode_set(mode='OBJECT')

        return {'FINISHED'}

class VIEW3D_PT_grid_cube_panel(bpy.types.Panel):
    bl_label = "Grid Cubes"
    bl_idname = "VIEW3D_PT_grid_cube_panel"
    bl_space_type = 'VIEW_3D'
    bl_region_type = 'UI'
    bl_category = 'Grid Cubes'

    def draw(self, context):
        layout = self.layout
        props = context.scene.grid_cube_props

        layout.prop(props, "n")
        layout.operator("object.create_grid_cubes", icon='MESH_CUBE')
        layout.separator()
        layout.operator("object.delete_selected_cubes", icon='TRASH')
        layout.separator()
        layout.operator("object.merge_meshes_with_face", icon='AUTOMERGE_ON')



classes = (
    GridCubeProperties,
    OBJECT_OT_create_grid_cubes,
    OBJECT_OT_delete_selected,
    OBJECT_OT_merge_meshes,
    VIEW3D_PT_grid_cube_panel,
)

def register():
    for cls in classes:
        bpy.utils.register_class(cls)
    bpy.types.Scene.grid_cube_props = bpy.props.PointerProperty(type=GridCubeProperties)

def unregister():
    for cls in reversed(classes):
        bpy.utils.unregister_class(cls)
    del bpy.types.Scene.grid_cube_props


if __name__ == "__main__":
    register()
