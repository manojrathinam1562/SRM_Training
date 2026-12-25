DAY 29 PRACTICE - READ ME FIRST
===============================

Software: VS Code with the Python extension (installed on Day 17), Python 3.12,
Git for Windows, a free GitHub account and GitHub Copilot in VS Code (Copilot Free
is enough). There are no Python packages to install today.

1. Right-click Day29_Practice.zip > Extract All > Extract.
   Work inside the extracted folder, not inside the ZIP.
2. Open VS Code > File > Open Folder > choose the extracted Day29_Practice folder.
3. Terminal > New Terminal. The terminal opens inside this folder.
4. Sign in to Copilot: hover over the Copilot icon in the Status Bar (the bar at the
   bottom of the window) > Use AI Features > sign in with your GitHub account.
5. The exercises:
   1  Exercise_1_Suggestions.py     write 3 small functions with Copilot's suggestions
      check:  python -m unittest -v test_exercise_1
   2  Exercise_2_Legacy_Report.py   explain and document old code with Copilot Chat
      check:  python -m unittest -v test_exercise_2
   3  Exercise_2_Legacy_Report.py   refactor the same file; the same tests must pass
   4  Exercise_4_Buggy_Discount.py  find and fix two bugs
      check:  python -m unittest -v test_exercise_4
   5  Exercise_5_Git_Steps.txt      Git commands and a commit message drafted by Copilot
    6  Exercise_6_Test_Generation.py ask Copilot to create tests for working code
         check:  python -m unittest -v test_exercise_6
    7  Exercise_7_Safe_Username.py  find edge cases and implement validation
         check:  python -m unittest -v test_exercise_7
6. Each exercise file lists suggested prompts. Copilot answers differently each time:
   read every answer, then let the tests decide whether it is correct.

Planned results BEFORE you change anything:
   test_exercise_1   FAILED (errors=6)     the three functions are not written yet
   test_exercise_2   OK                    the legacy report works; keep it that way
   test_exercise_4   FAILED (failures=2)   two bugs for you to find
   test_exercise_6   FAILED (error=1)     replace the placeholder with Copilot-generated tests
   test_exercise_7   FAILED (errors=5)    implement the username validation rules

No Copilot (no account, no internet, or blocked by your network)? Do the same
exercises by hand: the tests tell you when you are right.
Never paste passwords, keys, customer data or company code into Copilot.

If "python" is not recognised, type "py" instead of "python".
To start everything again, extract the ZIP again into a NEW folder.
