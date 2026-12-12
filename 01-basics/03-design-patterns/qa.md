# Design Pattern Questions and Answers

30 questions on the 18 patterns. Answer aloud before opening each one.

[Basic](#basic) · [Medium](#medium) · [Advanced](#advanced)

## Basic

**1. What is a design pattern?**

<details><summary>Answer</summary>

A known answer to a design problem that comes up often. It is an idea with a name, and not code to copy.

</details>

**2. What are the three groups of patterns?**

<details><summary>Answer</summary>

- **Creational:** how objects are made.
- **Structural:** how objects fit together.
- **Behavioral:** how objects work together.

</details>

**3. What is a factory?**

<details><summary>Answer</summary>

One place that decides which class to create. The caller asks for what it needs, and does not name the class.

</details>

**4. When is a builder useful?**

<details><summary>Answer</summary>

When an object has many parts, many of them optional, and they must be checked together before the object is ready. In Python, a dataclass with keyword arguments is often enough.

</details>

**5. What does an adapter do?**

<details><summary>Answer</summary>

It makes a class fit the interface that your code expects. It translates names, units, results and errors.

</details>

**6. What is a facade?**

<details><summary>Answer</summary>

One simple method or class in front of several parts. The caller does not need to know the parts or their order.

</details>

**7. What is the strategy pattern?**

<details><summary>Answer</summary>

Each way of doing a job is its own class or function. The object holds one and calls it, so you can swap it.

</details>

**8. What is the observer pattern?**

<details><summary>Answer</summary>

Objects sign up for news. When something happens, the subject tells everyone on its list, without knowing what they do.

</details>

**9. What is the state pattern?**

<details><summary>Answer</summary>

Each state is its own class with the actions it allows. The object passes every action to its current state.

</details>

**10. How does Python support the iterator pattern?**

<details><summary>Answer</summary>

Write `__iter__`, usually with `yield`. Then `for`, `list()`, `sorted()` and `in` all work, and the storage stays hidden.

</details>

## Medium

**11. Why is the singleton pattern often criticised?**

<details><summary>Answer</summary>

It is a global object with another name. Any code can change it, tests affect each other, and a class does not show that it depends on it.

Create one object where the app starts, and pass it to the classes that need it.

</details>

**12. What is the difference between a factory and an abstract factory?**

<details><summary>Answer</summary>

A factory creates one kind of object. An abstract factory creates a set of objects that belong together, so you cannot mix parts from two sets by mistake.

</details>

**13. What is the difference between strategy and state?**

<details><summary>Answer</summary>

The structure is the same. With strategy, the caller chooses the way, and the strategies do not know each other. With state, the object moves from one state to the next by its own rules.

</details>

**14. What is the difference between a decorator and a proxy?**

<details><summary>Answer</summary>

Both wrap an object and keep its interface. A decorator adds behaviour, and you can stack several. A proxy controls access: when, who or how often.

</details>

**15. Is Python's `@decorator` the decorator pattern?**

<details><summary>Answer</summary>

It is the same idea for functions: it wraps a function and returns a new one. The pattern wraps objects, and the layers are chosen while the app runs. The `@` syntax is applied once, when the function is defined.

</details>

**16. What is the difference between template method and strategy?**

<details><summary>Answer</summary>

Template method uses inheritance: the parent fixes the steps, and a child fills some in. Strategy uses composition: the object receives the part that varies, and can swap it.

</details>

**17. When do you use a composite?**

<details><summary>Answer</summary>

When things form a tree, and one item and a group must answer the same question. Examples are folders, menus, and the branches of a company.

</details>

**18. How does the command pattern make undo possible?**

<details><summary>Answer</summary>

The action is an object. `do()` saves the old value before it changes anything, and `undo()` puts it back. A history keeps the finished commands.

</details>

**19. What must every chain of responsibility have?**

<details><summary>Answer</summary>

A clear end. If no handler takes the request, the chain must still give an answer or raise an error. A silent `None` hides the problem.

</details>

**20. What is the difference between a shallow and a deep copy, and why does it matter for a prototype?**

<details><summary>Answer</summary>

A shallow copy makes a new object, but it shares the lists and objects inside. A change in the copy can then change the original. `copy.deepcopy` also copies what is inside.

</details>

## Advanced

**21. Which patterns are often not needed as classes in Python? Why?**

<details><summary>Answer</summary>

- **Strategy, command, factory:** functions are objects, so you can pass a function.
- **Singleton:** a module is loaded once, and can hold one shared object.
- **Iterator:** `yield` does the work.
- **Builder:** keyword arguments and dataclasses cover most cases.

Use classes when there is data to keep, or more than one method.

</details>

**22. Two threads ask for a lazy singleton at the same moment. What can go wrong?**

<details><summary>Answer</summary>

Both see that no object exists, and both create one. Put the check and the creation under one lock, or create the object when the app starts.

</details>

**23. One observer raises an error. What should happen to the others?**

<details><summary>Answer</summary>

They should still get the news. Catch the error for each observer, continue, and then report all errors together. Do not hide them.

If observers are slow, or must not lose an event, put the events in a queue.

</details>

**24. Why can observers cause a memory leak?**

<details><summary>Answer</summary>

The subject's list keeps every observer alive, even after the rest of the app has finished with it. Sign off when you are done. A `weakref.WeakSet` is a safety net.

</details>

**25. Does the order of decorators matter?**

<details><summary>Answer</summary>

Yes. Each layer sees only the result of the layer inside it. A 10% discount on the outside also covers the extras, and on the inside it does not. If the order matters, build the layers in one function.

</details>

**26. When is a table better than state classes?**

<details><summary>Answer</summary>

When the states differ only in which moves are allowed. A dict from (state, action) to the next state is shorter and easy to test. Use classes when the states also do different work.

</details>

**27. You must run five commands, and all of them must work or none. How?**

<details><summary>Answer</summary>

Put them in one command that holds a list. If one fails, undo the finished ones in reverse order, and raise the error again.

An action that cannot be undone, such as an SMS, goes last. With one database, use a transaction.

</details>

**28. How do patterns relate to the SOLID principles?**

<details><summary>Answer</summary>

- **Strategy, decorator, observer:** open/closed. You add a class, and old code stays.
- **Adapter, bridge:** dependency inversion. Your code depends on its own interface.
- **Composite, decorator, proxy:** Liskov substitution. A wrapper or group must be safe to use in place of the plain object.
- **Facade, command:** single responsibility. The steps or the action have their own class.

</details>

**29. How do you know that a pattern is too much?**

<details><summary>Answer</summary>

There is only one version of the part that "varies", nobody can name the next one, and a reader must open many files to follow one step. Remove the layer. You can add it when a second case is real.

</details>

**30. Design a car rental booking. The price has several plans and extras. The booking moves through steps. Others must hear when the car comes back. Which patterns help?**

<details><summary>Answer</summary>

- **Strategy:** per day or per km.
- **Decorator,** or a simple list: GPS, child seat.
- **State:** booked, picked up, returned, cancelled.
- **Observer:** the website and the office screen hear that the car is free.
- **Adapter:** the payment library.
- **Facade:** one `book()` method for the website and the app.

Start with plain classes, and say which change each pattern prepares for. Naming six patterns without a reason is a weak answer.

</details>

[← All design patterns](README.md)
