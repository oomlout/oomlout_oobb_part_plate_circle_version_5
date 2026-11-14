"""Build the full plate catalogue with native STL, SCAD previews and laser output."""

DEFAULT_PART = ""  # Empty selects every size; pass filter=part_id for one part.

def main(**kwargs):
    kwargs.setdefault("filter", DEFAULT_PART)
    native_context = dict(kwargs.get("solidcraft_context") or {})
    native_context["part_filter"] = kwargs["filter"]
    kwargs["solidcraft_context"] = native_context
    kwargs["run_oomp_populate"] = True

    kwargs["run_oomp"] = True

    kwargs["run_action"] = True
    #kwargs["run_action"] = False

    kwargs["run_scad"] = True
    kwargs.setdefault("run_solidcraft", True)
    kwargs.setdefault("run_presentation", True)

    kwargs["run_svg"] = True

    # Keep OpenSCAD source, PNG and laser DXF, but export meshes via SolidCraft.
    kwargs["generate_stl"] = False
    kwargs["save_type"] = "none"
    kwargs["generate_png"] = True

    kwargs["export_extras"] = kwargs.get("export_extras", True)  # STEP and PNG previews.
    kwargs["export_stl"] = kwargs.get("export_stl", True)
    kwargs["verify_solidcraft"] = kwargs.get("verify_solidcraft", False)

    import working
    working.run(**kwargs)

if __name__ == '__main__':
    kwargs = {}
    main(**kwargs)
