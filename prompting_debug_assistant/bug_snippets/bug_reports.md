# Structured Bug Reports

## Bug Report – bug1.py

- **Summary:** The function definition was missing a colon, causing a Python syntax error.
- **Root Cause:** The function declaration `def greet_user(name)` did not include the required colon. Incorrect indentation also affected the code structure.
- **Resolution:** AI identified the missing colon and indentation problems. I manually added the colon and corrected the indentation in `bug1_fixed.py`.
- **Lessons Learned:** Python function definitions must end with a colon, and proper indentation is essential for valid Python code.

## Bug Report – bug2.js

- **Summary:** The JavaScript code used division instead of multiplication, producing an incorrect calculation.
- **Root Cause:** The wrong arithmetic operator `/` was used instead of `*`.
- **Resolution:** AI identified the incorrect operator. I manually replaced `/` with `*` in `bug2_fixed.js`.
- **Lessons Learned:** Always verify arithmetic operators and test calculations with known expected results.

## Bug Report – bug3.py

- **Summary:** The program attempted to access an invalid list index, causing an IndexError.
- **Root Cause:** The code accessed `items[3]` even though the list contained only three elements. Python list indexing starts at zero.
- **Resolution:** AI identified the incorrect index. I manually changed `items[3]` to `items[2]` in `bug3_fixed.py`.
- **Lessons Learned:** Always remember that list indexes start at zero and stay within the valid index range.

## Bug Report – bug4.c

- **Summary:** The loop did not include the final expected number because of an incorrect loop condition.
- **Root Cause:** The condition `i < 5` stopped the loop before reaching 5.
- **Resolution:** AI identified the off-by-one error. I manually changed the condition to `i <= 5` in `bug4_fixed.c`.
- **Lessons Learned:** Loop boundaries are important. Always check whether the first and last expected values are included.

## Bug Report – bug5.py

- **Summary:** The program attempted to add a string to an integer, causing a TypeError.
- **Root Cause:** The value `"10"` was a string, while `5` was an integer. Python does not allow direct addition between these different types.
- **Resolution:** AI identified the type mismatch. I manually converted `"10"` into the integer `10` in `bug5_fixed.py`.
- **Lessons Learned:** Always check variable data types before performing arithmetic operations. Use type conversion when necessary.

## Conclusion

During this debugging project, I investigated five different bugs using AI assistance. I learned how to identify syntax errors, incorrect operators, indexing problems, loop boundary errors, and data type mismatches.

AI helped identify the root causes and suggest solutions. I reviewed the suggestions, applied the corrections manually, and tested the fixed code.

This project improved my understanding of debugging, code validation, and effective AI-assisted problem solving.