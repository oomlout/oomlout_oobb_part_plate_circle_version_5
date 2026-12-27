"""Generate Markdown navigation and OOMP ID text files from active parts only."""
import os
from pathlib import Path
import re
import tempfile
from urllib.parse import quote

import yaml

START = "<!-- oobb-presentation:start -->"
END = "<!-- oobb-presentation:end -->"
NOTICE = "AI-generated images and instructions. Errors possible."
ORIGIN = ("This is an entirely AI-generated coding project. The generated outputs are included and usually work, "
          "but the main purpose of publishing it is to give others a starting point for modifying the project with their own AI tools.")


def generated_markdown(path, body):
    block = START + "\n" + body.rstrip() + "\n" + END
    old = path.read_text(encoding="utf-8") if path.exists() else ""
    if START in old or END in old:
        if old.count(START) != 1 or old.count(END) != 1 or old.index(START) > old.index(END):
            raise ValueError(f"Malformed README generation markers: {path}")
        return old[:old.index(START)] + block + old[old.index(END) + len(END):]
    return block + "\n" + ("\n" + old if old else "")


def link(target, page):
    return quote(os.path.relpath(target, page.parent).replace("\\", "/"), safe="/.-_")


def text(value):
    return str(value).replace("|", "\\|").replace("\n", " ")


def segment(value):
    if isinstance(value, list):
        value = "_".join(map(str, value))
    value = str(value)
    if value in (".", "..") or re.search(r'[<>:"/\\|?*\x00-\x1f]', value) or value.endswith((".", " ")):
        raise ValueError(f"Unsafe navigation category: {value!r}")
    return value.replace(".", "d")


def is_link(path):
    return path.is_symlink() or (hasattr(path, "is_junction") and path.is_junction())


def category_order(path):
    return [int(value) if value.isdigit() else value for value in re.split(r"(\d+)", path.name)]


def part_page(part, source, page, navigation):
    part_id = part.get("id", source.name)
    title = part.get("name_proper", part.get("name", part_id))
    lines = [f"# {text(title)}", "", NOTICE, "", "## Summary", "",
             "A single-piece circular OOBB plate with 1.5 mm rounded top and bottom outer edges for modular prototyping and mounting. "
             "The plate has a regular hole grid clipped inside its circular rim and is supplied as editable CAD, printable meshes and a laser-cut outline.",
             "", ORIGIN, ""]
    for name in ("3dpr_presentation.png", "3dpr_solidcraft.png", "3dpr.png", "true_solidcraft.png", "initial_generated.png"):
        if (source / name).is_file():
            lines += [f"[![AI-generated CAD preview of {text(title)}]({link(source / name, page)})]({link(source, page)}/)", ""]
            break
    lines += ["## Details", "", f"**Full OOMP ID:** `{part_id}`", "",
              f"[Part folder]({link(source, page)}/) · "
              f"[OOBB navigation]({link(navigation, page)}/)", "",
              "`3dpr` includes printing allowances; `true` is nominal geometry.", "",
              "| Field | Value |", "| --- | --- |"]
    details = part.get("oobb_details") or {}
    for key in ("item_specific", "width", "height", "depth"):
        value = part.get(key, details.get(key))
        if value is not None:
            label = {"item_specific": "Variant", "width": "Width (OOBB units)",
                     "height": "Height (OOBB units)", "depth": "Depth (mm)"}[key]
            lines.append(f"| {label} | {text(value)} |")
    if part.get("item_specific") == "circle":
        lines.append(f"| Outside diameter (mm) | {part['width'] * 15 - 1} |")
        lines.append("| Top/bottom outer edge radius (mm) | 1.5 |")
        if part["width"] == 7:
            lines.append("| Rim clearance | Eight outer M6 positions omitted to clear the rounded rim with printing allowances; M3 grid unchanged |")
    taxonomy = [str(part[f"taxonomy_{i}"]) for i in range(1, 16) if part.get(f"taxonomy_{i}")]
    lines += [f"| Taxonomy | {text(' / '.join(taxonomy))} |"]
    metadata = yaml.safe_dump(part, sort_keys=False, allow_unicode=True).rstrip()
    fence = "`" * max(3, max((len(m[0]) + 1 for m in re.finditer(r"`+", metadata)), default=3))
    lines += ["", "<details>", "<summary>Full part details: all working.yaml fields</summary>",
              "", f"{fence}yaml", metadata, fence, "", "</details>", ""]
    lines += ["## Parts", "", "One printed plate. The nominal and print-adjusted models are alternatives. "
              "No mounting hardware is specified for this standalone part.", "",
              "## Assembly", "", "This is a single-piece part; no assembly is required. "
              "Download the print-adjusted SolidCraft STL for slicing, or the DXF for a laser-cut outline.", ""]
    if part.get("fabrication"):
        from working_readmes import part_links, title as circle_title
        lines[0] = "# " + circle_title(part)
        lines[lines.index("## Parts")+2:lines.index("## Assembly")] = part_links(source, part, page, link)
        lines[lines.index("## Assembly")+2] = (
            "Print one plate flat using the print-adjusted STL or printer project. For a cut plate use the flat DXF. "
            "A flat cut gives a straight edge. The printed profile has 1.5 mm rounds on both faces. "
            "Select mounting hardware to suit the mating part and check the physical fit.")
    return "\n".join(lines)


