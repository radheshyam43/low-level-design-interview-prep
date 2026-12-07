<p align="center"><img src="images/banner.svg" alt="Low Level Design Interview Prep" width="800"></p>

Learn low level design through short videos, everyday stories and Python code you can run. Each topic has notes, before/after code, tests and interview questions with answers.

**Videos:** [Watch the OOP playlist on Bits & Vectors](https://www.youtube.com/playlist?list=PLU7a3bCCTKDU).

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
├── interview.md              practice questions
├── code/                     before_*.py, after_*.py, *_advanced.py
└── tests/                    tests for the code

Each basics module also gets a qa.md with 10 basic, 10 medium and 10 advanced questions.
```

## Basics

### Object-oriented programming

| # | Topic | Video | Notes | Questions |
|---|---|---|---|---|
| 1 | Class and object | [Watch](https://youtu.be/ZkvhnQMQzeI) | [Notes](01-basics/01-oop/01-class-and-object/README.md) | [Practice](01-basics/01-oop/01-class-and-object/interview.md) |
| 2 | Encapsulation | [Watch](https://youtu.be/nwxQtgUPL_Q) | [Notes](01-basics/01-oop/02-encapsulation/README.md) | [Practice](01-basics/01-oop/02-encapsulation/interview.md) |
| 3 | Abstraction | [Watch](https://youtu.be/Me70nB7QUnI) | [Notes](01-basics/01-oop/03-abstraction/README.md) | [Practice](01-basics/01-oop/03-abstraction/interview.md) |
| 4 | Inheritance | [Watch](https://youtu.be/1GWh55IP0wU) | [Notes](01-basics/01-oop/04-inheritance/README.md) | [Practice](01-basics/01-oop/04-inheritance/interview.md) |
| 5 | Polymorphism | [Watch](https://youtu.be/pPV3Z1trOiQ) | [Notes](01-basics/01-oop/05-polymorphism/README.md) | [Practice](01-basics/01-oop/05-polymorphism/interview.md) |
| 6 | Composition and UML | [Watch](https://youtu.be/X_52sqV2W-4) | [Notes](01-basics/01-oop/06-composition-and-uml/README.md) | [Practice](01-basics/01-oop/06-composition-and-uml/interview.md) |
| 7 | Python for LLD | [Watch](https://youtu.be/U8qOc5vPYs8) | [Notes](01-basics/01-oop/07-python-for-lld/README.md) | [Practice](01-basics/01-oop/07-python-for-lld/interview.md) |

Test yourself on all seven: [questions and answers](01-basics/01-oop/qa.md).

### Coming next

| Section | Topics |
|---|---|
| [SOLID](01-basics/02-solid/README.md) | One short video per principle |
| [Design patterns](01-basics/03-design-patterns/README.md) | Creational, structural, behavioral |
| [Concurrency](01-basics/04-concurrency/README.md) | Race conditions, locks, producer-consumer |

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
