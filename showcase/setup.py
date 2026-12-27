"""Arrange this project in millimetres. The studio supplies the Blender primitives."""
PART = ROOT / "parts" / "oobb_part_plate_circle_5_width_5_height_3_depth"


ASSETS = ROOT / "showcase/models"


def arrange(**kwargs):
    bench(166,-10)
    tools(166,-10)
    def circle(size):
        return PART.parent / f"oobb_part_plate_circle_{size}_width_{size}_height_6_depth" / "3dpr_solidcraft.stl"
    mesh(circle(5),"black")
    for x in (-15,15):
        for y in (-15,15):
            hardware("spacer10",(x,y,-10),shade="black")
    mesh(circle(3),"yellow",(0,0,6))
    mesh(circle(3),"black",(0,0,12))
    mesh(PART/"3dpr_solidcraft.stl",pos=(0,0,18))
    hardware("bolt30",(0,0,21))
    hardware("nut6",(0,0,-5.2))
    box("Index block","dark",(0,-42,4),(11,8,28),1)
    box("Fiducial","yellow",(0,-42,18),(.9,7,.15))
    camera(154,(0,0,10),(.84,-1.45,1.14))
