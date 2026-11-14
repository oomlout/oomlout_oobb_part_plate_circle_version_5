"""Generate native SolidCraft files; additional exports are opt-in."""
import argparse
import copy
import json
import os
from pathlib import Path

PROJECT = Path(__file__).resolve().parent
CAD_API = "solidcraft"
# Optional cosmetic detail for positive screws, nuts and bearings.
RENDER_DETAIL = False
# Generate only native .solidcraft files by default.
EXPORT_STL = False
EXPORT_EXTRAS = False  # STEP and PNG previews.
VERIFY_SOLIDCRAFT = False


def get_plate(thing, **kwargs):
    """Circular plate with both OOBB hole families inside the circular rim."""
    from oobb_solidcraft import api as oobb

    if RENDER_DETAIL:
        kwargs.setdefault("render_detail", True)
    prepare_print = kwargs.get("prepare_print", False)
    width = kwargs.get("width", 3)
    height = kwargs.get("height", width)
    depth = kwargs.get("depth", 3)
    pos = kwargs.get("pos", [0, 0, 0])
    if width != height:
        raise ValueError("Circle plates require equal width and height")

    # Match the regular plates: 1.5 mm rounds on both outside edges.
    edge_radius = 1.5
    radius = (width * 15 - 1) / 2
    if depth < 2 * edge_radius or radius <= 2 * edge_radius:
        raise ValueError("Circle plate is too small for 1.5 mm rounded edges")

    p3 = copy.deepcopy(kwargs)
    p3["type"] = "positive"
    p3["shape"] = "cylinder"
    p3["r"] = radius - edge_radius
    p3["h"] = depth
    p3["pos"] = copy.deepcopy(pos)
    oobb.append_full(thing, **p3)

    if depth > 2 * edge_radius:
        p3 = copy.deepcopy(kwargs)
        p3["type"] = "positive"
        p3["shape"] = "cylinder"
        p3["r"] = radius
        p3["h"] = depth - 2 * edge_radius
        p3["pos"] = [pos[0], pos[1], pos[2] + edge_radius]
        oobb.append_full(thing, **p3)

    # The legacy oring `id` is an inner radius, despite its name.
    # At 3 mm depth the two rounds meet, so emit their shared torus once.
    for z in sorted({edge_radius, depth - edge_radius}):
        p3 = copy.deepcopy(kwargs)
        p3["type"] = "positive"
        p3["shape"] = "oring"
        p3["id"] = radius - 2 * edge_radius
        p3["depth"] = 2 * edge_radius
        p3["pos"] = [pos[0], pos[1], pos[2] + z]
        oobb.append_full(thing, **p3)

    p3 = copy.deepcopy(kwargs)
    p3["type"] = "p"
    p3["shape"] = "oobb_holes"
    p3["both_holes"] = True
    p3["depth"] = depth
    p3["holes"] = "all"
    p3["circle"] = True
    p3["diameter"] = width
    p3["diameter_clearance"] = 1.5
    # The shared circle filter measures from the origin. Expand there first,
    # then translate the completed circle and holes together below.
    p3["pos"] = [0, 0, pos[2]]
    start = len(thing.get("components", []))
    if width == 7:
        # The eight M6 holes at (+/-45, +/-15) and (+/-15, +/-45)
        # intersect the rounded rim with the print allowance. Keep the M3
        # half-grid unchanged and use the same safe M6 layout in both modes.
        p3["both_holes"] = False
        p3["diameter_clearance"] = 2.25
        oobb.append_full(thing, **p3)
        p3 = copy.deepcopy(p3)
        p3["size"] = "oobe"
        p3["radius_name"] = "m3"
        p3["width"] = p3["height"] = p3["diameter"] = width * 2 - 1
        p3["diameter_clearance"] = 1.5
    oobb.append_full(thing, **p3)
    def translate(items):
        for component in items:
            if isinstance(component, list):
                translate(component)
            else:
                component["pos"][0] += pos[0]
                component["pos"][1] += pos[1]
    translate(thing.get("components", [])[start:])

    if prepare_print:
        from oobb_solidcraft._loader import load
        load("prepare_print").prepare_base_for_print(thing, pos, **kwargs)


