# OOBB circle plate, 224 mm diameter, 6 mm thick

<!-- workshop:start -->
## Recreate this design

[Design](README.md) · [Edit inputs](../../config/part_details/oobb_part_plate_circle_15_width_15_height_6_depth/working.yaml) · [Resolved record](working.yaml) · [Populated record](../../parts_source/oobb_part_plate_circle_15_width_15_height_6_depth/working.yaml) · [Project workflow](../../README_AI.md)

Full ID `oobb_part_plate_circle_15_width_15_height_6_depth`

Input | Value
---|---
`width` | `15` OOBB
`height` | `15` OOBB
`depth` | `6` mm
`item_specific` | `circle`
`fabrication.form` | `circle`
`fabrication.cut_stock` | `False`
`fabrication.assembly` | `False`
`fabrication.grid_mm` | `15`
`fabrication.edge_allowance_mm` | `1`
`fabrication.rim_radius_mm` | `1.5`

Run this OpenSCAD comparison from the repository root with Python 3.12 and OpenSCAD on PATH. It writes to `build/recreate/`. Print from the verified SolidCraft mesh linked below.

```python
from pathlib import Path
import subprocess
import shutil

part = Path("parts") / "oobb_part_plate_circle_15_width_15_height_6_depth"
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

### Native CAD and print project

After editing the full-ID definition, rebuild the native models and slice the print project from the repository root.

```powershell
python action_make_all.py --filter oobb_part_plate_circle_15_width_15_height_6_depth --no-actions --slice
```

The laser DXF uses nominal hole diameters. The print mesh includes clearance. Use `true.step` for nominal geometry and `3dpr_solidcraft.stl` for printing.

Run this check with PyYAML installed to confirm the saved print project matches the recorded mesh and inspect the final export.

```python
from hashlib import sha256
import json
from pathlib import Path
import yaml

folder = Path("parts") / "oobb_part_plate_circle_15_width_15_height_6_depth"
job = yaml.safe_load((folder / "plates.yaml").read_bytes())["files"][0]
plate = job["plates"][0]
assert plate["part_id"] == folder.name
assert sha256((folder / job["file"]).read_bytes()).hexdigest() == job["sha256"]
for file, digest in zip(plate["source_stls"], plate["source_sha256"], strict=True):
    assert sha256(Path(file).read_bytes()).hexdigest() == digest
report = json.loads((folder / "3dpr_solidcraft_measurements.json").read_bytes())
mesh = report["stl_export"]["final_mesh"]
assert mesh["watertight"] and mesh["positive_volume"]
print(mesh["bounds_mm"], mesh["solid_count"])
import csv
from collections import Counter
with (folder / "holes.csv").open(newline="") as source:
    print(Counter(row["size"] for row in csv.DictReader(source)))
```

**Check the result** — Measure the disc diameter and centre bore. Compare perimeter holes with the selected hole map and retain the native production mesh. Allow a 112 mm sweep radius around the centre. The print uses 6.5 mm and 3.6 mm holes. Use the nominal coordinates for the laser outline. Check the mating hole pattern and fit with the intended hardware.

[Print project](working.3mf) · [Layout SCAD](3dpr.scad) · [Native print mesh](3dpr_solidcraft.stl) · [Plate assignments](plates.yaml) · [Nominal STEP](true.step) · [Hole coordinates](holes.csv) · [Laser DXF](laser_flat.dxf) · [SolidCraft print model](3dpr.solidcraft) · [Print measurements](3dpr_solidcraft_measurements.json) · [Nominal measurements](true_solidcraft_measurements.json) · [First of 1 indexed pieces](part_1/)
<!-- workshop:end -->

[Source](../../config/part_details/oobb_part_plate_circle_15_width_15_height_6_depth/working.yaml) / [Build guide](../../SOLIDCRAFT_MIGRATION.md) / [Printed piece](part_1/) / [Coordinates](holes.csv)

~~~powershell
python action_make_all.py --filter oobb_part_plate_circle_15_width_15_height_6_depth --no-actions --slice
~~~

This rebuilds both native modes, the OpenSCAD and laser files and the selected print project. Add --reuse-cad to retain the existing CAD and studio sheets. A full build updates the combined projects.

Physical fit is untested. Check the pattern before choosing a mating part.
