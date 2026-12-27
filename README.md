<!-- oobb-presentation:start -->
# OOBB circle plates

<!-- workshop:start -->
Build a round platform on a hub. Select the diameter and depth by the usable mounting area around the centre hole.

[Example design](parts/oobb_part_plate_circle_5_width_5_height_3_depth/) · [Print project](parts/oobb_part_plate_circle_5_width_5_height_3_depth/working.3mf) · [Native STL](parts/oobb_part_plate_circle_5_width_5_height_3_depth/3dpr_solidcraft.stl) · [Browse sizes](navigation_oobb/) · [Nominal STEP](parts/oobb_part_plate_circle_5_width_5_height_3_depth/true.step) · [Hole coordinates](parts/oobb_part_plate_circle_5_width_5_height_3_depth/holes.csv) · [All sizes](sizes.csv)

[![a rotary indexing table](showcase/in-use.jpg)](showcase/workshop.blend)

*A 5 × 5 circle plate turns above a black base. Two smaller circle plates raise the rotating face to the yellow index mark. A single M6 bolt locates the centre.* [Open the Blender scene](showcase/workshop.blend) · [Rebuild this example](README_AI.md)

**Before you print** — The 74 mm top plate sweeps a 37 mm radius. Its outer M6 holes on each centreline are 60 mm apart. Keep the index outside the swept edge.

[OOBB system](https://github.com/oomlout/oomlout_oobb_version_5) · [Scene models and hardware](showcase/SOURCES.md) · AI-generated CAD illustration. Check physical fit before use.
<!-- workshop:end -->

[Choose a size](#choose-a-size) / [Size chart (CSV)](sizes.csv) / [Build guide](SOLIDCRAFT_MIGRATION.md) / [Regeneration notes](README_AI.md)

Parametric circular OOBB plates for modular prototyping and mounting. This repository includes editable SolidCraft and OpenSCAD sources, print-adjusted STL files and laser-cut outlines.

This is an entirely AI-generated coding project. The source code is largely unreadable by humans, but usable generated files are included. It is published so others can use their own AI tools to understand, modify and regenerate the design.

AI-generated images and instructions. Errors possible.

[![AI-generated CAD preview of an OOBB plate](parts/oobb_part_plate_circle_5_width_5_height_3_depth/3dpr_presentation.png)](parts/oobb_part_plate_circle_5_width_5_height_3_depth/)

Representative plate: [oobb_part_plate_circle_5_width_5_height_3_depth](parts/oobb_part_plate_circle_5_width_5_height_3_depth/).

## Details

The catalogue has **14 designs**. [Browse by size](navigation_oobb/oobb/part/plate/circle/).

The nominal diameter is 15 mm times the grid size minus 1 mm. The 1.5 mm edge rounds meet on a 3 mm plate. On a 6 mm plate they leave a 3 mm straight wall between them.

## Parts

### Choose a size

Select the depth to open a plate. Diameter and depth are in millimetres. The outside diameter is measured across the widest part of the rounded edge. Both thicknesses have the same hole centres.

| Diameter | M6 | M3 | Depth |
| --- | --- | --- | --- |
| 44 | 5 | 8 | [3](parts/oobb_part_plate_circle_3_width_3_height_3_depth/) / [6](parts/oobb_part_plate_circle_3_width_3_height_6_depth/) |
| 74 | 13 | 36 | [3](parts/oobb_part_plate_circle_5_width_5_height_3_depth/) / [6](parts/oobb_part_plate_circle_5_width_5_height_6_depth/) |
| 104 | 29 | 92 | [3](parts/oobb_part_plate_circle_7_width_7_height_3_depth/) / [6](parts/oobb_part_plate_circle_7_width_7_height_6_depth/) |
| 134 | 57 | 164 | [3](parts/oobb_part_plate_circle_9_width_9_height_3_depth/) / [6](parts/oobb_part_plate_circle_9_width_9_height_6_depth/) |
| 164 | 89 | 244 | [3](parts/oobb_part_plate_circle_11_width_11_height_3_depth/) / [6](parts/oobb_part_plate_circle_11_width_11_height_6_depth/) |
| 194 | 121 | 352 | [3](parts/oobb_part_plate_circle_13_width_13_height_3_depth/) / [6](parts/oobb_part_plate_circle_13_width_13_height_6_depth/) |
| 224 | 161 | 472 | [3](parts/oobb_part_plate_circle_15_width_15_height_3_depth/) / [6](parts/oobb_part_plate_circle_15_width_15_height_6_depth/) |

The [size chart](sizes.csv) includes direct links to printer projects, CAD, laser outlines and centre coordinates. M6 holes are on the 15 mm grid. Smaller M3 holes fill the remaining half-grid positions inside the rim.

**104 mm plates** omit eight outer M6 holes to clear the rounded edge. See the [marked positions](parts/oobb_part_plate_circle_7_width_7_height_3_depth/holes.svg) before choosing a mounting pattern.

<!-- oobb-print-projects:start -->
## 3D Print

The combined 3MFs and plate summary are in [`output/main/`](output/main/). See the [print plate guide](output/main/README.md) for plate names and settings. Each design has its own printer files in `parts/<id>/`.
<!-- oobb-print-projects:end -->

## Assembly

Each plate prints as one piece. Use the production STL or the matching printer project. The flat laser alternative has straight edges. Supply hardware to suit the mating part.
<!-- oobb-presentation:end -->
