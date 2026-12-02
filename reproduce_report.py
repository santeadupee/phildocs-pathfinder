"""Rerun the evaluation in PhilDocs_Pathfinder.ipynb and reproduce the report's figures.

Usage:  python3 reproduce_report.py          (standard library only)

The notebook's code cells are executed as they are, except the interactive demo,
which waits for typed input. Knowledge Base changes below are made on temporary copies.
"""
import contextlib
import copy
import io
import json
from pathlib import Path

NOTEBOOK = Path(__file__).with_name("PhilDocs_Pathfinder.ipynb")

nb = {}
for cell in json.loads(NOTEBOOK.read_text(encoding="utf-8"))["cells"]:
    source = "".join(cell["source"])
    if cell["cell_type"] == "code" and "run_interactive_demo()" not in source:
        with contextlib.redirect_stdout(io.StringIO()):
            exec(source, nb)


def profiles():
    for name, ra, owned, targets, school in nb["SIMS"]:
        profile = dict(ra11261=ra, possessed=owned, target_documents=targets)
        if school:
            profile["school_type"] = school
        yield name, profile


print("SECTION 3: EVALUATION")
rows, details, pairs, items, unknown = nb["evaluate"](verbose=False)
checks = [v for row in rows for v in row.values() if v is not None]
print(f"Checks on the 20 simulated profiles: {sum(checks)} / {len(checks)} (failures: {len(details)})")
print(f"Controlled tests: {sum(nb['ctrl'])} / {len(nb['ctrl'])}")

print("\nTable 1. A* and UCS")
print(f"{'Profile':<42}{'Known cost':>11}{'Unknown':>9}{'A*':>7}{'UCS':>7}")
for (name, astar, ucs, cost), (_, _, n_unknown) in zip(pairs, unknown):
    print(f"{name:<42}{cost:>11}{n_unknown:>9}{astar:>7}{ucs:>7}")


def totals(label, selected):
    astar, ucs = sum(p[1] for p in selected), sum(p[2] for p in selected)
    print(f"{label}: A* {astar}, UCS {ucs}, reduction {100 * (1 - astar / ucs):.1f}%")


totals("All plans", pairs)
totals("Without P18 and P19", [p for p in pairs if not p[0].startswith(("P18", "P19"))])
print(f"A* expanded fewer nodes in {sum(p[1] < p[2] for p in pairs)} profiles, "
      f"the same number in {sum(p[1] == p[2] for p in pairs)}")

print("\nSECTION 4.1, Table 2: one temporary Knowledge Base change at a time")
original = nb["DOCS"]
baseline = {}
for name, profile in profiles():
    problem = nb["build_problem"](profile)
    if problem["goal"]:
        baseline[name] = nb["search"](problem)


def add_prerequisite(document, prerequisite):
    return lambda docs: docs[document]["prerequisites"].append(prerequisite)


def set_fee(document, fee):
    return lambda docs: docs[document].update(regular_fee=fee)


changes = [
    ("NBI Clearance requires a Valid ID", add_prerequisite("NBI Clearance", "Valid ID")),
    ("Driver's License also requires a PSA birth certificate", add_prerequisite("Driver's License", "PSA Birth Certificate")),
    ("PRC ID fee of PHP 1,050", set_fee("PRC Professional ID", 1050)),
    ("Civil Service eligibility certificate free", set_fee("Civil Service Eligibility / COE", 0)),
]
for label, change in changes:
    docs = copy.deepcopy(original)
    change(docs)
    nb["DOCS"] = docs
    infeasible, changed = [], []
    try:
        for name, profile in profiles():
            if name not in baseline:
                continue
            old = baseline[name]
            owned = set(profile["possessed"])
            valid = nb["spec_valid_plan"](old["path"], profile["target_documents"], owned,
                                          nb["spec_status"](profile["ra11261"]), profile.get("school_type"))
            new = nb["search"](nb["build_problem"](profile))
            if not valid:
                infeasible.append(name[:3])
            if not valid or new["path"] != old["path"] or new["cost"] != old["cost"]:
                changed.append(f"{name[:3]}: cost {old['cost']} -> {new['cost']}, steps {len(old['path'])} -> {len(new['path'])}, "
                               f"same documents: {set(old['path']) == set(new['path'])}")
    finally:
        nb["DOCS"] = original
    print(f"\n{label}\n  original plans now infeasible: {len(infeasible)} {infeasible}")
    for line in changed or ["no plan changed"]:
        print("  " + line)

print("\nSECTION 4.3: artificial circular dependencies")
for length in (3, 8, 9, 10, 12):
    reqs = {f"D{i}": {f"D{(i + 1) % length}"} for i in range(length)}
    result = nb["analyze_dependencies"](reqs, set(), list(reqs), id_providers=[], valid_id="Valid ID")
    print(f"length {length:>2}: blocked {len(result['blocked'])}/{length}, loop reported: {bool(result['loops'])}")
