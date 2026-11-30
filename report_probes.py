# Probe cases for the report (T9, T10): expected results come from official pages / the KB eligibility text,
# not from spec_*, so these can disagree with the system.
for label, prof in [
    ("T9 eligible, owns no ID, wants NBI Clearance", dict(ra11261=YES, possessed=[], target_documents=["NBI Clearance"])),
    ("T10 not Filipino, wants Philippine Passport", dict(ra11261={**YES, "filipino": False}, possessed=[], target_documents=["Philippine Passport"]))]:
    pr = build_problem(prof)
    a, u = search(pr, "astar"), search(pr, "ucs")
    print(label, "| status:", pr["status"], "| blocked:", pr["deps"]["blocked"])
    print("   plan:", " > ".join(a["path"]), "| known cost: PHP", a["cost"], "| A* nodes:", a["expanded"], "| UCS nodes:", u["expanded"])

# F1 check: add ONE Valid ID prerequisite to NBI on a temporary copy, then restore the original.
import copy
_orig = DOCS
try:
    DOCS = copy.deepcopy(_orig)
    DOCS["NBI Clearance"]["prerequisites"].append("Valid ID")
    r = search(build_problem(dict(ra11261=YES, possessed=[], target_documents=["NBI Clearance"])), "astar")
    print("T9 with Valid ID prerequisite:", " > ".join(r["path"]))
finally:
    DOCS = _orig
