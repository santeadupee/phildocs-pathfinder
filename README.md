# PhilDocs-Pathfinder

DS 170 final project by Vanessa Mae I. Perote and Mary Antonette Santillan.

The system takes an applicant profile and the documents they want, uses forward chaining (production rules) to derive eligibility, fee waivers and prerequisites, checks for blocked dependencies, and uses A* search (with Uniform-Cost Search as the baseline) to order the documents at the lowest known cost.

The knowledge base is provisional. Confirm requirements and fees with the issuing office.

## Files

| File | Contents |
|---|---|
| `PhilDocs_Pathfinder.ipynb` | The full system: knowledge base, rules, search, demo and evaluation |
| `reproduce_report.py` | Reruns the evaluation and reproduces the report's Table 1, Table 2 and Section 4.3 |
| `requirements.txt` | Packages for running the notebook locally |

## Rerun the evaluation

Requires Python 3. No packages need to be installed.

```bash
git clone https://github.com/santeadupee/phildocs-pathfinder.git
cd phildocs-pathfinder
python3 reproduce_report.py
```

Expected results:

| Report item | Expected |
|---|---|
| Checks on the 20 simulated profiles | 157 / 157 |
| Controlled tests | 10 / 10 |
| Total nodes expanded | A*: 1450, UCS: 6976 (79.2% fewer) |
| Without P18 and P19 | A*: 205, UCS: 256 (19.9% fewer) |
| Table 2: NBI Clearance requires a Valid ID | 6 original plans infeasible |
| Table 2: Driver's License also requires a PSA birth certificate | 1 original plan infeasible (P10), 4 to 6 steps |
| Table 2: PRC ID fee of PHP 1,050 | P12 known cost 0 to 1050 |
| Table 2: Civil Service eligibility certificate free | No plan changed |
| Section 4.3: loops of length 3, 8, 9, 10, 12 | All blocked; loop reported only for 3 and 8 |

## Run the notebook

**Google Colab:** upload `PhilDocs_Pathfinder.ipynb` to [Colab](https://colab.research.google.com), then choose Runtime > Run all. A GPU is not needed.

**Local:**

```bash
pip install -r requirements.txt
jupyter notebook PhilDocs_Pathfinder.ipynb
```

The **Interactive User Demo** cell waits for typed answers. Answer its prompts so the cells after it can run.

`reproduce_report.py` and this README were prepared with help from Claude.
