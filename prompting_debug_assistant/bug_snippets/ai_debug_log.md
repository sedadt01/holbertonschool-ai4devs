bug1.py

Issue: last_n_items returns one item too many because of the extra - 1 in start. When n equals the list length, start is -1, so you get only the last item.

Fix:

python
start = len(items) - n

The examples then print ['d', 'e'] and all five letters.

bug2.js

Issue: This is a SyntaxError. The if condition is missing a closing parenthesis, so nothing runs.

Fix:

javascript
if (vowels.includes(char)) {

It then prints 6.

bug3.py

Issue: Murad has no scores, so len(scores) is 0 and the division raises ZeroDivisionError. Lala's average is never printed.

Fix: Handle the empty list inside the loop in report:

python
for name, scores in students.items():
    result = f"{average(scores):.1f}" if scores else "N/A"
    print(f"{name}: {result}")

bug4.js

Issue: The prices are strings. * converts them to numbers, but += with a string joins text, giving 04.50520.00.

Fix: Replace the whole if/else inside the loop with one line:

javascript
total += Number(item.price) * item.quantity;

It then prints Total: 29.5.

bug5.c

Issue: max starts at 0, which is larger than every value in an all-negative array, so the function returns 0.

Fix: Start with the first element (this assumes the array isn't empty):

c
int max = values[0];

It then prints Warmest: -5.
