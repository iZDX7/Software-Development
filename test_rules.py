import pytest

from rules import can_create, order_status

# ------------------------------------------------------------
# YOUR TEST CASES
# Each line is one test case (see 2.2 in the workbook).
# Write the inputs, then the expected result, then # and the case ID.
# Add TC1-TC2 to LIMIT_CASES and TC3-TC4 to SPECIAL_CASES.
# ------------------------------------------------------------


# can_create(people, total_sar)  ->  True or False
LIMIT_CASES = [
    (2, 100, True),  # TC1: minimum valid order (2 people, 100 SAR)
    (2, 99, False),  # TC2: value immediately below the minimum
]



# order_status(total_sar)  ->  "ready" or "on_hold"
SPECIAL_CASES = [
    (100, "ready"),  # TC3: boundary immediately before the order goes on hold
    (99, "on_hold"),  # TC4: exact boundary where the order goes on hold
]



# Don't change anything below this line.


@pytest.mark.parametrize("people, total_sar, expected", LIMIT_CASES)
def test_limits(people: int, total_sar: int, expected: bool) -> None:
    # Arrange: the values come from one line in the list above
    # Act
    result = can_create(people, total_sar)
    # Assert
    assert result is expected


@pytest.mark.parametrize("total_sar, expected", SPECIAL_CASES)
def test_special_rule(total_sar: int, expected: str) -> None:
    # Arrange: the values come from one line in the list above
    # Act
    result = order_status(total_sar)
    # Assert
    assert result == expected
