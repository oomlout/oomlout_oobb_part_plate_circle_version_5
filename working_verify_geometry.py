"""Check the production mesh and independently compile the portable SCAD copy."""
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
import argparse
import os
import shutil
import subprocess
import tempfile

import numpy as np
import trimesh

from working_populate import records


def check(item):
    folder, part = item
    leaf = folder / "part_1"
    w, h, d = (part[key] for key in ("width", "height", "depth"))
    expected = [15*w-1, 15*h-1, d]
    from working_hole_map import pattern
    holes = len(pattern(folder))
    production = trimesh.load_mesh(leaf / "3dpr.stl")
    assert production.is_volume and production.body_count == 1, folder
    assert production.euler_number == 2 - 2 * holes, folder
    assert np.allclose(production.extents, expected, atol=.02) and abs(production.bounds[0, 2]) < .001, folder
    with tempfile.TemporaryDirectory() as tmp:
        path = Path(tmp) / "plate.scad"
        path.write_bytes((leaf/"3dpr.scad").read_bytes())
        target = path.with_suffix(".stl")
        binary = Path(os.environ.get("OPENSCAD_EXE") or shutil.which("openscad"))
        if binary.suffix.lower() == ".com":
            binary = binary.with_suffix(".exe")
        run = subprocess.run([str(binary), "--hardwarnings", "--backend", "Manifold", "--export-format", "binstl",
                              "-o", str(target), str(path)], capture_output=True, timeout=150, creationflags=getattr(subprocess, "CREATE_NO_WINDOW", 0))
        if run.returncode or not target.is_file():
            raise ValueError((folder, run.stderr[-500:]))
        alternate = trimesh.load_mesh(target)
        assert alternate.is_volume and alternate.body_count == 1, folder
        assert alternate.euler_number == production.euler_number, folder
        delta = abs(alternate.volume / production.volume - 1)
        error = np.abs(alternate.bounds - production.bounds).max()
        # The 50-sided OpenSCAD arcs and native tessellation have different chord errors.
        # A 50-facet rim misses the Y extremum by R*(1-cos(pi/50)).
        assert error < expected[0]/2*(1-np.cos(np.pi/50))+.01 and delta < .01, (folder, error, delta)
        return error, delta


def main(**kwargs):
    selected = kwargs.get("filter", "")
    workers = kwargs.get("workers", 2)
    results = []
    with ThreadPoolExecutor(max_workers=workers) as pool:
        for i, values in enumerate(pool.map(check, records(filter=selected)), 1):
            results.append(values)
            if i % 20 == 0:
                print(f"Compiled and checked {i} standalone pieces", flush=True)
    print(len(results), "standalone SCAD checks. Maximum bound error (mm) and volume fraction", np.max(results, axis=0))


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--filter", default="")
    main(**vars(parser.parse_args()))
