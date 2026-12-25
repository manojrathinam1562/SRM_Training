# =====================================================================
# EXERCISE 4: Debug a failing test with Copilot
# Check:   python -m unittest -v test_exercise_4
# Expected now (planned, the function has two bugs):
#   Ran 3 tests
#   FAILED (failures=2)
# Expected after your fix:
#   Ran 3 tests
#   OK
#
# Suggested prompt (Chat view, with this file and the test output attached):
#   "test_ten_percent_discount fails: expected 1260.0, got 40.0. Explain the cause in
#    discounted_total and suggest the smallest fix. Do not change the tests."
# Check Copilot's answer against the docstring, then run ALL the tests again.
# =====================================================================


def discounted_total(lines, discount_pct):
    """Return the order total after a percentage discount, rounded to 2 decimals.

    lines is a list of (quantity, unit_price) pairs.
    Example: discounted_total([(1, 1000), (2, 200)], 10) -> 1260.0
    """
    total = 0
    for quantity, unit_price in lines:
        total = quantity * unit_price
    return round(total * discount_pct / 100, 2)
