"""Project-local native lowering: drill the circle, then round its two rims."""
import copy
from contextlib import contextmanager


def compile_rounded_circle(thing, compiler):
    """Preserve the exact CSG reference, replacing slow tangent torus unions."""
    positives = [(i, item) for i, item in enumerate(thing["components"])
                 if isinstance(item, dict) and item.get("type") in ("p", "positive")]
    if not positives or positives[0][1].get("shape") != "cylinder":
        raise ValueError("Expected the rounded circle's cylindrical core")
    first, core = positives[0]
    radius, depth = core["r"] + 1.5, core["h"]
    pos = core.get("pos", [0, 0, 0])
    expected = {("cylinder", radius - 1.5, depth, tuple(pos))}
    if depth > 3:
        expected.add(("cylinder", radius, depth - 3, (pos[0], pos[1], pos[2] + 1.5)))
    expected.update(("oring", radius - 3, 3, (pos[0], pos[1], pos[2] + z))
                    for z in {1.5, depth - 1.5})
    actual = {(item["shape"], item["id"] if item["shape"] == "oring" else item["r"],
               item["depth"] if item["shape"] == "oring" else item["h"], tuple(item["pos"]))
              for _, item in positives}
    if actual != expected or len(positives) != len(expected):
        raise ValueError("Unrecognized rounded circle body; refusing native optimization")

    reference = compiler(thing)
    blank = copy.deepcopy(thing)
    for index, _ in positives[1:]:
        blank["components"][index] = []  # Keep trace component ranges intact.
    blank["components"][first]["r"] = radius
    plan = compiler(blank)
    if len(plan["result_bodies"]) != 1:
        raise ValueError("Expected one drilled circle body")
    body = plan["result_bodies"][0]
    source = "circle_outer_edges"
    plan["parameters"]["circle_edge_radius"] = 1.5
    plan["commands"].append({"command": "parameters.add", "source_id": source,
        "params": {"name": "circle_edge_radius", "expression": "1.5 mm", "comment": source}})
    index = len(plan["commands"])
    plan["commands"].append({"command": "solid.fillet", "source_id": source,
        "params": {"body": body, "edges": [[pos[0] + radius, pos[1], pos[2] + z] for z in (0, depth)],
                   "radius": "circle_edge_radius"}})
    plan["commands"].append({"command": "timeline.rename", "source_id": source,
        "params": {"feature": {"binding": "feature", "command_index": index}, "name": "circle_rim_rounding"}})
    plan["definitions"].append({"name": "circle_rim_rounding", "method": "native_outer_edge_fillet",
                                "radius_mm": 1.5, "edges": "top_and_bottom", "body": body})
    plan["tree"] = reference["tree"]
    plan["boolean_optimizations"].append({"method": "drill_then_round_circle", "radius_mm": 1.5})
    return plan


@contextmanager
def native_rounding():
    """Install only inside this project's serial worker; restore on all exits."""
    import oobb_solidcraft.pipeline as pipeline
    compiler = pipeline.compile_thing
    pipeline.compile_thing = lambda thing: compile_rounded_circle(thing, compiler)
    try:
        yield
    finally:
        pipeline.compile_thing = compiler
