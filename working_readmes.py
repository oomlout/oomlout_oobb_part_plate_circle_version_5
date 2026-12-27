"""Publish circular plate downloads, coordinates and regeneration notes."""
import csv
import json
from pathlib import Path

from working_hole_map import diagram, positions

ROOT = Path(__file__).resolve().parent
RAW = "https://raw.githubusercontent.com/oomlout/oomlout_oobb_part_plate_circle_version_5/main/parts/"
FILES = dict(stl="3dpr_solidcraft.stl", project="working.3mf", step="true.step",
             laser="laser_flat.dxf", scad="3dpr.scad", diagram="holes.svg", coordinates="holes.csv")


def title(part):
    return f"OOBB circle plate, {part['width']*15-1} mm diameter, {part['depth']} mm thick"


def part_links(source, part, page, link):
    piece, = json.loads((source/"pieces.json").read_bytes())
    leaf = source / piece["folder"]
    config = source.parents[1] / "config/part_details" / source.name / "working.yaml"
    label = piece["links"]["a"]
    holes = positions(source)
    large = sum(h["size"] == "M6" for h in holes)
    def path(name):
        return link(source/name, page)
    lines = [f'[<img src="{link(leaf/"3dpr.png", page)}" alt="{piece["name"]}" width="180">]({link(leaf, page)}/)', "",
             f'[{piece["name"]}]({link(leaf, page)}/) / Plate 1 / Slot 1 / [Code {label.split("/")[-1]}]({label})', "",
             f'[Print STL]({path("3dpr_solidcraft.stl")}) / [OpenSCAD]({path("3dpr.scad")}) / '
             f'[Print STEP]({path("3dpr.step")}) / [Print SolidCraft]({path("3dpr.solidcraft")})', "",
             f'[Nominal STEP]({path("true.step")}) / [Nominal SolidCraft]({path("true.solidcraft")}) / '
             f'[Nominal view]({path("true_presentation.png")}) / [Laser DXF]({path("laser_flat.dxf")})', "",
             f'[Editable definition]({link(config, page)}) / [Build notes]({path("README_AI.md")}) / [Label]({path("label_oomp.svg")})', "",
             "### Hole pattern", "",
             f"{large} M6 holes on the 15 mm grid and {len(holes)-large} additional M3 holes on the 7.5 mm grid. "
             "Print diameters are 6.5 and 3.6 mm. Nominal diameters are 6 and 3 mm. The origin is the centre of the plate.", ""]
    if part["width"] == 7:
        lines += ["**Check the outer positions.** The rounded rim leaves too little clearance for eight M6 holes. "
                  "The crosses show where X and Y are 45 and 15 mm from the centre, in either order and in every quadrant.", ""]
    return lines + [f'[<img src="{path("holes.svg")}" alt="Print hole pattern" width="480">]({path("holes.svg")})', "",
                    f'[Enlarge diagram]({path("holes.svg")}) / [Hole centres and diameters (CSV)]({path("holes.csv")})', ""]


def picker(entries, project, link):
    groups = {}
    lines = ["### Choose a size", "", "Select the depth to open a plate. Diameter and depth are in millimetres. "
             "The outside diameter is measured across the widest part of the rounded edge. "
             "Both thicknesses have the same hole centres.", "",
             "| Diameter | M6 | M3 | Depth |", "| --- | --- | --- | --- |"]
    with (project/"sizes.csv").open("w", encoding="utf-8", newline="") as stream:
        writer = csv.writer(stream, lineterminator="\n")
        writer.writerow(("grid","diameter_mm","depth_mm","m6_count","m3_count","id",*FILES))
        for folder, part in sorted(entries, key=lambda e:(e[1]["width"],e[1]["depth"])):
            width, depth = part["width"], part["depth"]
            holes = positions(folder)
            large = sum(h["size"] == "M6" for h in holes)
            small = len(holes)-large
            group = groups.setdefault(width, (large,small,[]))
            if group[:2] != (large,small):
                raise ValueError(f"Inconsistent pattern for size {width}")
            group[2].append(f"[{depth}]({link(folder, project/'README.md')}/)")
            writer.writerow((width,15*width-1,depth,large,small,folder.name,
                             *(RAW+folder.name+"/"+name for name in FILES.values())))
    for width, (large,small,options) in groups.items():
        lines.append(f"| {15*width-1} | {large} | {small} | {' / '.join(options)} |")
    lines += ["", "The [size chart](sizes.csv) includes direct links to printer projects, CAD, laser outlines and centre coordinates. "
              "M6 holes are on the 15 mm grid. Smaller M3 holes fill the remaining half-grid positions inside the rim.", ""]
    if 7 in groups:
        example = next(folder for folder, part in entries if part["width"] == 7)
        lines += [f"**104 mm plates** omit eight outer M6 holes to clear the rounded edge. See the "
                  f"[marked positions]({link(example/'holes.svg', project/'README.md')}) before choosing a mounting pattern.", ""]
    return lines


def notes(entries, project):
    lines = ["# Regenerate circle plates", "", "The [source definitions](config/part_details/) select seven odd diameters in two depths. "
             "Width and height both represent the same diameter in grid units. Each definition has one printed piece.", "",
             "Use the [build guide](SOLIDCRAFT_MIGRATION.md) for the full native and OpenSCAD workflow. "
             "For a checkout containing the validated CAD and studio sheets, run", "",
             "~~~powershell", "python action_make_all.py --reuse-cad --slice", "python working_verify.py --require-slice --scad",
             "python presentation/scripts/verify_circle_geometry.py", "python presentation/scripts/verify_plates.py",
             "python -m unittest discover -s tests", "~~~", "",
             "This refreshes metadata, labels, printer projects, indexed files, diagrams, downloads and navigation. "
             "After geometry changes, use the full build with both backends.", ""]
    (project/"README_AI.md").write_text("\n".join(lines),encoding="utf-8")
    for folder, part in entries:
        holes = positions(folder)
        (folder/"holes.svg").write_text(diagram(part, holes),encoding="utf-8",newline="\n")
        with (folder/"holes.csv").open("w", encoding="utf-8", newline="") as stream:
            out = csv.DictWriter(stream,fieldnames=("x_mm","y_mm","size","nominal_mm","print_mm"),lineterminator="\n")
            out.writeheader()
            out.writerows(holes)
        detail = ["# "+title(part), "", f"[Source](../../config/part_details/{folder.name}/working.yaml) / "
                  "[Build guide](../../SOLIDCRAFT_MIGRATION.md) / [Printed piece](part_1/) / [Coordinates](holes.csv)", "",
                  "~~~powershell", f"python action_make_all.py --filter {folder.name} --no-actions --slice", "~~~", "",
                  "This rebuilds both native modes, the OpenSCAD and laser files and the selected print project. "
                  "Add --reuse-cad to retain the existing CAD and studio sheets. A full build updates the combined projects.", "",
                  "Physical fit is untested. Check the pattern before choosing a mating part.", ""]
        (folder/"README_AI.md").write_text("\n".join(detail),encoding="utf-8")


def main(**kwargs):
    from working_navigation import generate_navigation
    return generate_navigation(ROOT/"parts", selected=kwargs.get("filter",""))


if __name__ == "__main__":
    main()
