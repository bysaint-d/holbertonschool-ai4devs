## Bug 1 – bug1.py

**Intended Behavior**: The program should define a function that accepts a user's name, creates a greeting message using that name, prints the message, and returns it. When the program runs with the name "Alex", it should display "Hello, Alex".

**Issue Type**: Syntax Error.

**Notes**: The function definition is missing a colon at the end of the first line. Python cannot parse the function definition until the syntax error is corrected.

---

## Bug 2 – bug2.js

**Intended Behavior**: The function should accept two numeric arguments, multiply them, and return the product. When called with 20 and 5, the expected result is 100, not 4.

**Issue Type**: Logical Error.

**Notes**: The function uses the division operator instead of the multiplication operator. The program runs without a syntax error, but produces an incorrect result.

---

## Bug 3 – bug3.py

**Intended Behavior**: The function should safely retrieve an item from a list and return it. The main program passes a list containing 10, 20, and 30. It should retrieve a valid item without crashing.

**Issue Type**: Runtime Exception.

**Notes**: The function tries to access index 3, but the list contains only three elements. Valid indexes are 0, 1, and 2. This causes an IndexError when the function is executed.

---

## Bug 4 – bug4.c

**Intended Behavior**: The program should print every integer from 1 through 5, including both the starting and ending values. It should display five numbers in ascending order.

**Issue Type**: Off-by-one Error.

**Notes**: The loop condition uses i < 5, so the loop stops when i reaches 5. As a result, the program prints only 1, 2, 3, and 4. The loop condition should allow the value 5 to be printed.

---

## Bug 5 – bug5.py

**Intended Behavior**: The function should accept two integer values, add them together, and return their numeric sum. With inputs 10 and 5, the expected result is the integer 15.

**Issue Type**: Misuse of Data Types.

**Notes**: The first input is defined as a string ("10"), while the second input is an integer (5). Python does not allow adding a string and an integer directly, so the operation raises a TypeError. Both values should be integers before addition.
