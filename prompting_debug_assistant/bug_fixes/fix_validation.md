# Fix Validation Report

## Bug 1 – bug1.py

**Original Issue:** Missing colon in the function definition.

**Fix Applied:** Added the missing colon after the function parameters.

**Validation:** Executed using Python 3.

**Test Result:** PASS

**Expected Output:** Hello, Alex

---

## Bug 2 – bug2.js

**Original Issue:** Division operator used instead of multiplication.

**Fix Applied:** Replaced the division operator `/` with multiplication `*`.

**Validation:** Code logic reviewed. Runtime testing was not possible because Node.js is not installed.

**Test Result:** LOGIC VERIFIED, RUNTIME TEST PENDING

**Expected Output:** 100

---

## Bug 3 – bug3.py

**Original Issue:** Accessing an invalid list index.

**Fix Applied:** Changed `items[3]` to `items[2]`.

**Validation:** Executed using Python 3.

**Test Result:** PASS

**Output:** 30

---

## Bug 4 – bug4.c

**Original Issue:** Loop excluded the number 5.

**Fix Applied:** Changed `i < 5` to `i <= 5`.

**Validation:** Compiled using GCC and executed successfully.

**Test Result:** PASS

**Output:** Numbers from 1 through 5.

---

## Bug 5 – bug5.py

**Original Issue:** Adding a string and an integer.

**Fix Applied:** Changed `"10"` to integer `10`.

**Validation:** Executed using Python 3.

**Test Result:** PASS

**Output:** 15

---

## Conclusion

Four programs passed runtime testing. The JavaScript correction was reviewed, but runtime testing remains pending because Node.js is unavailable.