def generate_navigation(folder="parts", sort=None, *, selected=''):
    source_root = Path(folder).absolute()
    if not source_root.is_dir() or is_link(source_root):
        raise ValueError(f"Expected an ordinary parts directory: {source_root}")
    source_root = source_root.resolve()
    project = source_root.parent
    navigation = project / "navigation_oobb"
    if source_root == navigation or is_link(navigation):
        raise ValueError("Navigation must be a separate, ordinary project directory")
    # This namespace is generated in full. Never follow a link during replacement.
    if navigation.exists() and any(is_link(p) for p in navigation.rglob("*")):
        raise ValueError("Refusing to replace navigation containing filesystem links")
    sort = list(sort) if sort is not None else [f"taxonomy_{i}" for i in range(1, 16)]
    leaves = {}
    for source in sorted(source_root.iterdir()):
        if not source.is_dir() or is_link(source) or not (source / "working.yaml").is_file():
            continue
        part = yaml.safe_load((source / "working.yaml").read_text(encoding="utf-8"))
        if not isinstance(part, dict):
            raise ValueError(f"Invalid part metadata: {source}")
        part_id = part.get("id", source.name)
        if part_id != source.name:
            raise ValueError(f"OOMP ID does not match its folder: {source}")
        pieces = []
        for key in sort:
            value = part.get(key, (part.get("kwargs") or {}).get(key, (part.get("oobb_details") or {}).get(key)))
            if value is not None and value not in ("", "default"):
                pieces.append(segment(value if key.startswith("taxonomy_") else f"{key}_{value}"))
        relative = Path(*pieces) if pieces else Path(part_id)
        if relative in leaves:
            raise ValueError(f"Two parts share a navigation path: {relative}")
        leaves[relative] = (source, part)
    if any(a != b and a in b.parents for a in leaves for b in leaves):
        raise ValueError("A part navigation path cannot also be a category")

    modular = (project/"config/part_details").is_dir()
    if modular:
        from working_readmes import notes, picker
        from working_printed_pieces import main as publish_pieces
        expected = {p.parent.name for p in (project/"config/part_details").glob("*/working.yaml")}
        present = {source.name for source, _ in leaves.values()}
        if present - expected or any(selected in key for key in expected - present):
            raise ValueError("Materialize the selected circle records before publishing.")
        publish_pieces(root=project, filter=selected)
        notes(list(leaves.values()), project)

    pages = {}
    canonical_pages = {}
    directories = {Path(".")}
    for relative, (source, part) in leaves.items():
        directories.add(relative)
        directories.update(relative.parents)
        pages[relative / "README.md"] = part_page(part, source, navigation / relative / "README.md", navigation)
        pages[relative / "oomp_id.txt"] = part.get("id", source.name) + "\n"
        mesh = source / "3dpr_solidcraft.stl"
        if not mesh.is_file():
            raise FileNotFoundError(f"Missing production STL: {mesh}")
        pages[relative / mesh.name] = mesh.read_bytes()
        canonical = source / "README.md"
        canonical_pages[canonical] = generated_markdown(canonical, part_page(part, source, canonical, navigation))
    for relative in sorted(directories, key=str):
        if relative in leaves:
            continue
        page = navigation / relative / "README.md"
        title = "OOBB navigation" if relative == Path(".") else relative.name.replace("_", " ")
        lines = [f"# {title}", "", f"[Canonical parts]({link(source_root, page)}/)", ""]
        if relative != Path("."):
            lines += ["[Parent category](../)", ""]
        for child in sorted((p for p in directories if p != Path(".") and p.parent == relative), key=category_order):
            target = leaves[child][0] if child in leaves else navigation / child
            lines.append(f"- [{text(child.name)}]({link(target, page)}/)")
        if not leaves:
            lines.append("No active parts have been generated.")
        pages[relative / "README.md"] = "\n".join(lines) + "\n"

    examples = sorted(leaves.values(), key=lambda item: (item[0].name != "oobb_part_plate_circle_5_width_5_height_3_depth", item[0].name))
    discovery = Path(".")
    while discovery not in leaves:
        children = [p for p in directories if p != Path(".") and p.parent == discovery]
        if len(children) != 1:
            break
        discovery = children[0]
    discovery_target = leaves[discovery][0] if discovery in leaves else navigation / discovery
    discovery_url = link(discovery_target, project / "README.md") + "/"
    hero = []
    for source, part in examples:
        preview = source / "3dpr_presentation.png"
        if not preview.is_file():
            preview = source / "3dpr_solidcraft.png"
        if preview.is_file():
            hero = [f"[![AI-generated CAD preview of an OOBB plate]({link(preview, project / 'README.md')})]({link(source, project / 'README.md')}/)", "",
                    f"Representative plate: [{text(source.name)}]({link(source, project / 'README.md')}/).", ""]
            break
    root_lines = ["# OOBB circle plates", "",
                  "Parametric circular OOBB plates for modular prototyping and mounting. "
                  "This repository includes editable SolidCraft and OpenSCAD sources, print-adjusted STL files and laser-cut outlines.",
                  "", "This is an entirely AI-generated coding project. The source code is largely unreadable by humans, but usable generated files are included. It is published so others can use their own AI tools to understand, modify and regenerate the design.", "", NOTICE, "", *hero, "## Details", "",
                  f"The current generated catalogue contains **{len(leaves)} {'part' if len(leaves) == 1 else 'parts'}**. "
                  f"[Browse OOBB navigation by size]({discovery_url}).", "",
                  "Run `python action_make_all.py` to rebuild the configured selection. "
                  "Run `python working_navigation.py` to refresh only documentation and navigation.", "",
                  "OpenSCAD STL export is disabled in make-all; printable meshes come from SolidCraft. "
                  "Navigation leaves contain a byte-verified production STL beside the README and OOMP ID.", "",
                  "Run `python render_plates.py` to refresh the studio renders and documentation. "
                  "Unchanged meshes reuse their existing renders."]
    root_lines += ["", "Width and height use the 15 mm OOBB grid. Depth is in millimetres. "
                   "Width equals height and denotes the circle diameter in grid units; outside diameter is size × 15 − 1 mm. "
                   "Sizes are 3, 5, 7, 9, 11, 13 and 15, each in 3 mm and 6 mm depths. "
                   "Top and bottom outer edges have the same 1.5 mm rounding as the regular plates. "
                   "Both the M6 grid and M3 half-grid holes use the original manufacturing allowances. "
                   "Each part folder contains its files and complete metadata.", "", "## Parts", "",
                   "Choose one plate for the required size. Native nominal and print-adjusted models are alternatives. "
                   "Application-specific mounting hardware is not included in this catalogue.", "", "## Assembly", "",
                   "Each plate is a single piece. Download its print-adjusted STL and prepare it in your slicer, "
                   "or use the flat DXF for laser cutting.", ""]
    if modular:
        root_lines[2:2] = ["[Choose a size](#choose-a-size) / [Size chart (CSV)](sizes.csv) / "
                           "[Build guide](SOLIDCRAFT_MIGRATION.md) / [Regeneration notes](README_AI.md)", ""]
        root_lines[root_lines.index("## Details")+2:root_lines.index("## Parts")] = [
            f"The catalogue has **{len(leaves)} designs**. [Browse by size]({discovery_url}).", "",
            "The nominal diameter is 15 mm times the grid size minus 1 mm. The 1.5 mm edge rounds meet on a "
            "3 mm plate. On a 6 mm plate they leave a 3 mm straight wall between them.", ""]
        root_lines[root_lines.index("## Parts")+2:root_lines.index("## Assembly")] = picker(list(leaves.values()), project, link)
        root_lines[root_lines.index("## Assembly")+2] = (
            "Each plate prints as one piece. Use the production STL or the matching printer project. "
            "The flat laser alternative has straight edges. Supply hardware to suit the mating part.")
    canonical_pages[project / "README.md"] = generated_markdown(project / "README.md", "\n".join(root_lines))

    # Stage all pages, then synchronize in place: Windows can keep the root
    # directory open in Explorer, which prevents renaming the entire tree.
    with tempfile.TemporaryDirectory(prefix=".navigation-stage-", dir=project) as temporary:
        stage = Path(temporary).resolve()
        replacement = stage / "navigation_oobb"
        replacement.mkdir()
        for relative, content in pages.items():
            target = replacement / relative
            target.parent.mkdir(parents=True, exist_ok=True)
            if isinstance(content, bytes):
                target.write_bytes(content)
            else:
                target.write_text(content, encoding="utf-8")
        assert navigation.parent == project and stage.parent == project
        for target, content in canonical_pages.items():
            target.write_text(content, encoding="utf-8")
        navigation.mkdir(exist_ok=True)
        for relative in pages:
            target = navigation / relative
            target.parent.mkdir(parents=True, exist_ok=True)
            os.replace(replacement / relative, target)
            if isinstance(pages[relative], bytes) and target.read_bytes() != pages[relative]:
                raise ValueError(f"Navigation mesh differs from production: {target}")
        for target in navigation.rglob("*"):
            if target.is_file() and target.relative_to(navigation) not in pages:
                assert target.resolve().is_relative_to(navigation)
                target.unlink()
        for target in sorted((p for p in navigation.rglob("*") if p.is_dir()), key=lambda p: len(p.parts), reverse=True):
            if not any(target.iterdir()):
                assert target.resolve().is_relative_to(navigation)
                target.rmdir()
    main_index = project / "output/main/plates.yaml"
    if main_index.is_file() or modular:
        import sys
        sys.path.insert(0, str(project / "components/print_profiles"))
        from print_project_readmes import update_print_links
        update_print_links(project, [*project.glob("parts/*/plates.yaml"), *([main_index] if main_index.is_file() else [])])
    result = {"parts": len(leaves), "navigation_files": len(pages),
              "navigation_bytes": sum(p.stat().st_size for p in navigation.rglob("*") if p.is_file())}
    print(f"Generated OOBB navigation: {result}")
    return result


if __name__ == "__main__":
    generate_navigation()
