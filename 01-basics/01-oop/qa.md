# OOP Questions and Answers

30 questions on the seven OOP topics. Answer aloud before opening each one.

[Basic](#basic) · [Medium](#medium) · [Advanced](#advanced)

## Basic

**1. What is the difference between a class and an object?**

<details><summary>Answer</summary>

A class is the design. An object is one instance of it, with its own data.

</details>

**2. What does `self` mean?**

<details><summary>Answer</summary>

The object the method was called on. `asha_car.drive(120)` is the same as `Car.drive(asha_car, 120)`.

</details>

**3. Is `__init__` the constructor?**

<details><summary>Answer</summary>

It is often called that. Strictly, `__new__` creates the object and `__init__` then sets it up.

</details>

**4. What are the four pillars of OOP?**

<details><summary>Answer</summary>

Encapsulation, abstraction, inheritance and polymorphism.

</details>

**5. What is the difference between an instance attribute and a class attribute?**

<details><summary>Answer</summary>

An instance attribute belongs to one object. A class attribute is shared by all objects, unless an object sets its own with the same name.

</details>

**6. Does Python have private attributes?**

<details><summary>Answer</summary>

Not strictly. `_km` is a convention. `__km` is renamed to `_Car__km`, which can still be reached.

</details>

**7. What is an abstract class?**

<details><summary>Answer</summary>

A class meant to be inherited from. If it derives from `ABC` and has unimplemented `@abstractmethod`s, you cannot create an object of it.

</details>

**8. What is method overriding?**

<details><summary>Answer</summary>

A child defines a method with the same name as the parent's, and its objects use the child's version.

</details>

**9. Does Python support method overloading?**

<details><summary>Answer</summary>

Not by argument types, as Java does. A second definition replaces the first. Use default arguments, or `functools.singledispatchmethod`.

</details>

**10. What is the difference between "is a" and "has a"?**

<details><summary>Answer</summary>

"Is a" suggests inheritance: an electric car is a car. "Has a" suggests composition: a car has an engine.

</details>

## Medium

**11. What is the difference between `__repr__` and `__str__`?**

<details><summary>Answer</summary>

`__repr__` is for developers and should be unambiguous. `__str__` is for users. `str()` falls back to `__repr__` if `__str__` is not defined.

</details>

**12. You define `__eq__` but not `__hash__`. What happens?**

<details><summary>Answer</summary>

Python sets `__hash__` to `None`, so objects cannot be dictionary keys or set members.

</details>

**13. What do `@classmethod` and `@staticmethod` do?**

<details><summary>Answer</summary>

A class method receives the class, and is useful for alternative constructors such as `Car.from_json`. A static method receives neither the object nor the class.

</details>

**14. Why use `@property` instead of getters and setters?**

<details><summary>Answer</summary>

Callers use plain attribute syntax, and you can add checks later without changing their code.

</details>

**15. A method returns its internal list. What is the risk, and the fix?**

<details><summary>Answer</summary>

The caller can change your object's state. Return a copy, such as a tuple, or offer methods for the allowed changes.

</details>

**16. `ABC` or `Protocol`?**

<details><summary>Answer</summary>

Use `ABC` when you own the classes, want shared code, or want missing methods to fail when an object is created. Use `Protocol` when any object with the right methods should fit, checked by a type checker.

</details>

**17. How does Python decide which method to call?**

<details><summary>Answer</summary>

It looks at the object first, where an instance attribute can hide a method, then follows the class's MRO. Special methods such as `__len__` are looked up on the type when called through `len()`. Data descriptors, such as properties, win over instance attributes.

</details>

**18. What does `super()` do with multiple inheritance?**

<details><summary>Answer</summary>

It calls the next class in the MRO, which may be a sibling and not the direct parent.

</details>

**19. What is the difference between aggregation and composition?**

<details><summary>Answer</summary>

Both are "has a". In composition the whole owns the part, and the part's life is tied to it. In aggregation the part can live on its own.

</details>

**20. What does `frozen=True` protect in a dataclass?**

<details><summary>Answer</summary>

It blocks normal assignment to fields. A list inside can still change, so use a tuple if the contents must be fixed too.

</details>

## Advanced

**21. A child raises an error for a method its parent supports. What is the problem?**

<details><summary>Answer</summary>

It breaks Liskov substitution: code written for the parent fails with that child. Split the interface so that the child does not promise what it cannot do.

</details>

**22. What is the diamond problem, and how does Python handle it?**

<details><summary>Answer</summary>

Two parents share a grandparent, so it is unclear which method comes first. Python builds one order with C3 linearization, and with cooperative `super()` each class runs once. If no consistent order exists, defining the class raises `TypeError`.

</details>

**23. Why is inheritance called tight coupling?**

<details><summary>Answer</summary>

A child depends on the parent's internals. If the parent's method starts calling another method that the child overrides, the child can break. This is the fragile base class problem.

</details>

**24. When would you still choose inheritance over composition?**

<details><summary>Answer</summary>

When "is a" holds for life, children satisfy the parent's full contract, and sharing the code is worth the coupling. Exception classes are a good example.

</details>

**25. How do you protect a rule that spans two fields, such as fuel and km driven?**

<details><summary>Answer</summary>

Change both in one method, check everything before changing anything, and expose no setters. With threads, hold one lock for the whole check and update.

</details>

**26. Two drivers' apps call `pay(100)` on a fuel card with a balance of 100, at the same time. Does the GIL prevent a problem?**

<details><summary>Answer</summary>

No. A thread can be switched out between the check and the update, so both may pass the check. Use a lock. Across servers, use a database transaction or an atomic update.

</details>

**27. What is a leaky abstraction? Give an example.**

<details><summary>Answer</summary>

One whose hidden details reach the caller, such as the booking code having to catch a bank library's own `TimeoutError`. Convert it into your own error type inside the payment class.

</details>

**28. What does `@runtime_checkable` do, and what is its limit?**

<details><summary>Answer</summary>

It lets `isinstance` work with a `Protocol`. It checks only that the members exist, not their signatures or types.

</details>

**29. When are `__slots__` useful, and what do they cost?**

<details><summary>Answer</summary>

With very many small objects, they save memory by avoiding a `__dict__` per object. You cannot add new attributes, and multiple inheritance with several non-empty `__slots__` parents fails. A child without `__slots__` gets a `__dict__` again.

</details>

**30. Car rental adds door delivery, full insurance and a hired driver, in any mix. How do you design it?**

<details><summary>Answer</summary>

Do not create a subclass per mix, because they multiply. Keep one `Rental` and compose its varying parts: a handover choice, an insurance choice and a driver choice. Choose the parts when the rental is booked.

</details>

[← All OOP topics](README.md)
