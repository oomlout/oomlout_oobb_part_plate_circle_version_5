# Regenerate circle plates

<!-- workshop:start -->
## Recreate the featured design

[Design](parts/oobb_part_plate_circle_5_width_5_height_3_depth/README.md) · [Part notes](parts/oobb_part_plate_circle_5_width_5_height_3_depth/README_AI.md) · [Edit inputs](config/part_details/oobb_part_plate_circle_5_width_5_height_3_depth/working.yaml) · [Resolved record](parts/oobb_part_plate_circle_5_width_5_height_3_depth/working.yaml) · [Populated record](parts_source/oobb_part_plate_circle_5_width_5_height_3_depth/working.yaml)

Full ID `oobb_part_plate_circle_5_width_5_height_3_depth`

Input | Value
---|---
`width` | `5` OOBB
`height` | `5` OOBB
`depth` | `3` mm
`item_specific` | `circle`
`fabrication.form` | `circle`
`fabrication.cut_stock` | `False`
`fabrication.assembly` | `False`
`fabrication.grid_mm` | `15`
`fabrication.edge_allowance_mm` | `1`
`fabrication.rim_radius_mm` | `1.5`

Run from the repository root with Python 3.12 and OpenSCAD on PATH. The output goes to `build/recreate/` under this ID. This exports the committed geometry. Use the source workflow below after changing parameters.

```python
from pathlib import Path
import subprocess
import shutil

part = Path("parts") / "oobb_part_plate_circle_5_width_5_height_3_depth"
output = Path("build") / "recreate" / part.name
output.mkdir(parents=True, exist_ok=True)
cad = shutil.which("openscad")
if not cad:
    raise FileNotFoundError("OpenSCAD")
files = ['3dpr.scad', 'part_1/3dpr.scad']
for name in files:
    dst = output / Path(name).with_suffix(".stl")
    dst.parent.mkdir(parents=True, exist_ok=True)
    subprocess.run([cad, "-o", str(dst), str(part / name)], check=True)
    assert dst.stat().st_size > 84, dst
```

To rebuild from the editable definition, run `python action_make_all.py --filter oobb_part_plate_circle_5_width_5_height_3_depth` from the repository root. This updates published files and can also refresh shared indexes.

**Check the result** — Measure the disc diameter and centre bore. Compare perimeter holes with the selected hole map and retain the native production mesh. Check clearance around the outside through a full turn, including bolt heads and the index. Check the mating hole pattern and fit with the intended hardware.

[Layout SCAD](parts/oobb_part_plate_circle_5_width_5_height_3_depth/3dpr.scad) · [Native print mesh](parts/oobb_part_plate_circle_5_width_5_height_3_depth/3dpr_solidcraft.stl) · [Printer project](parts/oobb_part_plate_circle_5_width_5_height_3_depth/working.3mf) · [Plate assignments](parts/oobb_part_plate_circle_5_width_5_height_3_depth/plates.yaml) · [First of 1 indexed pieces](parts/oobb_part_plate_circle_5_width_5_height_3_depth/part_1/)

## Rebuild the documentation

Edit the full-ID YAML in `config/part_details/` and preserve its taxonomy.

Edit [working_ai.yaml](working_ai.yaml) for descriptions, links and individual design notes. The [templates](showcase/templates/) control the layout. Install the documentation dependencies with `python -m pip install -r showcase/requirements.txt`.

Each design has its own `parts/<full-id>/README_AI.md`. Run `python working_showcase.py` to refresh the workshop sections and `python working_showcase.py --check` to detect drift. Run `python working_showcase.py --render` to rebuild the [Blender scene](showcase/workshop.blend).
<!-- workshop:end -->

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
