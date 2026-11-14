"""Audit the complete circular catalogue against its exported geometry."""
import argparse
import hashlib
import json
import math
from pathlib import Path

import numpy as np
import trimesh
import yaml

ROOT = Path(__file__).resolve().parents[2]
SIZES = (3, 5, 7, 9, 11, 13, 15)


def leaves(items):
    for item in items:
        if isinstance(item, list):
            yield from leaves(item)
        else:
            assert not item.get("objects"), "Unexpected transformed geometry"
            yield item


def geometry(items, mode):
    result = set()
    for item in leaves(items):
        if item.get("inclusion", mode) not in (mode, "all"):
            continue
        shape = item["shape"]
        assert shape in ("cylinder", "hole", "oring")
        positive = item["type"] in ("p", "positive")
        r = item["id"] + item["depth"] / 2 if shape == "oring" else item["r"]
        h = item["depth"] if shape == "oring" else item["h"]
        result.add((positive, "oring" if shape == "oring" else "cylinder", float(r), float(h),
                    tuple(float(v) for v in item["pos"])))
    return result


def main(part_filter=""):
    expected = {
        f"oobb_part_plate_circle_{size}_width_{size}_height_{depth}_depth"
        for size in SIZES for depth in (3, 6)
    }
    for directory in ("parts", "parts_source"):
        assert {p.name for p in (ROOT / directory).iterdir() if p.is_dir()} == expected
    selected = sorted(part_id for part_id in expected if part_filter in part_id)
    assert selected, f"No circle plates match {part_filter!r}"
    records = []
    hashes = 0
    for part_id in selected:
        folder = ROOT / "parts" / part_id
        part = yaml.safe_load((folder / "working.yaml").read_text(encoding="utf-8"))
        size, depth = part["width"], part["depth"]
        radius = (size * 15 - 1) / 2
        assert part["height"] == size and part["item_specific"] == "circle"
        scad = yaml.safe_load((folder / "thing.yaml").read_text(encoding="utf-8"))["thing"]
        for mode in ("true", "3dpr"):
            definition = json.loads((folder / f"{mode}_solidcraft_definition.json").read_text())
            shapes = geometry(definition["components"], mode)
            assert shapes == geometry(scad["components"], mode), (part_id, mode, "backend mismatch")
            edge_radius = 1.5
            cap_radius = radius - edge_radius
            body = {(True, "cylinder", cap_radius, float(depth), (0.0, 0.0, 0.0))}
            if depth > 2 * edge_radius:
                body.add((True, "cylinder", radius, depth - 2 * edge_radius, (0.0, 0.0, edge_radius)))
            body.update((True, "oring", cap_radius, 2 * edge_radius, (0.0, 0.0, z))
                        for z in {edge_radius, depth - edge_radius})
            assert {s for s in shapes if s[0]} == body, (part_id, mode, "incorrect rounded rim")
            holes = {}
            for positive, shape, r, h, position in shapes:
                if positive:
                    continue
                assert shape == "cylinder"
                x, y, z = position
                assert h == depth and z == 0
                assert abs(x / 7.5 - round(x / 7.5)) < 1e-9
                assert abs(y / 7.5 - round(y / 7.5)) < 1e-9
                assert math.hypot(x, y) + r < cap_radius, (part_id, mode, "hole intersects rounded rim")
                holes[x, y] = max(r, holes.get((x, y), 0))
            assert (0, 0) in holes
            if size == 3:
                assert len(holes) == 13  # Five M6 holes and eight additional M3 holes.
            for x, y in holes:
                assert holes[x, y] == holes[-x, y] == holes[x, -y] == holes[y, x]
            for (x, y), r in holes.items():
                for (xx, yy), rr in holes.items():
                    if (x, y) != (xx, yy):
                        assert math.hypot(x - xx, y - yy) > r + rr
            # Integrate the two quarter-circle edge profiles plus the straight
            # middle wall, then subtract the unchanged through-hole cylinders.
            outer_volume = math.pi * (radius ** 2 * (depth - 2 * edge_radius)
                + 2 * cap_radius ** 2 * edge_radius
                + math.pi * cap_radius * edge_radius ** 2 + 4 / 3 * edge_radius ** 3)
            analytic_volume = outer_volume - math.pi * sum(r ** 2 for r in holes.values()) * depth
            mesh = trimesh.load_mesh(folder / f"{mode}_solidcraft.stl")
            assert mesh.is_watertight and mesh.is_winding_consistent and mesh.volume > 0
            assert len(mesh.split()) == 1
            assert mesh.euler_number == 2 - 2 * len(holes), (part_id, mode, "missing through-hole")
            assert np.allclose(mesh.bounds, [[-radius, -radius, 0], [radius, radius, depth]], atol=0.02)
            # Native STL tessellation uses fewer facets for small holes on large
            # plates. Check the actual rim/hole vertices and topology directly;
            # the analytic circle volume allows for those polygonal chords.
            x, y, z = mesh.vertices.T
            assert z.min() >= -0.0001 and z.max() <= depth + 0.0001
            rho = np.hypot(x, y)
            dz = np.maximum(np.maximum(edge_radius - z, z - (depth - edge_radius)), 0)
            expected_radius = cap_radius + np.sqrt(np.maximum(edge_radius ** 2 - dz ** 2, 0))
            radial_error = abs(rho - expected_radius)
            on_cap = np.minimum(abs(z), abs(z - depth)) < 0.0001
            radial_error[on_cap & (rho <= cap_radius + 0.0001)] = 0
            assert abs(rho[abs(z) < 0.0001].max() - cap_radius) < 0.0001
            assert abs(rho[abs(z - depth) < 0.0001].max() - cap_radius) < 0.0001
            for (hx, hy), hr in holes.items():
                radial_error = np.minimum(radial_error, abs(np.hypot(x - hx, y - hy) - hr))
            assert radial_error.max() < 0.0001, (part_id, mode, "incorrect circular boundary")
            assert math.isclose(mesh.volume, analytic_volume, rel_tol=0.01), (part_id, mode, mesh.volume, analytic_volume)
            manifest = json.loads((folder / f"{mode}_solidcraft_manifest.json").read_text())
            assert manifest["status"] == "success"
            for entry in manifest["published_files"]:
                assert hashlib.sha256((folder / entry["file"]).read_bytes()).hexdigest() == entry["sha256"]
                hashes += 1
            records.append(dict(id=part_id, mode=mode, holes=len(holes),
                                diameter_mm=radius * 2, depth_mm=depth, edge_radius_mm=edge_radius,
                                volume_mm3=float(mesh.volume), analytic_volume_mm3=analytic_volume))
        for filename in ("3dpr.scad", "3dpr.png", "laser.scad", "laser_flat.scad", "laser_flat.dxf", "label_oomp.svg"):
            assert (folder / filename).stat().st_size > 0
    target = ROOT / ("build/circle_geometry_audit_filtered.json" if part_filter else "build/circle_geometry_audit.json")
    target.parent.mkdir(exist_ok=True)
    target.write_text(json.dumps(dict(parts=len(selected), meshes=len(records),
                                     published_hashes=hashes, records=records), indent=2))
    print(f"Verified {len(selected)} circle plates, {len(records)} meshes, {hashes} published hashes")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--filter", default="", help="Optional part ID substring")
    main(parser.parse_args().filter)
