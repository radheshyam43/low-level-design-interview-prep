# Interview Questions: Abstraction

<details><summary>1. What is abstraction?</summary>

Showing what something can do while hiding how it does it.
</details>
<details><summary>2. How is it different from encapsulation?</summary>

Abstraction is about a simple interface. Encapsulation is about bundling data with behaviour and controlling access to it.
</details>
<details><summary>3. When does Python raise the error if a child forgets <code>pay</code>?</summary>

When you create an object of that child, not when the class is defined.
</details>
<details><summary>4. <code>ABC</code> or <code>Protocol</code>?</summary>

With `ABC`, a class normally inherits from it, and missing methods fail when an object is created. With `Protocol`, any class with the right methods matches, and a type checker verifies it.
</details>
<details><summary>5. Practice: add <code>CashPayment</code>. Which existing code must change?</summary>

`checkout` and the other payment classes stay the same. Only the code that chooses the payment method changes.
</details>
