"""Build the full plate catalogue with native STL, SCAD previews and laser output."""

DEFAULT_PART = ""  # Empty selects every size; pass filter=part_id for one part.

def main(**kwargs):
    kwargs.setdefault("filter", DEFAULT_PART)
    native_context = dict(kwargs.get("solidcraft_context") or {})
    native_context["part_filter"] = kwargs["filter"]
    kwargs["solidcraft_context"] = native_context
    kwargs["run_oomp_populate"] = True

    kwargs["run_oomp"] = True

    kwargs.setdefault("run_action", True)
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

    kwargs.setdefault("run_3mf", kwargs["run_solidcraft"] and kwargs["export_stl"])

    if kwargs.pop("reuse_cad", False):
        # Only refresh definitions, metadata, indexed prints, printer projects and documentation.
        kwargs.update(run_solidcraft=False, run_action=False, run_scad=False, run_svg=False,
                      run_presentation=False, run_3mf=True, run_publication=True)

    import working
    working.run(**kwargs)


if __name__ == "__main__":
    import argparse
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--filter", default=DEFAULT_PART, help="Full ID or ID fragment")
    parser.add_argument("--reuse-cad", action="store_true", help="Use verified existing CAD and studio images")
    parser.add_argument("--no-actions", dest="run_action", action="store_false", help="Skip legacy desktop automation")
    parser.add_argument("--slice", dest="slice_profiles", action="store_true")
    main(**vars(parser.parse_args()))
    import working_showcase
    working_showcase.main(render=True)
