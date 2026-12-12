# Design Patterns

Eighteen common answers to design problems. The story is the same **car rental app** as in [OOP](../01-oop/README.md) and [SOLID](../02-solid/README.md).

A pattern is a name for an idea, not a rule. Start with simple code, and use a pattern when you feel the problem it solves. Every topic has a "When not to use it" part.

## Creational: how objects are made

| # | Pattern | Question it answers |
|---|---|---|
| 1 | [Singleton](01-singleton/README.md) | How do I share one object in the whole app? |
| 2 | [Factory](02-factory/README.md) | Who decides which class to create? |
| 3 | [Abstract factory](03-abstract-factory/README.md) | How do I create a matching set of objects? |
| 4 | [Builder](04-builder/README.md) | How do I create an object with many optional parts? |
| 5 | [Prototype](05-prototype/README.md) | How do I make a new object from a ready one? |

## Structural: how objects fit together

| # | Pattern | Question it answers |
|---|---|---|
| 6 | [Adapter](06-adapter/README.md) | How do I use a library that does not fit my code? |
| 7 | [Decorator](07-decorator/README.md) | How do I add extras without a class for every mix? |
| 8 | [Facade](08-facade/README.md) | How do I hide many steps behind one method? |
| 9 | [Proxy](09-proxy/README.md) | How do I control access to an object? |
| 10 | [Composite](10-composite/README.md) | How do I treat one item and a group in the same way? |
| 11 | [Bridge](11-bridge/README.md) | What if two things vary on their own? |

## Behavioral: how objects work together

| # | Pattern | Question it answers |
|---|---|---|
| 12 | [Strategy](12-strategy/README.md) | How do I swap one rule for another? |
| 13 | [Observer](13-observer/README.md) | How do I tell many objects that something happened? |
| 14 | [State](14-state/README.md) | What if the allowed actions depend on the status? |
| 15 | [Command](15-command/README.md) | How do I undo, queue or log an action? |
| 16 | [Chain of responsibility](16-chain-of-responsibility/README.md) | How do I pass a request along until someone handles it? |
| 17 | [Template method](17-template-method/README.md) | How do I fix the steps, but let one step differ? |
| 18 | [Iterator](18-iterator/README.md) | How do I loop without showing the storage? |

## Where to start

Short on time? Learn these seven first: factory, builder, adapter, decorator, strategy, observer and state. Several of them return in the [real-world designs](../../README.md#real-world-designs).

## Patterns that look alike

| Pair | How to tell them apart |
|---|---|
| Strategy and state | With strategy, the caller chooses. With state, the object moves on by its own rules. |
| Strategy and template method | Strategy receives the part that varies. Template method lets a child class fill it in. |
| Decorator and proxy | A decorator adds behaviour. A proxy controls access. |
| Adapter and facade | An adapter fits an interface that already exists. A facade offers a new, simpler one. |
| Bridge and strategy | With bridge, two sides vary. With strategy, one does. |
| Factory and abstract factory | A factory creates one object. An abstract factory creates a matching set. |
| Observer and chain of responsibility | An observer tells everyone. A chain usually stops at the first one that handles the request. |

## Not covered here

The book *Design Patterns* has 23 patterns. These five are asked less often:

- **Flyweight:** share the parts that are equal, to save memory.
- **Mediator:** objects talk through one middle object, and not to each other.
- **Memento:** save an object's state, so that it can be restored later.
- **Visitor:** add a new operation to a set of classes without changing them.
- **Interpreter:** read and run a small language.

Test yourself: [questions and answers](qa.md)

[← Back to basics](../README.md)
