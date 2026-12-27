"""Read actual hole locations from the published native recipe."""
import json
from presentation.scripts.verify_circle_geometry import geometry


def pattern(folder, mode="3dpr"):
    definition = json.loads((folder/f"{mode}_solidcraft_definition.json").read_bytes())
    positions = {}
    for positive, shape, r, height, (x,y,z) in geometry(definition["components"], mode):
        if positive:
            continue
        if shape != "cylinder" or z != 0:
            raise ValueError(f"Check through hole in {folder}")
        positions[x,y] = max(r*2, positions.get((x,y), 0))
    return positions


def positions(folder):
    """Return physical holes once, keeping the largest concentric cutter."""
    printable = pattern(folder)
    nominal = pattern(folder, "true")
    if nominal.keys() != printable.keys():
        raise ValueError(f"Different hole positions between modes for {folder}")
    rows = []
    for x, y in sorted(nominal, key=lambda point: (-point[1], point[0])):
        size = {(6.0,6.5):"M6", (3.0,3.6):"M3"}[nominal[x,y], printable[x,y]]
        rows.append(dict(x_mm=x, y_mm=y, size=size, nominal_mm=nominal[x,y], print_mm=printable[x,y]))
    return rows


def diagram(part, holes):
    diameter = 15*part["width"] - 1
    scale = 600 / diameter
    ink = "#183a40"
    teal = "#00696e"
    gold = "#aa5017"
    large = sum(h["size"] == "M6" for h in holes)
    lines = ['<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 740 804" width="740" height="804" role="img" aria-labelledby="title description">',
             f'<title id="title">{diameter} mm circle plate / {part["depth"]} mm depth</title>',
             '<desc id="description">Print-adjusted bores seen from above. Positive X points right and positive Y points up. Teal is M6 and orange is M3.</desc>',
             '<rect width="740" height="804" fill="#f8f7f2"/>',
             f'<g font-family="Arial, sans-serif" fill="{ink}">',
             f'<text x="28" y="40" font-size="25" font-weight="bold">OOBB   /   {diameter} mm circle</text>',
             f'<text x="712" y="39" text-anchor="end" font-size="19">{part["depth"]} mm thick</text>',
             f'<circle cx="370" cy="396" r="300" fill="#e3efec" stroke="{ink}" stroke-width="2"/>',
             f'<circle cx="370" cy="396" r="{300-1.5*scale:.5f}" fill="none" stroke="#96b9b7" stroke-width="1.4"/>',
             '<path d="M50 396 H690 M370 76 V716" stroke="#769e9d" stroke-dasharray="6 6" stroke-width="1.5"/>',
             '<text x="698" y="402" font-size="19">+X</text>',
             '<text x="370" y="67" text-anchor="middle" font-size="19">+Y</text>']
    for hole in holes:
        x, y = 370 + hole["x_mm"]*scale, 396 - hole["y_mm"]*scale
        radius = hole["print_mm"]*scale/2
        color = teal if hole["size"] == "M6" else gold
        lines.append(f'<circle data-size="{hole["size"]}" cx="{x:.5f}" cy="{y:.5f}" r="{radius:.5f}" '
                     f'fill="white" stroke="{color}" stroke-width="1.8"><title>{hole["size"]} at '
                     f'({hole["x_mm"]:g}, {hole["y_mm"]:g}) mm</title></circle>')
    if part["width"] == 7:
        for dx,dy in ((45,15),(15,45)):
            for a in (-1,1):
                for b in (-1,1):
                    x,y = 370+a*dx*scale,396-b*dy*scale
                    lines.append(f'<path transform="translate({x:.5f} {y:.5f})" d="M-5 -5L5 5M-5 5L5 -5" stroke="#9b3641" stroke-width="3"/>')
    lines += ['<path d="M28 726 H712" stroke="#b6c9c6"/>',
              f'<text x="28" y="757" font-size="21" font-weight="bold" fill="{teal}">{large} M6 / 6.5 mm</text>',
              f'<text x="370" y="757" text-anchor="middle" font-size="21" font-weight="bold" fill="{gold}">{len(holes)-large} M3 / 3.6 mm</text>',
              '<text x="712" y="757" text-anchor="end" font-size="19">Print layout</text>']
    if part["width"] == 7:
        lines.append('<text x="28" y="787" font-size="18" fill="#9b3641">Crosses mark eight omitted M6 positions near the rounded rim.</text>')
    else:
        lines.append('<text x="28" y="787" font-size="18">Centres measured from the middle hole on the 7.5 mm grid.</text>')
    return "\n".join(lines + ["</g>", "</svg>", ""])
