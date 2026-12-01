<p align="center"><img src="images/banner.svg" alt="Low Level Design Interview Prep" width="800"></p>

Learn low level design through short videos, everyday stories and Python code you can run. Each topic has notes, before/after code, tests and interview questions with answers.

**Videos:** coming soon.

## Start here

1. New to OOP? Follow [Basics](01-basics/README.md) from the top.
2. Preparing for interviews? Read [how to answer an LLD problem](#how-to-answer-an-lld-problem), then pick a [real-world design](#real-world-designs).
3. For each topic: watch, read the notes, run the code, then try the questions before opening the answers.

## How this repo is organised

```text
01-basics/        OOP, SOLID, design patterns, concurrency
02-real-world/    complete designs: parking lot, movie booking, ...

Each topic folder:
├── README.md                 story, diagram, explanation, how to run
├── interview-questions.md    questions with answers
└── code/                     before, after and tests
```

## Basics

### Object-oriented programming

| # | Topic | Video | Notes | Questions |
|---|---|---|---|---|
| 1 | Class and object | Soon | [Notes](01-basics/01-oop/01-class-and-object/README.md) | [Practice](01-basics/01-oop/01-class-and-object/interview-questions.md) |
| 2 | Encapsulation | Soon | [Notes](01-basics/01-oop/02-encapsulation/README.md) | [Practice](01-basics/01-oop/02-encapsulation/interview-questions.md) |
| 3 | Abstraction | Soon | [Notes](01-basics/01-oop/03-abstraction/README.md) | [Practice](01-basics/01-oop/03-abstraction/interview-questions.md) |
| 4 | Inheritance | Soon | [Notes](01-basics/01-oop/04-inheritance/README.md) | [Practice](01-basics/01-oop/04-inheritance/interview-questions.md) |

Planned: polymorphism, composition, class relationships (UML).

### Coming next

| Section | Topics |
|---|---|
| SOLID | One short video per principle |
| Design patterns | Creational, structural, behavioral |
| Concurrency | Race conditions, locks, producer-consumer |

## Real-world designs

| Level | Planned problem | Main ideas |
|---|---|---|
| Easy | Parking lot | Strategy, Factory |
| Easy | Vending machine | State |
| Easy | Tic-tac-toe | Clean class modelling |
| Easy | Logger | Strategy, Singleton |
| Medium | LRU cache | Data structures, locks |
| Medium | Rate limiter | Strategy, locks |
| Medium | Splitwise | Strategy, balance modelling |
| Medium | Elevator | State, scheduling |
| Medium | Library | Class modelling, search |
| Hard | Movie booking | Seat locking |
| Hard | Ride sharing | Strategy, Observer, State |
| Hard | Food delivery | State, Observer |
| Hard | Chess | Polymorphism, move rules |

## How to answer an LLD problem

1. **Clarify** the requirements, and say what is out of scope.
2. **List the entities**: usually the nouns in the requirements.
3. **Draw the relationships**: "is a" or "has a".
4. **Define the behaviour**: the main methods of each class.
5. **Write the core flow** first, then the details.
6. **Check concurrency**: what if two users do this at the same moment?
7. **Test the design** with a new requirement. How many classes must change?

## References

**Docs and articles**
- [Python tutorial: classes](https://docs.python.org/3/tutorial/classes.html)
- [Refactoring.Guru: design patterns](https://refactoring.guru/design-patterns)
- [Mermaid: class diagrams](https://mermaid.js.org/syntax/classDiagram.html)

**Books**
- *Head First Design Patterns*, by Eric Freeman and Elisabeth Robson
- *Design Patterns*, by Gamma, Helm, Johnson and Vlissides
- *Clean Code*, by Robert C. Martin

## Contributing

Found a mistake, or have a question? Open an issue. For a code change, please add or update a test.

## License

[MIT](LICENSE)
