# SOLID Questions and Answers

30 questions on the five SOLID topics. Answer aloud before opening each one.

[Basic](#basic) · [Medium](#medium) · [Advanced](#advanced)

## Basic

**1. What does SOLID stand for?**

<details><summary>Answer</summary>

Single responsibility, open/closed, Liskov substitution, interface segregation and dependency inversion. They are five principles that keep a design easy to change.

</details>

**2. What is single responsibility?**

<details><summary>Answer</summary>

A class should have one reason to change. A good test is to ask who would request each change. Two different people usually mean two responsibilities.

</details>

**3. Does single responsibility mean one method per class?**

<details><summary>Answer</summary>

No. A class can have many methods if they all change for the same reason.

</details>

**4. What is open/closed?**

<details><summary>Answer</summary>

Open for extension, closed for modification. You add a feature by adding code, not by editing code that already works.

</details>

**5. What is Liskov substitution?**

<details><summary>Answer</summary>

Code that works with the parent must also work with every child, without surprises.

</details>

**6. What is interface segregation?**

<details><summary>Answer</summary>

Do not make code depend on methods it does not use. Prefer several small interfaces to one big one.

</details>

**7. What is dependency inversion?**

<details><summary>Answer</summary>

Important code should depend on an interface, not on a detail such as SMS or a database. The detail must fit the interface.

</details>

**8. What is dependency injection?**

<details><summary>Answer</summary>

An object receives the objects it needs, usually in its constructor, and does not create them itself.

</details>

**9. What is a sign that a class has too many responsibilities?**

<details><summary>Answer</summary>

Its description needs the word "and", it is edited for unrelated reasons, or a test for one part needs the setup of another part.

</details>

**10. Are the SOLID principles strict rules?**

<details><summary>Answer</summary>

No. They are guides. Each split adds classes to read, so use them where change is real or likely.

</details>

## Medium

**11. How do polymorphism and open/closed work together?**

<details><summary>Answer</summary>

Polymorphism is the usual tool. `PriceCalculator` calls `discount.amount(rent)`, and each discount class answers in its own way. A new class needs no change in the calculator.

</details>

**12. What is the difference between Liskov substitution and interface segregation?**

<details><summary>Answer</summary>

Liskov is about a child that breaks a promise. Interface segregation is about a promise that is too big. A big interface often forces a child to break it.

</details>

**13. What is the difference between dependency inversion and dependency injection?**

<details><summary>Answer</summary>

Inversion is the goal: depend on an interface. Injection is a way to reach it: pass the object in. You can inject a concrete class and still be tied to it.

</details>

**14. A child method raises `NotImplementedError`. Which principles are in trouble?**

<details><summary>Answer</summary>

Liskov, because callers of the parent do not expect it. Often interface segregation too, because the interface asked for something this class cannot do.

</details>

**15. How does dependency inversion make testing easier?**

<details><summary>Answer</summary>

The test passes in a small fake, such as a sender that only remembers messages. No real SMS service or database is needed.

</details>

**16. Someone replaces an `if` chain with `isinstance` checks. Is the code open/closed now?**

<details><summary>Answer</summary>

No. Each new type still means editing the chain. Move the behaviour into the classes, and call one method.

</details>

**17. How do you apply interface segregation in Python?**

<details><summary>Answer</summary>

Write small `Protocol` classes, each with the methods that one caller needs. Classes fit them without inheriting. Use an `ABC` when Python itself should stop a class with missing methods.

</details>

**18. A class coordinates a repository, a printer and a sender. Does it break single responsibility?**

<details><summary>Answer</summary>

Not if it only runs the steps in order. That is its one reason to change. It breaks the principle when it starts to calculate prices or format text.

</details>

**19. What are the input and output rules for a safe child?**

<details><summary>Answer</summary>

It must accept at least what the parent accepts, and return at least what the parent promises. It must also not raise errors that callers do not expect.

</details>

**20. Where should the real classes be chosen?**

<details><summary>Answer</summary>

In one place, where the app starts. It is often called the composition root. The rest of the code receives what it needs.

</details>

## Advanced

**21. Why is a `Square` that inherits from a changeable `Rectangle` a problem?**

<details><summary>Answer</summary>

A rectangle lets you change one side and keep the other. A square cannot. Code that sets 3 and 5 expects an area of 15 and gets 25. Make the shapes unchangeable, or keep them separate.

</details>

**22. A child overrides nothing and only adds `reset()` to an odometer. Can it still break Liskov?**

<details><summary>Answer</summary>

Yes. The parent promised that the km never go down. Code that relies on this, such as a service plan, now fails. Added methods must also keep the parent's rules.

</details>

**23. Can a class be closed to every change?**

<details><summary>Answer</summary>

No. You choose which changes to make easy, and each choice has a cost. Wait for a second or third real case, because it shows what varies.

</details>

**24. A factory dict must be edited for every new discount. Does that break open/closed?**

<details><summary>Answer</summary>

In a strict sense, yes, for that one dict. This is acceptable: one line in one place, while the pricing code stays closed. A registry can avoid even that, but the file must still be imported.

</details>

**25. How can two methods that look the same still be two responsibilities?**

<details><summary>Answer</summary>

When they change for different reasons. Billing counts a started day as a full day, and the workshop counts real hours. Sharing one helper means a billing change breaks the service plan.

</details>

**26. Who should own the interface in dependency inversion, and why?**

<details><summary>Answer</summary>

The code that uses it. It then lists only what that code needs, in its own words. An outside library is fitted to it with an adapter.

</details>

**27. How do you test that every child keeps the parent's promise?**

<details><summary>Answer</summary>

Write the promise as one test, and run it on every child with `pytest.mark.parametrize`. A new child is one more entry in the list.

</details>

**28. Can a type checker find all Liskov problems?**

<details><summary>Answer</summary>

No. It finds wrong types, such as returning `None` where a list was promised. It cannot find wrong behaviour, such as a square that changes both sides. Tests find those.

</details>

**29. How can SOLID be overused?**

<details><summary>Answer</summary>

An interface for every class, one-method classes that always change together, and ten files for a simple feature. If a split does not make a real change or a test easier, do not make it.

</details>

**30. Design the booking step of a car rental app. It sets the price with discounts, saves the booking and tells the customer. Where does each principle help?**

<details><summary>Answer</summary>

- **Single responsibility:** pricing, storage and messages are separate classes. A small service runs the steps.
- **Open/closed:** each discount is its own class.
- **Liskov:** every discount returns an amount from 0 to the rent, so any of them is safe to use.
- **Interface segregation:** the price page receives only the read side of the fleet.
- **Dependency inversion:** the service receives a repository and a sender, so tests use fakes.

</details>

[← All SOLID topics](README.md)
