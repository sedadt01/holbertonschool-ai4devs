# Bug Reports

## Bug Report – bug1.py
- **Summary**: `last_n_items` returned one item too many.
- **Root Cause**: Off-by-one error: an extra `- 1` in the start index. When n equalled the list length, the index became -1.
- **Resolution**:
  - AI suggestion: remove the `- 1`.
  - Manual edits: none.
  - Before: `start = len(items) - n - 1`
  - After: `start = len(items) - n`
- **Lesson Learned**: Test boundaries, such as n equal to the list length.

## Bug Report – bug2.js
- **Summary**: The script did not run because of a SyntaxError.
- **Root Cause**: A closing parenthesis was missing in the `if` condition.
- **Resolution**:
  - AI suggestion: add the missing parenthesis.
  - Manual edits: none.
  - Before: `if (vowels.includes(char) {`
  - After: `if (vowels.includes(char)) {`
- **Lesson Learned**: Read the line in the error message and check that brackets match.

## Bug Report – bug3.py
- **Summary**: The report crashed on a student with no scores.
- **Root Cause**: `len(scores)` was 0, which raised ZeroDivisionError.
- **Resolution**:
  - AI suggestion: check for an empty list and print `N/A`.
  - Manual edits: none.
  - Before: `print(f"{name}: {average(scores):.1f}")`
  - After: `result = f"{average(scores):.1f}" if scores else "N/A"`, then `print(f"{name}: {result}")`
- **Lesson Learned**: Handle empty input before dividing by its length.

## Bug Report – bug4.js
- **Summary**: The cart total printed `04.50520.00` instead of `29.5`.
- **Root Cause**: Prices were strings, so `+=` joined text instead of adding.
- **Resolution**:
  - AI suggestion: convert with `Number()` and replace the `if`/`else` with one line.
  - Manual edits: none.
  - Before: `total += item.price;` (and `item.price * item.quantity`)
  - After: `total += Number(item.price) * item.quantity;`
- **Lesson Learned**: Convert input to the right type before calculating.

## Bug Report – bug5.c
- **Summary**: The maximum of all-negative values was reported as 0.
- **Root Cause**: `max` started at 0, which is larger than every negative value.
- **Resolution**:
  - AI suggestion: start with the first element (the array must be non-empty).
  - Manual edits: none.
  - Before: `int max = 0;`
  - After: `int max = values[0];`
- **Lesson Learned**: Initialise from the data, and test with negative values.
