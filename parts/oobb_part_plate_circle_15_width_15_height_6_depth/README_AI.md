# OOBB circle plate, 224 mm diameter, 6 mm thick

[Source](../../config/part_details/oobb_part_plate_circle_15_width_15_height_6_depth/working.yaml) / [Build guide](../../SOLIDCRAFT_MIGRATION.md) / [Printed piece](part_1/) / [Coordinates](holes.csv)

~~~powershell
python action_make_all.py --filter oobb_part_plate_circle_15_width_15_height_6_depth --no-actions --slice
~~~

This rebuilds both native modes, the OpenSCAD and laser files and the selected print project. Add --reuse-cad to retain the existing CAD and studio sheets. A full build updates the combined projects.

Physical fit is untested. Check the pattern before choosing a mating part.