def get_circle(thing, **kwargs):
    """Dispatch for definitions using the circle variant name."""
    return get_plate(thing, **kwargs)


def build_policy():
    """Share the stdlib-only per-part policy with the normal SCAD Python."""
    import working_cad
    return working_cad


def finite_hole_arrays(oobb):
    # Load this stdlib-only adapter without importing the CAD environment into
    # the user's legacy Python. Both backends execute the same implementation.
    import importlib.util
    config = configuration()
    helper = Path(os.environ.get("OOBB_SOLIDCRAFT_ROOT", config["helper_root"]))
    path = helper / "oobb_solidcraft/hole_arrays.py"
    spec = importlib.util.spec_from_file_location("plate_finite_hole_arrays", path)
    adapter = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(adapter)
    return adapter.finite_hole_arrays(oobb)


# Shared support is stdlib-only here; CAD imports run in the configured Python.
def launch_support():
    import importlib.util
    config = json.loads((PROJECT / "solidcraft/config.json").read_text(encoding="utf-8"))
    helper = Path(os.environ.get("OOBB_SOLIDCRAFT_ROOT", config["helper_root"]))
    path = helper / "components/project_launcher/working.py"
    if not path.is_file():
        raise RuntimeError(f"SolidCraft launcher unavailable: {path}; check solidcraft/config.json")
    spec = importlib.util.spec_from_file_location("_project_solidcraft_launcher", path)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def configuration():
    return launch_support().configuration(PROJECT)


def main(*, solidcraft_context=None, **kwargs):
    context = dict(solidcraft_context or {})
    context.setdefault("export_stl", EXPORT_STL)
    context.setdefault("export_extras", EXPORT_EXTRAS)
    context["verify_solidcraft"] = kwargs.pop("verify_solidcraft", context.get("verify_solidcraft", VERIFY_SOLIDCRAFT))
    return launch_support().main(project_dir=PROJECT, solidcraft_context=context, **kwargs)


def publish(summary):
    if not any(result["status"] == "success" for result in summary["results"]):
        return
    return launch_support().publish(summary, project_dir=PROJECT)


def worker(part_filter, modes, *, export_stl=False, export_extras=False, verify_solidcraft=False):
    import importlib.util
    spec = importlib.util.spec_from_file_location("_circle_native_rounding", PROJECT / "components/rounded_circle/working.py")
    rounding = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(rounding)
    with rounding.native_rounding():
        return launch_support().worker(part_filter, modes, project_dir=PROJECT, export_stl=export_stl, export_extras=export_extras, verify_solidcraft=verify_solidcraft)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Build every enabled part as native SolidCraft only; other exports are opt-in.")
    parser.add_argument("--worker", action="store_true", help=argparse.SUPPRESS)
    parser.add_argument("--filter", default="", help="Optional part ID substring; default builds all parts.")
    parser.add_argument("--modes", nargs="+", choices=["true", "3dpr"], default=None)
    parser.add_argument("--stl", action=argparse.BooleanOptionalAction, default=EXPORT_STL,
                        help="Also export STL files (default: off).")
    parser.add_argument('--extras', action=argparse.BooleanOptionalAction, default=EXPORT_EXTRAS,
                        help='Also generate STEP and PNG previews (default: off).')
    parser.add_argument('--verify', action=argparse.BooleanOptionalAction, default=VERIFY_SOLIDCRAFT,
                        help='Run reference geometry, reopening and export verification (default: off).')
    args = parser.parse_args()
    modes = args.modes or configuration()["modes"]
    if args.worker:
        worker(args.filter, modes, export_stl=args.stl, export_extras=args.extras, verify_solidcraft=args.verify)
    else:
        main(solidcraft_context={"part_filter": args.filter, "modes": modes, "export_stl": args.stl, "export_extras": args.extras, "verify_solidcraft": args.verify})
