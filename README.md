# PhilDocs-Pathfinder

DS 170 final project by Vanessa Mae I. Perote and Mary Antonette Santillan.

The system takes an applicant profile and the documents they want, uses forward chaining (production rules) to derive eligibility, fee waivers and prerequisites, checks for blocked dependencies, and uses A* search (with Uniform-Cost Search as the baseline) to order the documents at the lowest known cost.

The knowledge base is provisional. Confirm requirements and fees with the issuing office.

## Files

| File | Contents |
|---|---|
| `PhilDocs_Pathfinder.ipynb` | The full system: knowledge base, rules, search, demo and evaluation |
| `report_probes.py` | Extra code for the report's cases T9, T10 and the F1 check |
| `requirements.txt` | Packages for running locally |

## How to run

**Google Colab:** open [colab.research.google.com](https://colab.research.google.com), upload the notebook, then choose Runtime > Run all. A GPU is not needed.

**Local (Python 3):**

```bash
pip install -r requirements.txt
jupyter notebook PhilDocs_Pathfinder.ipynb
```

Then run all cells.

The **Interactive User Demo** cell waits for typed answers. Answer its prompts so the cells after it can run.

## Reproduce the evaluation

Run all cells of `PhilDocs_Pathfinder.ipynb` in order. Expected results:

| Result | Expected |
|---|---|
| Checks on the 20 simulated profiles | 157 / 157 |
| Controlled tests | 10 / 10 |
| Total nodes expanded | A*: 1450, UCS: 6976 |

Run times in milliseconds vary by machine.

For report cases T9 and T10 and the F1 "Valid ID" check: after running all cells, paste the contents of `report_probes.py` into a new cell at the end of the notebook and run it. The F1 check changes only a temporary copy of the knowledge base.
