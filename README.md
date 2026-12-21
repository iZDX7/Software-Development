# Group Order Split

A small Python tool that checks the rules of a group order from an online store and splits the delivery cost between the people in the order.

## About

Group Order Split helps friends order together from one online store. It follows these rules:

- An order must have between 2 and 6 people.
- The minimum order value is 100 SAR.
- The delivery cost is shared equally between all people.
- If someone leaves the order and the remaining total becomes less than 100 SAR, the order goes on hold.

The tool has three functions in `rules.py`:

- `can_create(people, total_sar)` — checks if a new group order is allowed.
- `person_share(items_sar, delivery_sar, people)` — calculates what one person pays (own items plus an equal part of the delivery cost).
- `order_status(total_sar)` — returns `ready` or `on_hold` after someone leaves the order.

## How to use it

1. Install Python 3 on your computer.
2. Download this repository or clone it with `git clone`.
3. Use the functions from `rules.py` in your own code, for example:

```python
from rules import can_create, person_share, order_status

can_create(3, 150)        # True  -> 3 people and 150 SAR is allowed
can_create(2, 99)         # False -> below the 100 SAR minimum
person_share(80, 30, 3)   # 90.0  -> 80 SAR items + 30/3 SAR delivery
order_status(150)         # "ready"
order_status(99)          # "on_hold"
```

4. To run the tests:

```bash
python3 -m pip install -r requirements-dev.txt
python3 -m pytest test_rules.py -v
```

## How to add a change

1. Create your own branch from `main`. Never work directly on `main`:

```bash
git switch -c your-name/short-description
```

2. Make your change in the code or in the tests.
3. Run the tests with `python3 -m pytest test_rules.py -v` and make sure all tests pass.
4. Commit your change with a clear message. A bug fix commit must start with `Fix:`, for example: `Fix: compare total_sar against MIN_ORDER_SAR in order_status`.
5. Push your branch to GitHub and open a Pull Request (PR) using the PR template. Write what changed, why, and how you checked it.
6. Ask a teammate to review your PR. The review needs at least two comments, and each comment must start with `Must fix`, `Suggestion`, or `Question`.
7. After a teammate approves the PR, merge it into `main`. Never approve or merge your own PR.

## Team

Our team has four students. Each student works on one branch:

| # | Name | GitHub | Role |
|---|------|--------|------|
| 1 | (student 1 name - to add) | (username - to add) | Developer - fixed the `order_status` bug |
| 2 | (student 2 name - to add) | (username - to add) | Tester - wrote the limit test cases (TC1-TC2) |
| 3 | (student 3 name - to add) | (username - to add) | Tester - wrote the special test cases (TC3-TC4) |
| 4 | (student 4 name - to add) | (username - to add) | Documentation - README and GitHub templates |

> Note: the placeholder names above must be replaced with the real student names and GitHub usernames before the final submission. The repository is owned by [@iZDX7](https://github.com/iZDX7).
