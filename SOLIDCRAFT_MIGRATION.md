# Circle plate CAD pipeline

This project follows the regular plate repository's file layout, launchers,
metadata, native publication, laser output, presentation and navigation.
Only circular plates are populated here: sizes 3, 5, 7, 9, 11, 13 and 15,
each at 3 mm and 6 mm depth (14 parts).

## Geometry

`working_oomp_populate.py` defines the exact catalogue. IDs retain width and
height for compatibility, with both equal to the circle size. For example:
`oobb_part_plate_circle_3_width_3_height_3_depth`.

Outside diameter is `size * 15 - 1` mm: 44, 74, 104, 134, 164, 194 and 224 mm.
The solid is centred in XY and runs from Z=0 to the selected depth. Both outside
edges have a 1.5 mm radius matching the regular plates. At 3 mm thickness the
two rounds meet as a semicircular rim; at 6 mm thickness they flank a 3 mm
straight wall. Cylindrical cores and exact toroidal edges describe the body in
both recipes. The project-local `components/rounded_circle` adapter builds the
native equivalent by drilling a full-size cylinder and then filleting its two
outside edges, as the regular plate pipeline does. The native CAD retains an
editable `circle_edge_radius` parameter and `circle_rim_rounding` feature.
Overall diameter and thickness stay unchanged. Both backend recipes use
`oobb_holes`, `holes="all"`, `circle=True`, `diameter=size`,
`both_holes=True` and `diameter_clearance=1.5`. The M6 holes retain the 15 mm
OOBB grid and the M3 holes retain the 7.5 mm half-grid. Circular filtering
removes positions near the rim; smaller holes coincident with M6 holes are
absorbed into the larger holes. The shared finite-hole adapter bounds cutters
to the plate thickness. `true` and `3dpr` retain the shared nominal and printing
allowances respectively; laser allowances remain on the OpenSCAD route.

Size 7 omits eight M6 positions at `(±45, ±15)` and `(±15, ±45)` mm: their
print-adjusted radius would intersect the rounded outer edges. Its M6 array
therefore uses `diameter_clearance=2.25`, while the separate M3 half-grid keeps
the original `1.5` setting. This safe pattern is shared by both thicknesses
and all manufacturing modes. Other sizes retain their original hole layouts.

`working_scad.get_plate` and `working_solidcraft.get_plate` are separate,
editable recipes, with `get_circle` aliases for variant-name dispatch.
`oobb_details.oobb_type: plate` selects the recipe, and the boolean
`run_scad` / `run_solidcraft` fields independently enable the backends.

## Rebuild

Run commands from this repository root:

```powershell
python action_make_all.py
python action_make_plate_3x3x3.py
python working_solidcraft.py --filter oobb_part_plate_circle_3_width_3_height_3_depth --stl --extras
python render_plates.py
python working_navigation.py
```

Make-all populates the source definitions, materializes metadata and labels,
builds OpenSCAD previews and laser DXFs, exports both native modes with STL,
STEP and PNG, renders studio sheets, and refreshes documentation/navigation.
The pilot launcher rebuilds only the size 3, depth 3 circle's CAD.
Native-only generation without flags writes `.solidcraft` files; `--stl`
and `--extras` opt into other formats. `--verify` additionally runs the shared
reference/reopen checks and is disabled by default, as in the original project.

## Dependencies and outputs

`solidcraft/config.json` selects the shared helper and its Python environment.
Override using `OOBB_SOLIDCRAFT_ROOT` / `OOBB_SOLIDCRAFT_PYTHON` if needed.
The legacy Python environment supplies OOBB, OOMP, RoboClick, PyYAML and the
SVG tooling; OpenSCAD must be on PATH. Presentation requires Blender, NumPy
and Pillow. Native build intermediates live in ignored `build/solidcraft`.
Successful builds publish hash-recorded manifests alongside the canonical files
in `parts/<id>/`. Navigation contains only README and OOMP ID text files.

Each part includes nominal/print-adjusted native CAD, STEP and STL, native
previews, manifests, definitions, structure and mesh measurements, OpenSCAD
source/preview, laser source/flat DXF, SVG label, metadata and a README.
`3dpr_presentation.png` and `true_presentation.png` are the studio sheets.

## Validation

```powershell
python -m unittest discover -s tests
python presentation/scripts/verify_circle_geometry.py
python presentation/scripts/verify_plates.py
```

The geometry audit checks the exact size/depth selection, circular outline,
hole grid positions, retained rim, exported mesh dimensions, watertightness,
solid count and analytic volume for both modes. The presentation audit checks
image provenance, dimensions and all relative README links, and produces a
contact sheet under `build/presentation/qa` for visual review.

STL curves are faceted, especially small holes on the larger plates. The audit
checks all mesh vertices against the intended rounded profile and hole boundaries within
0.0001 mm and checks the topology for every through-hole. Analytic circular
volume allows 1% for the polygonal approximation used by the native exporter.
