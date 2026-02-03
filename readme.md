# Grid Cube & Merge Tool (Blender Add-on)

A Blender add-on that allows you to **quickly generate a grid of cubes**, **delete selected cubes**, and **merge multiple mesh objects that share common faces**. This tool is useful for block modeling, prototyping, and procedural layout workflows inside Blender.

---

## 🧩 Add-on Information

* **Name:** Grid Cube & Merge Tool
* **Category:** Object
* **Location:** View3D → Sidebar → Grid Cubes
* **Blender Version:** 3.0+
* **Author:** *(add your name here)*

---

## ✨ Features

### 1. Grid Cube Creation

* Create **N cubes** arranged automatically in a square grid
* User-defined number of cubes (N < 20)
* Cubes are organized into a dedicated collection: `Grid_Cubes`
* Automatic spacing based on cube size

### 2. Delete Selected Cubes

* Delete selected mesh objects in **Object Mode**
* Safe polling ensures operation only when objects are selected

### 3. Merge Meshes with Shared Faces

* Merge two or more selected mesh objects
* Automatically removes **internal shared faces**
* Cleans geometry using:

  * Face comparison
  * Remove doubles
* Prevents merge if no shared face is detected

---

## 📂 Installation

1. Open **Blender**
2. Go to **Edit → Preferences → Add-ons**
3. Click **Install…**
4. Select the `.py` file containing this script
5. Enable the add-on: **Grid Cube & Merge Tool**

---

## ▶️ How to Use

### Accessing the Panel

1. Open the **3D Viewport**
2. Press **N** to open the Sidebar
3. Go to the **Grid Cubes** tab

---

### Create Grid Cubes

1. Set the value of **N** (number of cubes)
2. Click **Create Grid Cubes**
3. Cubes will be generated in a grid layout on the XY plane

⚠️ If N ≥ 20, a warning popup will appear.

---

### Delete Selected Cubes

1. Select one or more objects
2. Click **Delete Selected**

---

### Merge Meshes

1. Select **two or more mesh objects**
2. Click **Merge Meshes**
3. Shared internal faces will be removed automatically

⚠️ If the selected meshes do not share a common face, the operation will be cancelled with a warning.

---

## 🧠 How It Works (Technical Overview)

* Uses `bpy.ops.mesh.primitive_cube_add()` to generate cubes
* Organizes objects using Blender **Collections**
* Uses **BMesh** to:

  * Detect duplicate faces
  * Remove internal geometry
  * Merge vertices (`remove_doubles`)

---

## 🛠 Code Structure

* `GridCubeProperties` – Stores user input (N)
* `OBJECT_OT_create_grid_cubes` – Grid creation logic
* `OBJECT_OT_delete_selected` – Delete operator
* `OBJECT_OT_merge_meshes` – Mesh merging and cleanup
* `VIEW3D_PT_grid_cube_panel` – UI panel

---

## ⚠️ Limitations

* Cube count limited to **less than 20**
* Merge works only for meshes with **exactly matching faces**
* Grid is generated only on the XY plane

---

## 🚀 Future Improvements

* Support rectangular grids (rows × columns)
* Adjustable cube size and spacing
* Boolean-based mesh merging
* Support for non-cube primitives
* Undo-safe merge previews

---

## 📄 License

This add-on is intended for educational and personal use. You are free to modify and extend it.

---

