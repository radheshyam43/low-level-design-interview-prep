# Interview Practice: Chain of Responsibility

Try each task in `code/` before opening the answer.

## 1. Add a regional head who can approve up to 35%, between the manager and the owner.

<details><summary>Expected approach</summary>

Create one more object, and connect it. No class changes.

```python
owner = Approver("owner", 50)
head = Approver("regional head", 35, owner)
manager = Approver("manager", 25, head)
```

</details>
<details><summary>Follow-up questions</summary>

- **The chain is now built in several places. What do you do?** Build it in one function, from a list of names and limits.

</details>

## 2. Before a booking, check the age, the licence and the number of days. Show the customer every problem at once.

<details><summary>Expected approach</summary>

Use a list of check functions. Each returns a problem or `None`. Run all of them and collect the problems. See [chain_of_responsibility_advanced.py](code/chain_of_responsibility_advanced.py).

</details>
<details><summary>Follow-up questions</summary>

- **When is it better to stop at the first problem?** When a later check needs an earlier one to pass, or when a check is slow or costs money.

</details>

## 3. How does a web framework use this pattern?

<details><summary>Expected approach</summary>

Each request passes through layers, called middleware: logging, login, and more. A layer can answer by itself, such as "please log in", or call the next one. On the way back, it can also change the answer.

</details>
<details><summary>Follow-up questions</summary>

- **Why does the order matter?** If the login check is after the page's work, the work is done for people who may not see it.

</details>

[← Back to the lesson](README.md)
