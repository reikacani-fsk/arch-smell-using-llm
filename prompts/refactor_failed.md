Your refactoring was checked, but the build or the tests fail, so it does not count yet:

{result}

Fix this now, within all your rules, and keep the refactoring. If your changes cannot be the cause of a failed test, e.g. because it depends on timing, leave the code as it is.

Then call `submit_refactoring` again and describe the whole refactoring, not only your last changes: every original smell with its id. Attempts left: {attempts}. If they all fail, the session ends.
