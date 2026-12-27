"""Arrange this project in millimetres. The studio supplies the Blender primitives."""
PART = ROOT / "parts" / "oobb_part_plate_circle_5_width_5_height_3_depth"


def arrange(**kwargs):
    bench(166,-6)
    tools(166,-6)
    disc("Rotary base","black",(0,0,3),29,18,bevel=1)
    disc("Hub","steel",(0,0,14),18,4,bevel=.45)
    mesh(PART/"3dpr_solidcraft.stl",pos=(0,0,16))
    hardware("bolt25",(0,0,19))
    for x in (-15,15):
        hardware("bolt25",(x,0,19))
    for a in range(0,360,15):
        t=math.radians(a)
        width=.65 if a%45==0 else .3
        box("Scale","white",(29*math.cos(t),29*math.sin(t),8),(.32,width,5),0,(0,0,a))
    box("Index block","dark",(0,-42,4),(11,8,20),1)
    box("Fiducial","yellow",(0,-42,14),(.9,7,.15))
    camera(154,(0,0,10),(.84,-1.45,1.14))
