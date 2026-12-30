# Bug Descriptions
## Bug 1 – bug1.py

Intended Behavior: Return the last n items of a list, in their original order.
Issue Type: Off-by-one error.
Notes: Returns one item too many when n < len(items). When n == len(items), the start index becomes -1 and only the last item is returned.

## Bug 2 – bug2.js

Intended Behavior: Count the vowels in a string, ignoring case.
Issue Type: Syntax error.
Notes: A closing parenthesis is missing in the if condition, so the script does not run at all.

## Bug 3 – bug3.py

Intended Behavior: Print each student's average score, showing "N/A" for a student with no scores.
Issue Type: Runtime exception (ZeroDivisionError).
Notes: The empty score list is not handled. The report stops partway, so later students are never printed.

## Bug 4 – bug4.js

Intended Behavior: Return the numeric total of price × quantity for all cart items (29.5 for the sample cart).
Issue Type: Data type misuse (string concatenation instead of addition).
Notes: * converts strings to numbers, but += with a string concatenates. No error is raised.

## Bug 5 – bug5.c

Intended Behavior: Return the largest value in a non-empty integer array (-5 for the sample data).
Issue Type: Logical error (wrong initial value).
Notes: max starts at 0, so an array of only negative numbers returns 0.
