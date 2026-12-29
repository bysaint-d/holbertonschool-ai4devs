# Structured Bug Reports

## Bug Report – bug1.py

- **Summary:** The function definition was missing a colon, causing a Python SyntaxError.
- **Root Cause:** The function declaration `def greet_user(name)` did not end with a colon, which prevented Python from parsing the function.
- **Resolution:** AI identified the missing colon and suggested adding it after the function parameters. I applied the correction in `bug1_fixed.py` and validated the program using Python 3.
- **Lessons Learned:** Python function definitions must end with a colon. Small syntax errors can prevent an entire program from running.

## Bug Report – bug2.js

- **Summary:** The function used division instead of multiplication, producing an incorrect mathematical result.
- **Root Cause:** The division operator `/` was used instead of the multiplication operator `*`.
- **Resolution:** AI identified the incorrect operator and suggested replacing `/` with `*`. I applied the correction in `bug2_fixed.js`. The expected result for 20 and 5 was 100. The code logic was reviewed, but runtime validation was initially unavailable because Node.js was not installed.
- **Lessons Learned:** A program can run without syntax errors and still produce incorrect results. Logical errors require checking the expected output.

## Bug Report – bug3.py

- **Summary:** The function attempted to access an invalid list index, causing an IndexError.
- **Root Cause:** The code accessed `items[3]` even though the list contained only three elements. Valid indexes were 0, 1, and 2.
- **Resolution:** AI suggested changing `items[3]` to `items[2]`. I applied this correction in `bug3_fixed.py` and added a length check to return `None` when the list contains fewer than three elements. The program was tested successfully with Python 3.
- **Lessons Learned:** Python list indexing starts at zero. Checking list length before accessing an element helps prevent runtime errors.

## Bug Report – bug4.c

- **Summary:** The loop did not print the final number 5 because of an incorrect loop condition.
- **Root Cause:** The condition `i < 5` stopped the loop before it could print 5.
- **Resolution:** AI identified the off-by-one error and suggested changing the condition to `i <= 5`. I applied the correction in `bug4_fixed.c`, compiled the program with GCC, and verified that it printed numbers from 1 through 5.
- **Lessons Learned:** Loop boundaries must be checked carefully, especially when the final value must be included.

## Bug Report – bug5.py

- **Summary:** The program attempted to add a string and an integer, which caused a TypeError.
- **Root Cause:** The first number was defined as a string (`"10"`), while the second number was an integer (`5`). Python does not allow direct addition between these incompatible types.
- **Resolution:** AI identified the type mismatch and suggested changing `number1 = "10"` to `number1 = 10`. I applied the correction in `bug5_fixed.py` and successfully tested the program using Python 3. The result was 15.
- **Lessons Learned:** Variables should have compatible data types when performing arithmetic operations. Type conversion can prevent type-related errors.

## Conclusion

During this project, I investigated five different bugs using AI assistance. The bugs included a syntax error, a logical error, a runtime exception, an off-by-one error, and a data type error.

AI helped identify the root causes and suggested possible solutions. I reviewed the suggestions, applied the necessary changes manually, and validated the corrected programs.

This project helped me understand how to use AI effectively during debugging, analyze errors, verify solutions, and document the debugging process.
