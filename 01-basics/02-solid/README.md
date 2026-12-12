# SOLID Principles

Five principles that keep a design easy to change. The story is the same **car rental app** as in [OOP](../01-oop/README.md).

| # | Topic | Question it answers | In the app |
|---|---|---|---|
| 1 | [Single responsibility](01-single-responsibility/README.md) | How much should one class do? | `Rental`, `InvoicePrinter`, `InvoiceSender` |
| 2 | [Open/closed](02-open-closed/README.md) | How do I add a feature without editing old code? | `Discount` classes |
| 3 | [Liskov substitution](03-liskov-substitution/README.md) | When is a child class safe to use? | `FuelCar`, `ElectricCar` |
| 4 | [Interface segregation](04-interface-segregation/README.md) | How big should an interface be? | `RentsOut`, `Repairs` |
| 5 | [Dependency inversion](05-dependency-inversion/README.md) | How do I swap a part easily? | `RentalService`, `Sender` |

Test yourself: [questions and answers](qa.md)

[← Back to basics](../README.md)
