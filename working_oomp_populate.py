import copy

from oomp_populate_helper import build_oomp_id, write_extras


def apply_taxonomy(option):
    item_specific = option.get("item_specific", "")
    width = option.get("width", "")
    height = option.get("height", "")
    depth = option.get("depth", "")

    option["taxonomy_1"] = "oobb"
    option["taxonomy_2"] = "part"
    option["taxonomy_3"] = "plate"
    option["taxonomy_4"] = item_specific
    option["taxonomy_5"] = f"{width}_width"
    option["taxonomy_6"] = f"{height}_height"
    option["taxonomy_7"] = f"{depth}_depth"

    option["oobb_details"] = {
        "oobb_type": option.get("oobb_type", "plate"),
        "run_scad": option.get("run_scad", True),
        "run_solidcraft": option.get("run_solidcraft", True),
        "oobb_name": item_specific,
        "width": width,
        "height": height,
        "depth": depth,
    }


def main(**kwargs):
    # The circle catalogue is intentionally limited to these 14 variants.
    options = [
        {"item_specific": "circle", "width": diameter, "height": diameter, "depth": depth}
        for depth in (3, 6)
        for diameter in (3, 5, 7, 9, 11, 13, 15)
    ]

    for option in options:
        apply_taxonomy(option)

    part_filter = kwargs.get("filter", "")
    if part_filter:
        options = [option for option in options if part_filter in build_oomp_id(option)]

    extras = [copy.deepcopy(option) for option in options]

    import working_oomp_populate_extra_detail

    working_oomp_populate_extra_detail.main(extras=extras)
    write_extras(extras)


if __name__ == "__main__":
    main()
