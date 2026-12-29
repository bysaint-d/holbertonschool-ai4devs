# Fix Validation Report

## Bug 1
**Command:** `python3 bug_fixes/bug1_fixed.py`
**Exit code:** 0
**Actual terminal output:**
```text
Starting program
Hello, Alex

```
**Result:** PASS

## Bug 2
**Command:** `node bug_fixes/bug2_fixed.js`
**Exit code:** 0
**Actual terminal output:**
```text
First number: 20
Second number: 5
Multiplication result: 100

```
**Result:** PASS

## Bug 3
**Command:** `python3 bug_fixes/bug3_fixed.py`
**Exit code:** 0
**Actual terminal output:**
```text
Original list: [10, 20, 30]
Getting item from list
List length: 3
Selected item: 30

```
**Result:** PASS

## Bug 4
**Command:** `bash -c gcc bug_fixes/bug4_fixed.c -o /tmp/bug4 && /tmp/bug4`
**Exit code:** 0
**Actual terminal output:**
```text
Printing numbers from 1 to 5
Number: 1
Number: 2
Number: 3
Number: 4
Number: 5
Finished printing numbers

```
**Result:** PASS

## Bug 5
**Command:** `python3 bug_fixes/bug5_fixed.py`
**Exit code:** 0
**Actual terminal output:**
```text
First number: 10
Second number: 5
Addition result: 15

```
**Result:** PASS

## Additional Assertion Tests
- greet_user('John') returns Hello, John: PASS
- get_item([10, 20, 30]) returns 30: PASS
- get_item([]) returns None: PASS
- get_item([10]) returns None: PASS
- add_numbers(10, 5) returns 15: PASS
- add_numbers(-2, 2) returns 0: PASS
- add_numbers(0, 0) returns 0: PASS
