import copy
import oobb
import yaml
import os
import scad_help

def main(**kwargs):
    from working_solidcraft import finite_hole_arrays
    with finite_hole_arrays(oobb):
        make_scad(**kwargs)

def make_scad(**kwargs):
    typ = scad_help.get_typ(**kwargs)
    oomp_mode = "project"
    #oomp_mode = "oobb"
    filt = ""
    build_variables = scad_help.get_build_variables(typ, filter=filt)
    if True:
        kwargs.setdefault("filter", build_variables["filter"])
        kwargs.setdefault("save_type", build_variables["save_type"])
        kwargs.setdefault("navigation", build_variables["navigation"])
        kwargs.setdefault("overwrite", build_variables["overwrite"])
        kwargs.setdefault("modes", build_variables["modes"])
        kwargs["oomp_mode"] = oomp_mode
        kwargs["oomp_run"] = build_variables["oomp_run"]
    parts = get_parts(kwargs, oomp_mode)
    
    kwargs["parts"] = parts

    scad_help.make_parts(**kwargs)

    if kwargs["navigation"]:
        oobb_style = False  
        sort = scad_help.get_navigation_sort(oobb_style=oobb_style)
        scad_help.generate_navigation(sort=sort)

def get_parts(kwargs, oomp_mode):
    from working_solidcraft import build_policy
    policy = build_policy()
    parts = []    

    #load parts from parts/folder/working.yaml
    parts_directory = os.path.join(os.path.dirname(__file__), "parts")
    if not os.path.isdir(parts_directory):
        return parts

    for folder in os.listdir(parts_directory):
        folder_path = os.path.join(parts_directory, folder)
        if not os.path.isdir(folder_path):
            continue

        working_yaml_path = os.path.join(folder_path, "working.yaml")
        if not os.path.isfile(working_yaml_path):
            continue

        with open(working_yaml_path, "r", encoding="utf-8") as infile:
            loaded_part = yaml.safe_load(infile)

        if not isinstance(loaded_part, dict):
            continue

        oobb_details = loaded_part.get("oobb_details")
        if not isinstance(oobb_details, dict):
            continue
        if not policy.enabled(oobb_details, "scad"):
            continue

        part = loaded_part

        part_kwargs = copy.deepcopy(kwargs)
        part_kwargs.update(copy.deepcopy(loaded_part.get("kwargs", {})))
        part_kwargs.update(copy.deepcopy(oobb_details))
        # This run's controls take precedence over stale saved build kwargs.
        for key in ("modes", "save_type", "overwrite", "filter", "navigation", "oomp_run", "generate_stl", "generate_png"):
            if key in kwargs:
                part_kwargs[key] = copy.deepcopy(kwargs[key])
        part_kwargs["generate_dxf"] = kwargs.get("generate_dxf", True)
        part_kwargs = policy.geometry_parameters(part_kwargs)
        part["kwargs"] = part_kwargs
        part["oobb_name"] = part.get("oobb_name", oobb_details.get("oobb_name", oobb_details.get("oobb_type", "default")))

        if oomp_mode == "oobb":
            part["kwargs"]["oomp_size"] = part["oobb_name"]

        parts.append(part)


    return parts

def get_plate(thing, **kwargs):
    """Circular plate with both OOBB hole families inside the circular rim."""
    prepare_print = kwargs.get("prepare_print", False)
    width = kwargs.get("width", 3)
    height = kwargs.get("height", width)
    depth = kwargs.get("depth", 3)
    pos = kwargs.get("pos", [0, 0, 0])
    if width != height:
        raise ValueError("Circle plates require equal width and height")

    p3 = copy.deepcopy(kwargs)
    p3["type"] = "positive"
    p3["shape"] = "oobb_circle"
    p3["width"] = width
    p3["height"] = height
    p3["depth"] = depth
    p3["pos"] = copy.deepcopy(pos)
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
        scad_help.prepare_base_for_print(thing, pos, **kwargs)


def get_circle(thing, **kwargs):
    """Dispatch for definitions using the circle variant name."""
    return get_plate(thing, **kwargs)


if __name__ == '__main__':
    kwargs = {}
    main(**kwargs)
