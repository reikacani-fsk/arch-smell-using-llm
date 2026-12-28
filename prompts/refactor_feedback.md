Your refactoring was checked. The result:

{result}

Improve it now. The goal is as few smells as possible in total, old and new ones together, within all your rules. The solution must build, and the tests that passed before must still pass.

1. For every smell in the result, find the types or methods that cause it. A smell with the id `new` was created by your refactoring.
2. Look for a better design: e.g. split a component into fewer parts or along other lines, keep types that are used together in one component<exact>, move a combination of calls that several methods repeat into one method</exact>, or take back a change that creates more smells than it removes. A smell that looks acceptable to you still counts: leave it only if every way to remove it breaks a rule or creates at least as many new smells.
3. Improve the design, not only the number: <exact>do not choose names with `Util` or `Helper` so that Designite ignores a type, and </exact>do not add classes that only pass calls on.
4. Call `submit_refactoring` again. Describe the whole refactoring, not only your last changes: every original smell with its id, and in the summary the new smells that remain and why.

You can submit {rounds} more times and get the new result each time. The best version you submit counts: the one with the fewest smells that builds and passes the tests. If you find no sound change that lowers the number any further, submit again without changing the code; this ends the session.
