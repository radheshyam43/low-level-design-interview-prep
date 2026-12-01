# Interview Questions: Class and Object

<details><summary>1. What is the difference between a class and an object?</summary>

A class is the definition. An object is one instance created from it, with its own data.
</details>
<details><summary>2. Is <code>__init__</code> the constructor?</summary>

It is often called that, but `__new__` creates the object and `__init__` then initialises it.
</details>
<details><summary>3. What goes wrong if <code>items = []</code> is written directly under <code>class Order:</code>?</summary>

It becomes a class attribute, so all orders share one list. Asha's dosa would appear in Ravi's order.
</details>
<details><summary>4. What is the difference between <code>==</code> and <code>is</code> for objects?</summary>

`is` checks whether both names refer to the same object. `==` calls `__eq__`, which by default also compares identity.
</details>
<details><summary>5. Practice: add <code>remove_item(name)</code>. What should happen if the item is missing?</summary>

Either raise a clear error or ignore it, but choose on purpose and write a test for it. An error is safer, because it exposes the caller's mistake.
</details>
