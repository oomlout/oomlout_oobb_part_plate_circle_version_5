# OOBB circle plate, 74 mm diameter, 3 mm thick

<!-- workshop:start -->
## Recreate this design

[Design](README.md) · [Edit inputs](../../config/part_details/oobb_part_plate_circle_5_width_5_height_3_depth/working.yaml) · [Resolved record](working.yaml) · [Populated record](../../parts_source/oobb_part_plate_circle_5_width_5_height_3_depth/working.yaml) · [Project workflow](../../README_AI.md)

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

[Layout SCAD](3dpr.scad) · [Native print mesh](3dpr_solidcraft.stl) · [Printer project](working.3mf) · [Plate assignments](plates.yaml) · [First of 1 indexed pieces](part_1/)
<!-- workshop:end -->

[Source](../../config/part_details/oobb_part_plate_circle_5_width_5_height_3_depth/working.yaml) / [Build guide](../../SOLIDCRAFT_MIGRATION.md) / [Printed piece](part_1/) / [Coordinates](holes.csv)

~~~powershell
python action_make_all.py --filter oobb_part_plate_circle_5_width_5_height_3_depth --no-actions --slice
~~~

This rebuilds both native modes, the OpenSCAD and laser files and the selected print project. Add --reuse-cad to retain the existing CAD and studio sheets. A full build updates the combined projects.

Physical fit is untested. Check the pattern before choosing a mating part.
