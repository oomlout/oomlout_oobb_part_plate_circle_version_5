# Regenerate circle plates

The [source definitions](config/part_details/) select seven odd diameters in two depths. Width and height both represent the same diameter in grid units. Each definition has one printed piece.

Use the [build guide](SOLIDCRAFT_MIGRATION.md) for the full native and OpenSCAD workflow. For a checkout containing the validated CAD and studio sheets, run

~~~powershell
python action_make_all.py --reuse-cad --slice
python working_verify.py --require-slice --scad
python presentation/scripts/verify_circle_geometry.py
python presentation/scripts/verify_plates.py
python -m unittest discover -s tests
~~~

This refreshes metadata, labels, printer projects, indexed files, diagrams, downloads and navigation. After geometry changes, use the full build with both backends.
