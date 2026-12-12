# Interview Practice: Command

Try each task in `code/` before opening the answer.

## 1. Add redo to the history.

<details><summary>Expected approach</summary>

Keep a second list for undone commands. `undo()` moves a command there, and `redo()` runs it again and moves it back. A new command clears the second list. The full code is in [command_advanced.py](code/command_advanced.py).

</details>
<details><summary>Follow-up questions</summary>

- **Why clear it?** After a new change, the old steps no longer fit. Redoing them could overwrite the new work.

</details>

## 2. "Raise all prices by 10%" must be one undo. If one car fails, no price may change.

<details><summary>Expected approach</summary>

Make a command that holds a list of commands. `do()` runs them in order, and if one fails, it undoes the finished ones in reverse order. `undo()` also goes in reverse.

</details>
<details><summary>Follow-up questions</summary>

- **Why reverse order?** If two commands changed the same price, only reverse order gets back to the first value.
- **Which other pattern is this?** Composite: a group of commands can be used like a single command.

</details>

## 3. A command sends an SMS. How do you undo it?

<details><summary>Expected approach</summary>

You cannot. Send a second message that corrects the first. Or wait a few seconds before sending, so that "undo" can stop it in time. Many email apps work in this way.

</details>
<details><summary>Follow-up questions</summary>

- **How should the history treat such a command?** Do not add it to the undo list, and tell the user that it is final.

</details>

[← Back to the lesson](README.md)
