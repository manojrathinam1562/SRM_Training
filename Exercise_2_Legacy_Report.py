# =====================================================================
# EXERCISES 2 and 3: A legacy report. It WORKS, but it is hard to read.
#
# Run it:   python Exercise_2_Legacy_Report.py
# Expected output:
#   Chennai 2400
#   Hyderabad 1900
#   Bengaluru 1800
#   TOTAL 6100
# Its tests pin down this behaviour:   python -m unittest -v test_exercise_2
# Expected:
#   Ran 2 tests
#   OK
#
# Exercise 2 (explain and document) - suggested prompts:
#   Select city_report > right-click > Explain
#   Ctrl + I:  "Add a docstring to city_report that explains the input file, which
#               statuses count as revenue, and what the function returns.
#               Do not change any code."
# Exercise 3 (refactor) - suggested prompt in the Chat view, with this file attached:
#   "Refactor city_report for readability: clear variable names, open the file with
#    'with', use dict.get and sorted. Keep the function name, its return value and
#    the printed output exactly the same."
# After every change, run the tests again. They must still show OK.
# =====================================================================
import csv


def city_report(p):
    d = {}
    t = 0
    for r in csv.DictReader(open(p, encoding="utf-8")):
        if r["status"] == "Delivered" or r["status"] == "Shipped":
            a = int(r["qty"]) * int(r["price"])
            if r["city"] in d:
                d[r["city"]] = d[r["city"]] + a
            else:
                d[r["city"]] = a
            t = t + a
    l = []
    for k in d:
        l.append((k, d[k]))
    l.sort(key=lambda x: -x[1])
    return l, t


if __name__ == "__main__":
    rows, total = city_report("order_lines.csv")
    for c, v in rows:
        print(c, v)
    print("TOTAL", total)
