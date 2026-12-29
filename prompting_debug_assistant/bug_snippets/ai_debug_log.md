# AI Debugging Log

## Bug 1 – bug1.py

**AI Diagnosis:**
The function definition is missing a colon after its parameters. This causes a Python SyntaxError.

**Suggested Fix:**
Add a colon after the function declaration.

**Corrected Code:**
    def greet_user(name):
        message = "Hello, " + name
        print(message)
        return message

**Alternative Fixes Tested:**
No alternative fixes tested.

**Result:**
The program successfully prints Hello, Alex.

---

## Bug 2 – bug2.js

**AI Diagnosis:**
The function uses division instead of multiplication.

**Suggested Fix:**
Replace the division operator / with the multiplication operator *.

**Corrected Code:**
    function multiplyNumbers(a, b) {
        let result = a * b;
        return result;
    }

**Alternative Fixes Tested:**
No alternative fixes tested.

**Result:**
The expected result for 20 and 5 is 100. Runtime testing was not possible because Node.js is not installed.

---

## Bug 3 – bug3.py

**AI Diagnosis:**
The code accesses index 3 in a list containing only three elements. This causes an IndexError.

**Suggested Fix:**
Change items[3] to items[2].

**Corrected Code:**
    return items[2]

**Alternative Fixes Tested:**
No alternative fixes tested.

**Result:**
The program successfully returns 30.

---

## Bug 4 – bug4.c

**AI Diagnosis:**
The loop condition i < 5 stops before printing 5.

**Suggested Fix:**
Change the condition to i <= 5.

**Corrected Code:**
    for (i = 1; i <= 5; i++)
    {
        printf("Number: %d\n", i);
    }

**Alternative Fixes Tested:**
No alternative fixes tested.

**Result:**
The program successfully prints numbers from 1 through 5.

---

## Bug 5 – bug5.py

**AI Diagnosis:**
The first number is a string and the second is an integer. Adding these incompatible types causes a TypeError.

**Suggested Fix:**
Change number1 = "10" to number1 = 10.

**Corrected Code:**
    number1 = 10
    number2 = 5

**Alternative Fixes Tested:**
Converting the string using int(number1) is another possible solution, but it was not separately tested.

**Result:**
The program successfully prints the addition result 15.
