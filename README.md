# GROUP ORDER

### A Rule-Based Group Ordering Project · RP05 Software Development

![Python](https://img.shields.io/badge/Language-Python-3776AB?style=for-the-badge&logo=python&logoColor=white)
![RP05](https://img.shields.io/badge/Project-RP05-8B7448?style=for-the-badge)
![Educational](https://img.shields.io/badge/Type-Educational%20Project-34495E?style=for-the-badge)

**Make group orders easier to validate, understand, and maintain.**

[Repository](https://github.com/iZDX7/Software-Development) · [Report an issue](https://github.com/iZDX7/Software-Development/issues)

---

## About

Group Order is a Python rule-validation project for shared group purchases. It checks whether an order meets the participant and minimum-value rules, then identifies whether the order is ready or on hold.

The project is built around the Group Order scenario from the RP05 Software Development final project. Its purpose is to keep business rules explicit, testable, and easy for another developer to understand.

## Project at a glance

| Item | Rule / detail |
|---|---|
| Scenario | Group Order |
| Minimum participants | 2 people |
| Maximum participants | 6 people |
| Minimum order total | 100 SAR |
| Order status | `ready` or `on_hold` |
| Main language | Python |
| Core files | `rules.py` and `test_rules.py` |

### Business rules

1. A group must contain at least 2 and no more than 6 people.
2. The order total must be 100 SAR or more to meet the minimum-order requirement.
3. An order below 100 SAR is placed on hold; an order at or above 100 SAR is ready.
4. The scenario states that the delivery cost is shared equally among the people in the order.

## How the rules work

### Order eligibility flow

```mermaid
flowchart TD
    A([Start]) --> B[/Enter participant count and order total/]
    B --> C{Are participants between 2 and 6?}
    C -- No --> X[Reject order creation]
    C -- Yes --> D{Is the total at least 100 SAR?}
    D -- No --> Y[Order does not meet the minimum]
    D -- Yes --> Z[Order is eligible to be created]
    X --> E([End])
    Y --> E
    Z --> E
```

### Order status decision

```mermaid
flowchart TD
    A([Check order total]) --> B{Total is 100 SAR or more?}
    B -- Yes --> C[ready]
    B -- No --> D[on_hold]
```

### Status reference

| Order total | Expected status | Meaning |
|---:|---|---|
| 99 SAR | `on_hold` | The minimum has not been reached. |
| 100 SAR | `ready` | The minimum is reached exactly. |
| 150 SAR | `ready` | The minimum is exceeded. |

## Project structure

```text
Software-Development/
│
├── rules.py          # Business rules and validation functions
├── test_rules.py     # Boundary and special-rule test cases
└── README.md         # Project documentation and setup guide
```

### Core modules

| File | Responsibility |
|---|---|
| `rules.py` | Holds the order eligibility and order-status rules. |
| `test_rules.py` | Holds the test cases used to check normal and boundary behaviour. |
| `README.md` | Explains the scenario, rules, setup, testing, and contribution workflow. |

## How to use it

Follow these steps to get the project running from a clean machine.

### 1. Prerequisites

- Git installed on your computer.
- Python 3 installed and available from your terminal.
- A terminal such as PowerShell, Command Prompt, or a macOS/Linux shell.

Check that Python is available:

```bash
python --version
```

On some systems, use:

```bash
python3 --version
```

### 2. Download the project

```bash
git clone https://github.com/iZDX7/Software-Development.git
```

Move into the project directory:

```bash
cd Software-Development
```

### 3. Create a virtual environment (Optional)

**Windows — PowerShell:**

```powershell
python -m venv .venv
.venv\Scripts\Activate.ps1
```

**Windows — Command Prompt:**

```bat
python -m venv .venv
.venv\Scripts\activate.bat
```

**macOS / Linux:**

```bash
python3 -m venv .venv
source .venv/bin/activate
```

### 4. Check the source files

```bash
python -m py_compile rules.py test_rules.py
```

If the command finishes without an error, Python can compile both files.

### 5. Run the tests

Install the test tools from `requirements-dev.txt`, then run the tests:

```bash
python3 -m pip install -r requirements-dev.txt
python3 -m pytest test_rules.py -v
```

Use the test cases in `test_rules.py` to verify the participant limits and the special minimum-order rule.

### 6. Try the public rule functions

The project exposes these rule functions:

- `can_create(people, total_sar)` — checks whether the group and order total satisfy the creation rules; returns `True` or `False`.
- `person_share(items_sar, delivery_sar, people)` — calculates what one person pays: their own items plus an equal part of the delivery cost.
- `order_status(total_sar)` — returns `ready` or `on_hold` according to the 100 SAR minimum.

Quick manual check:

```bash
python -c "from rules import can_create, order_status; print(can_create(2, 100)); print(order_status(99)); print(order_status(100))"
```

Expected output:

```text
True
on_hold
ready
```

> **Tip:** Run commands from the repository root — the directory that contains `rules.py` and `test_rules.py`.

## Testing strategy

The test cases are designed around the project requirements rather than arbitrary sample values. Boundary tests are especially important because a comparison such as `< 100` versus `<= 100` can change the result exactly at the threshold.

### What should be checked?

| Area | What to verify |
|---|---|
| Participant lower limit | 2 participants are accepted; a value below the limit is rejected. |
| Participant upper limit | 6 participants are accepted; a value above the limit is rejected. |
| Minimum order value | 100 SAR meets the requirement; a value below 100 SAR does not. |
| Special order status | Below 100 SAR returns `on_hold`; 100 SAR or more returns `ready`. |

### Test execution flow

```mermaid
flowchart LR
    A[Define test inputs] --> B[Call the rule function]
    B --> C[Compare actual result with expected result]
    C --> D{Do they match?}
    D -- Yes --> E[Pass]
    D -- No --> F[Investigate and report the defect]
    F --> G[Fix the relevant rule]
    G --> B
```

### Important implementation note

`order_status(total_sar)` must compare the **order amount** with `MIN_ORDER_SAR` (100 SAR). The participant limit is a different rule and must not be used as the monetary threshold.

## Troubleshooting

| Problem | What to do |
|---|---|
| `python` is not recognized | Install Python 3 and enable the option to add Python to PATH, then reopen the terminal. |
| `can't open file 'test_rules.py'` | Check that the terminal is in the repository root and that the file exists there. |
| `ModuleNotFoundError: rules` | Run the command from the same directory as `rules.py`. |
| A test returns an unexpected status | Check the input values, expected result, and the comparison against the 100 SAR threshold. |
| Syntax error | Recheck indentation, brackets, quotation marks, and the line reported by Python. |

## How to add a change

All contributions should be made on a separate branch and submitted for teammate review. Do not commit directly to `main`, and do not merge your own pull request.

### Recommended workflow

```mermaid
flowchart TD
    A[main] --> B[Create a personal branch]
    B --> C[Make one focused change]
    C --> D[Run the checks]
    D --> E[Commit with a clear message]
    E --> F[Open a Pull Request]
    F --> G[Teammate reviews and comments]
    G --> H{Approved?}
    H -- No --> C
    H -- Yes --> I[Merge into main]
```

1. **Create a branch** for your task, for example `tests-eyad` or `fix-order-status`.
2. **Make and check the change**, then commit it with a message that explains what changed.
3. **Open a Pull Request**, request a teammate review, respond to feedback, and merge only after approval.

For a bug fix, link the Pull Request to the relevant issue using `Closes #ISSUE_NUMBER` in its description. Use a commit message beginning with `Fix:` for the bug correction.

## Team

Team name: **G1**

| Team role | Member name | GitHub username |
|---|---|---|
| Product Owner | `زياد المعشوق` | `iZDX7` |
| Software Developer | `اياد المعشوق` | `X13rew` |
| QA Tester | `ابراهيم المشاري` | `Abokhalil502` |
| QA Engineer | `حسين الموسى` | `MrhussTheCoder` |

## Project information

- **Course:** RP05 — Software Development
- **Scenario:** B — Group Order
- **Repository:** [iZDX7/Software-Development](https://github.com/iZDX7/Software-Development)
- **Primary language:** Python

----

<div align="center">

**Built as a collaborative software-development learning project.**

</div>
