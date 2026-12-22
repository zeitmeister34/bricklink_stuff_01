import json
import os

import trimesh

os.makedirs("input", exist_ok=True)
os.makedirs("output", exist_ok=True)

# Smoke test: wenn kein Input vorhanden, Testwuerfel erzeugen
inputs = [f for f in os.listdir("input") if f.lower().endswith((".obj", ".stl", ".ply"))]
if not inputs:
    trimesh.creation.box(extents=[10.0, 10.0, 10.0]).export("input/smoke_test_cube.obj")
    inputs = ["smoke_test_cube.obj"]

for name in inputs:
    path = os.path.join("input", name)
    mesh = trimesh.load(path, force="mesh")
    report = {
        "file": name,
        "vertices": int(len(mesh.vertices)),
        "faces": int(len(mesh.faces)),
        "extents": [float(x) for x in mesh.extents],
        "bounds_min": [float(x) for x in mesh.bounds[0]],
        "bounds_max": [float(x) for x in mesh.bounds[1]],
        "watertight": bool(mesh.is_watertight),
    }
    base = os.path.splitext(name)[0]
    mesh.export(os.path.join("output", base + "_processed.obj"))
    with open(os.path.join("output", base + "_report.json"), "w") as f:
        json.dump(report, f, indent=2)
    print("processed:", json.dumps(report))
