# Reflection: AI-Assisted Debugging

## Easiest and hardest bugs
The easiest bug for the AI was the syntax error in `bug2.js`. Node reported a SyntaxError and pointed at the line, and the fix was one missing parenthesis. The divide-by-zero in `bug3.py` was also straightforward because the exception named the problem.

The harder ones, in principle, were those that fail without any error. `bug1.py` returned one extra item, `bug4.js` printed a joined string as a total, and `bug5.c` reported 0 as the largest of several negative numbers. Finding these depends on knowing what the program should do. The AI solved all five, but this was not a demanding test: the snippets were short, each had one planted bug, and the same AI wrote them. The suggestions therefore do not show how well it would handle unfamiliar code.

## Trust in the suggestions
I would give the suggestions moderate to high trust for small, isolated problems, but only after running them. All five fixes produced the expected output with no manual changes to the code. Even so, a correct example does not prove that a function handles every input. `find_max` still requires a non-empty array, and `average` still fails if it is called directly with an empty list.

## Where human judgment was needed
The main difficulties were around the code rather than inside it. My repository was at one point missing the fixed files, which I found by listing its contents and line counts. The validation document also needed several revisions. One version listed `[1,2,3,4,5]` as the test input while its log showed a run with letters. The fix was right, but the evidence did not match the claim. Review feedback exposed this, which shows that AI-written documentation needs checking as carefully as AI-written code.

A person also has to decide what correct behavior means. Printing "N/A" for a student without scores is a design choice. Another project might skip the student, show zero or raise an error.

## AI's role in real-world debugging
AI is useful as a fast second reader. It can explain an error message, suggest a likely cause, propose a small fix and draft test cases. This is especially helpful for a beginner, because an explanation teaches more than a corrected line alone.

Real projects are harder. Bugs may involve several files, configuration, timing or data that the AI cannot see. A confident answer based on incomplete context can be wrong. A sensible workflow is to reproduce the failure, give the AI the code, the error and the intended behavior, and then test its suggestion against normal and edge cases.

The main lesson is that AI can speed up debugging, but it does not remove responsibility for the result. The developer still has to define the goal, check the evidence and understand each change before committing it.
