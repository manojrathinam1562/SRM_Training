# =====================================================================
# EXERCISE 1: Code from comments and suggestions (GitHub Copilot inline suggestions)
#
# For each function: delete the "raise NotImplementedError" line, press Enter if needed,
# and wait for Copilot's dimmed suggestion (ghost text). Read it.
#   Tab = accept   Escape = dismiss   Ctrl + Right Arrow = accept one word
# Accept only code that does what the docstring says. Then check with the tests:
#     python -m unittest -v test_exercise_1
# Expected now (planned, the functions are empty):
#   Ran 6 tests
#   FAILED (errors=6)
# Expected when all three functions are correct:
#   Ran 6 tests
#   OK
# No Copilot? Write the three functions yourself: the tests check them the same way.
# =====================================================================


def gst_amount(price, rate_pct=18):
    """Return the GST on a price, rounded to 2 decimals.

    rate_pct is the GST rate in percent (18 if not given).
    Examples: gst_amount(1000) -> 180.0, gst_amount(999.99, 5) -> 50.0
    """
    raise NotImplementedError("Exercise 1: write gst_amount")


def is_valid_pin(pin):
    """Return True if pin (a string) is an Indian PIN code: exactly 6 digits, not starting with 0.

    Examples: "600001" -> True, "060001" -> False, "60001" -> False, "6000a1" -> False
    """
    raise NotImplementedError("Exercise 1: write is_valid_pin")


def city_totals(lines):
    """lines is a list of (city, amount) pairs. Return a dictionary {city: total amount}.

    Example: [("Chennai", 1000), ("Bengaluru", 500), ("Chennai", 400)]
             -> {"Chennai": 1400, "Bengaluru": 500}
    """
    raise NotImplementedError("Exercise 1: write city_totals")
