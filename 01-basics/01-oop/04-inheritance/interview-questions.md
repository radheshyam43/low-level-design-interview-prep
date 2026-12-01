# Interview Questions: Inheritance

<details><summary>1. What is inheritance?</summary>

A child class reuses and can extend or change the behaviour of a parent class.
</details>
<details><summary>2. What is method overriding?</summary>

The child defines a method with the same name as the parent's, and the child's version is used for its objects.
</details>
<details><summary>3. What happens if a child defines <code>__init__</code> without calling <code>super().__init__(name)</code>?</summary>

The parent's `__init__` does not run, so `self.name` is never set and `login` raises `AttributeError`.
</details>
<details><summary>4. What is the MRO?</summary>

Method Resolution Order: the order in which Python searches classes for a method. See it with `CycleRider.__mro__`. `super()` follows this order.
</details>
<details><summary>5. Practice: a rider switches from a cycle to a bike during the day. Is inheritance still a good fit?</summary>

No. An object should not need to change its class. Give the rider a `vehicle` and swap it: that is composition.
</details>
