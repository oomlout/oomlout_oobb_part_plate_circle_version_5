<!-- oobb-presentation:start -->
# OOBB circle plates

AI-generated images and instructions. Errors possible.

## Summary

Parametric circular OOBB plates for modular prototyping and mounting. This repository includes editable SolidCraft and OpenSCAD sources, print-adjusted STL files and laser-cut outlines.

This is an entirely AI-generated coding project. The generated outputs are included and usually work, but the main purpose of publishing it is to give others a starting point for modifying the project with their own AI tools.

![AI-generated CAD preview of an OOBB plate](parts/oobb_part_plate_circle_5_width_5_height_3_depth/3dpr_presentation.png)

Representative plate: [oobb_part_plate_circle_5_width_5_height_3_depth](parts/oobb_part_plate_circle_5_width_5_height_3_depth/).

## Details

The current generated catalogue contains **14 parts**. [Browse OOBB navigation by size](navigation_oobb/oobb/part/plate/circle/).

Run `python action_make_all.py` to rebuild the configured selection. Run `python working_navigation.py` to refresh only documentation and navigation.

OpenSCAD STL export is disabled in make-all; printable meshes come from SolidCraft. Navigation contains Markdown and OOMP ID text files linking to the canonical files in `parts`.

Run `python render_plates.py` to refresh the studio renders and documentation. Unchanged meshes reuse their existing renders.

Width and height use the 15 mm OOBB grid. Depth is in millimetres. Width equals height and denotes the circle diameter in grid units; outside diameter is size × 15 − 1 mm. Sizes are 3, 5, 7, 9, 11, 13 and 15, each in 3 mm and 6 mm depths. Top and bottom outer edges have the same 1.5 mm rounding as the regular plates. Both the M6 grid and M3 half-grid holes use the original manufacturing allowances. Each part folder contains its files and complete metadata.

## Parts

Choose one plate for the required size. Native nominal and print-adjusted models are alternatives. Application-specific mounting hardware is not included in this catalogue.

## Assembly

Each plate is a single piece. Download its print-adjusted STL and prepare it in your slicer, or use the flat DXF for laser cutting.
<!-- oobb-presentation:end -->
