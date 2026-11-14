# Circle plate catalogue presentation

AI-generated images and instructions. Errors possible.

Run `python render_plates.py` from the repository root to render all 14 active
part sizes and refresh their READMEs and navigation. For one size, use
`python render_plates.py --filter oobb_part_plate_circle_5_width_5_height_3_depth`.
The script also works from another working directory using its absolute path.
`python action_make_all.py` runs presentation after CAD publication.

Python dependencies: NumPy, Pillow and PyYAML. Blender is discovered on PATH or
under the standard Windows installation folder; override with `BLENDER_EXE`
or `--blender`. The current build uses Blender 5.2.
Two Blender workers render separate meshes; use `--workers 1` to reduce GPU
memory use. Interrupted runs resume from complete cached view pairs.

The worker is vendored from `oomlout_oobb_version_5/presentation/scripts/render_catalogue.py`.
The local worker enables GPU denoising when an OptiX device is available.
It follows the base `RENDER_STYLE.md`, `presentation/STYLE.md` and
`presentation/CATALOGUE.md`: unchanged production STL meshes, orthographic
angled and top views, satin teal PLA (#00B1B7 converted from sRGB to linear),
soft lights and an open warm-white background that keeps holes clear.
These are single-piece plates; no hardware or assembly setting is invented.
The image envelope is measured from the mesh, not a hole-spacing specification.

Each part has `3dpr_presentation.png` and `true_presentation.png`, 1600 × 1000 px,
beside the production meshes. Both include an AI notice. Canonical part pages
show the print-adjusted sheet; both variants are available in the part folder.
Navigation references the same images without copying them.

`catalogue.json` records source and image SHA256 hashes, measured dimensions,
the Blender version and worker hash. Unchanged published sheets are reused.
Changed geometry, renderer or Blender version invalidates the cache. `--force`
also refreshes lighting/driver-dependent output. Raw views and logs are under
ignored `build/presentation/`; only final sheets and provenance are published.
No duplicate images or Blender scene files are stored in the catalogue.

Review the representative size 5 circle at 3 mm depth before the batch, then review contact
sheets including all seven diameters and both depths. Digital rendering does not
establish physical print quality or fit.

Run `python presentation/scripts/verify_plates.py` after generation. It checks
all source/image hashes, image sizes, README links and lightweight navigation,
then writes contact sheets and an audit to ignored `build/presentation/qa/`.

## Build review — 14 November 2026

All 14 circle plates have nominal and print-adjusted sheets: 28 sheets and
56 views. All plates now have 1.5 mm rounded top and bottom outer edges.
The complete contact sheet, both size 3 thicknesses and the corrected size 7
example were visually reviewed; no missing or clipped geometry was observed.
All 56 presentation source/image hashes and 156 local README links pass.
Every part matches the original regular plate's 27-file output set.

The geometry audit passes for all 28 STL meshes: single watertight solids,
correct dimensions, rounded edge profiles, complete through-hole topology and
matching OpenSCAD/native definitions. All 196 published CAD artifact hashes
match. The largest analytic-circle versus tessellated-mesh volume difference
is 0.575%. All 38 unit tests pass. Higher-resolution OpenSCAD pilot exports
agree with the native meshes on bounds and topology, with less than 0.03%
volume difference. All 28 published definitions match the current circle
recipe. Size 7 omits the eight outer M6 positions that would intersect the
rounded rim with printing allowances; its M3 grid is unchanged.
These checks validate the digital outputs;
physical printing and fit have not been tested.

