# Rounded circle native finishing

The circle recipes describe an exact body using a cylindrical core and toroidal
outer edges. The top and bottom edge radius is 1.5 mm, matching the regular
plates. At 3 mm depth the two edge rounds meet.

`working.py` lowers that exact recipe to a drilled full-size cylinder followed
by a native `solid.fillet` operation on the two outside edges. This avoids the
CAD kernel's slow tangent torus unions. Hole edges are not selected for rounding.

The adapter checks the complete expected body before optimizing, preserves
component trace indices and retains the original exact CSG tree for reference
verification. The native file has an editable `circle_edge_radius` parameter
and a named `circle_rim_rounding` feature after the hole features. The feature
also appears in each published structure JSON file.

The adapter runs only inside this project's serial native worker and restores
the shared pipeline compiler when the context exits. Shared library files are
not modified. A changed body recipe fails explicitly until this adapter is
updated to recognize it.
