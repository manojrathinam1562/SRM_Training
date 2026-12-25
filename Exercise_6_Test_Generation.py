# =====================================================================
# EXERCISE 6: Generate tests for working code
#
# This file contains a deliberately small, working function. Do not change the
# function while completing this exercise.
#
# Suggested prompt:
#   "Generate unittest cases for format_order_id. Cover the normal format, the
#    no-prefix case, leading and trailing zeros, and invalid input. Keep the
#    docstring behavior unchanged."
#
# Check Copilot's tests before accepting them. A plausible test is not useful if
# it repeats an implementation assumption or does not reflect the docstring.
#     python -m unittest -v test_exercise_6
# =====================================================================


def format_order_id(order_id):
    """Format an integer order ID as ORD- followed by four digits.

    Examples:
      format_order_id(42) -> "ORD-0042"
      format_order_id(10001) -> "ORD-10001"

    Raise ValueError for a boolean or a non-integer.
    Raise ValueError for an integer outside 1 through 99999.
    """
    if isinstance(order_id, bool) or not isinstance(order_id, int):
        raise ValueError("order_id must be an integer")
    if order_id < 1 or order_id > 99999:
        raise ValueError("order_id must be between 1 and 99999")
    return f"ORD-{order_id:04d}"
