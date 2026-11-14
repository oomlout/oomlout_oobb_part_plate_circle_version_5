"""Regenerate only the size 3, depth 3 mm circle CAD, without population or actions."""
import working

PART = "oobb_part_plate_circle_3_width_3_height_3_depth"


def main():
    working.run(
        run_scad=True, generate_stl=True, filter=PART,
        navigation=False, modes=["true", "3dpr"],
        run_solidcraft=True, solidcraft_context={"part_filter": PART},
    )


if __name__ == "__main__":
    main()
