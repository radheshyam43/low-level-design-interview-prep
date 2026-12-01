# Interview Questions: Encapsulation

<details><summary>1. What is encapsulation?</summary>

Keeping data and the methods that work on it together, and controlling how the data can be changed.
</details>
<details><summary>2. What is the difference between <code>_balance</code> and <code>__balance</code>?</summary>

`_balance` is a convention. `__balance` is renamed by Python to `_Wallet__balance`, mainly to avoid name clashes in subclasses. Neither is truly private.
</details>
<details><summary>3. Why use <code>@property</code> instead of <code>get_balance()</code>?</summary>

Callers read it like a normal attribute, and you can start with a plain attribute and add checks later without changing their code.
</details>
<details><summary>4. Does a getter and setter for every field mean good encapsulation?</summary>

No. A setter with no rules exposes the data just the same. Prefer methods that describe an action, such as `pay`.
</details>
<details><summary>5. Practice: two threads call <code>pay(100)</code> at once with a balance of 100. What can go wrong?</summary>

Both can pass the balance check before either subtracts, leaving -100. Put the check and the update under one lock.
</details>
