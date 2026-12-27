import copy

def main(**kwargs):
    run_oomp_populate = kwargs.get("run_oomp_populate", True)
    #run_oomp_populate = False
    kwargs["run_oomp_populate"] = run_oomp_populate

    run_oomp = kwargs.get("run_oomp", True)
    #run_oomp = False
    kwargs["run_oomp"] = run_oomp

    run_scad = kwargs.get("run_scad", True)
    #run_scad = False
    kwargs["run_scad"] = run_scad

    run_action = kwargs.get("run_action", True)
    #run_action = False
    kwargs["run_action"] = run_action

    generate_stl = kwargs.get("generate_stl", False)
    #generate_stl = True
    kwargs["generate_stl"] = generate_stl

    kwargs.setdefault("run_solidcraft", True)

    run(**kwargs)

def run(**kwargs):

    publication = kwargs.pop("run_publication", False)
    printer = kwargs.pop("run_3mf", None)
    presentation = kwargs.pop("run_presentation", False)
    native = kwargs.pop("run_solidcraft", False)
    native_context = dict(kwargs.pop("solidcraft_context", None) or {})
    native_context["export_extras"] = kwargs.pop("export_extras", native_context.get("export_extras", False))
    native_context["export_stl"] = kwargs.pop("export_stl", native_context.get("export_stl", False))
    native_context["verify_solidcraft"] = kwargs.pop("verify_solidcraft", native_context.get("verify_solidcraft", False))
    if native or publication:
        # OOMP also runs inside working_action. All materialization must finish
        # before either CAD backend reads its working.yaml files.
        kwargs["wait_for_completion"] = True

    if kwargs.get("run_oomp_populate", False):
        import working_oomp_populate
        working_oomp_populate.main(**kwargs)

    if kwargs.get("run_oomp", False):
        import working_oomp
        working_oomp.main(**kwargs)

    if kwargs.get("run_scad", False):        
        kwargs2 = copy.deepcopy(kwargs)
        if kwargs.get("generate_stl", False):
            kwargs2["typ"] = "all"
        kwargs2["navigation"] = False  # Publish only after both CAD routes have finished.
        import working_scad
        working_scad.main(**kwargs2)

    #add run_svg
    if kwargs.get("run_svg", False):        
        import working_svg
        working_svg.main(**kwargs)


    if kwargs.get("run_action", False):
        import working_action
        working_action.main(**kwargs)    

    if native:
        import working_solidcraft
        working_solidcraft.main(solidcraft_context=native_context)

    if presentation:
        import render_plates
        render_plates.main(part_filter=kwargs.get("filter", ""))

    if printer is None:
        printer = native and native_context["export_stl"]
    if printer:
        import working_3mf
        working_3mf.main(filter=kwargs.get("filter", ""), slice_profiles=kwargs.get("slice_profiles", False))

    if (publication or kwargs.get("run_scad", False)) and kwargs.get("navigation", True):
        import working_navigation
        options = dict(selected=kwargs["filter"]) if kwargs.get("filter") else {}
        working_navigation.generate_navigation(**options)


if __name__ == "__main__":
    main()
