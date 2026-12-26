<p align="center"><img src="images/banner.svg" alt="Low Level Design Interview Prep" width="800"></p>

Learn low level design through short videos, everyday stories and Python code you can run. Each topic has notes, before/after code, tests and interview questions with answers.

**Videos:** all 33 Basics videos (OOP, SOLID, concurrency and design patterns) are ready: [watch the playlist on Bits & Vectors](https://www.youtube.com/playlist?list=PLU7a3bCCTKDU). Real-world designs come next; their outlines are below.

## Start here

1. New to OOP? Follow [Basics](01-basics/README.md) from the top.
2. Preparing for interviews? Read [how to answer an LLD problem](#how-to-answer-an-lld-problem), then pick a [real-world design](#real-world-designs).
3. For each topic: watch, read the notes, run the code, then try the questions before opening the answers.

## How this repo is organised

```text
01-basics/        OOP, SOLID, concurrency, design patterns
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

### SOLID principles

| # | Topic | Video | Notes | Questions |
|---|---|---|---|---|
| 1 | Single responsibility | [Watch](https://youtu.be/Ky2GS0LCuR8) | [Notes](01-basics/02-solid/01-single-responsibility/README.md) | [Practice](01-basics/02-solid/01-single-responsibility/interview.md) |
| 2 | Open/closed | [Watch](https://youtu.be/1UDcUfNDdQs) | [Notes](01-basics/02-solid/02-open-closed/README.md) | [Practice](01-basics/02-solid/02-open-closed/interview.md) |
| 3 | Liskov substitution | [Watch](https://youtu.be/S9PiiECaCBo) | [Notes](01-basics/02-solid/03-liskov-substitution/README.md) | [Practice](01-basics/02-solid/03-liskov-substitution/interview.md) |
| 4 | Interface segregation | [Watch](https://youtu.be/cOM208emGGc) | [Notes](01-basics/02-solid/04-interface-segregation/README.md) | [Practice](01-basics/02-solid/04-interface-segregation/interview.md) |
| 5 | Dependency inversion | [Watch](https://youtu.be/KYUy-3j2DuM) | [Notes](01-basics/02-solid/05-dependency-inversion/README.md) | [Practice](01-basics/02-solid/05-dependency-inversion/interview.md) |

Test yourself on all five: [questions and answers](01-basics/02-solid/qa.md).

### Concurrency

| # | Topic | Video | Notes | Questions |
|---|---|---|---|---|
| 1 | Race conditions and locks | [Watch](https://youtu.be/D1yp6gmws5M) | [Notes](01-basics/04-concurrency/01-race-conditions-and-locks/README.md) | [Practice](01-basics/04-concurrency/01-race-conditions-and-locks/interview.md) |
| 2 | Deadlocks and lock ordering | [Watch](https://youtu.be/1BQlQoiroTs) | [Notes](01-basics/04-concurrency/02-deadlocks-and-lock-ordering/README.md) | [Practice](01-basics/04-concurrency/02-deadlocks-and-lock-ordering/interview.md) |
| 3 | Producer-consumer and resource locking | [Watch](https://youtu.be/dX00O1qX4OQ) | [Notes](01-basics/04-concurrency/03-producer-consumer-and-resource-locking/README.md) | [Practice](01-basics/04-concurrency/03-producer-consumer-and-resource-locking/interview.md) |

Test yourself on all three: [questions and answers](01-basics/04-concurrency/qa.md).

### Design patterns

| # | Topic | Group | Video | Notes | Questions |
|---|---|---|---|---|---|
| 1 | Singleton | Creational | [Watch](https://youtu.be/KboaaaRSpkI) | [Notes](01-basics/03-design-patterns/01-singleton/README.md) | [Practice](01-basics/03-design-patterns/01-singleton/interview.md) |
| 2 | Factory | Creational | [Watch](https://youtu.be/ktWWq1GElN0) | [Notes](01-basics/03-design-patterns/02-factory/README.md) | [Practice](01-basics/03-design-patterns/02-factory/interview.md) |
| 3 | Abstract factory | Creational | [Watch](https://youtu.be/SUZz1i8jz2k) | [Notes](01-basics/03-design-patterns/03-abstract-factory/README.md) | [Practice](01-basics/03-design-patterns/03-abstract-factory/interview.md) |
| 4 | Builder | Creational | [Watch](https://youtu.be/9sP10nmstUw) | [Notes](01-basics/03-design-patterns/04-builder/README.md) | [Practice](01-basics/03-design-patterns/04-builder/interview.md) |
| 5 | Prototype | Creational | [Watch](https://youtu.be/iyjLTM4MzGg) | [Notes](01-basics/03-design-patterns/05-prototype/README.md) | [Practice](01-basics/03-design-patterns/05-prototype/interview.md) |
| 6 | Adapter | Structural | [Watch](https://youtu.be/62T_R2tor0M) | [Notes](01-basics/03-design-patterns/06-adapter/README.md) | [Practice](01-basics/03-design-patterns/06-adapter/interview.md) |
| 7 | Decorator | Structural | [Watch](https://youtu.be/7j4phm_PqB8) | [Notes](01-basics/03-design-patterns/07-decorator/README.md) | [Practice](01-basics/03-design-patterns/07-decorator/interview.md) |
| 8 | Facade | Structural | [Watch](https://youtu.be/Nu7wkKgq8og) | [Notes](01-basics/03-design-patterns/08-facade/README.md) | [Practice](01-basics/03-design-patterns/08-facade/interview.md) |
| 9 | Proxy | Structural | [Watch](https://youtu.be/s2iP4YPXDwM) | [Notes](01-basics/03-design-patterns/09-proxy/README.md) | [Practice](01-basics/03-design-patterns/09-proxy/interview.md) |
| 10 | Composite | Structural | [Watch](https://youtu.be/2LWupTZY_bE) | [Notes](01-basics/03-design-patterns/10-composite/README.md) | [Practice](01-basics/03-design-patterns/10-composite/interview.md) |
| 11 | Bridge | Structural | [Watch](https://youtu.be/4ocJhzdiUS0) | [Notes](01-basics/03-design-patterns/11-bridge/README.md) | [Practice](01-basics/03-design-patterns/11-bridge/interview.md) |
| 12 | Strategy | Behavioral | [Watch](https://youtu.be/oMntewoybRw) | [Notes](01-basics/03-design-patterns/12-strategy/README.md) | [Practice](01-basics/03-design-patterns/12-strategy/interview.md) |
| 13 | Observer | Behavioral | [Watch](https://youtu.be/r0Blnw8MNto) | [Notes](01-basics/03-design-patterns/13-observer/README.md) | [Practice](01-basics/03-design-patterns/13-observer/interview.md) |
| 14 | State | Behavioral | [Watch](https://youtu.be/EYFk9x3k21Q) | [Notes](01-basics/03-design-patterns/14-state/README.md) | [Practice](01-basics/03-design-patterns/14-state/interview.md) |
| 15 | Command | Behavioral | [Watch](https://youtu.be/I5lVzlnI0u0) | [Notes](01-basics/03-design-patterns/15-command/README.md) | [Practice](01-basics/03-design-patterns/15-command/interview.md) |
| 16 | Chain of responsibility | Behavioral | [Watch](https://youtu.be/l5b96WL8UDU) | [Notes](01-basics/03-design-patterns/16-chain-of-responsibility/README.md) | [Practice](01-basics/03-design-patterns/16-chain-of-responsibility/interview.md) |
| 17 | Template method | Behavioral | [Watch](https://youtu.be/DE2UZef8cBA) | [Notes](01-basics/03-design-patterns/17-template-method/README.md) | [Practice](01-basics/03-design-patterns/17-template-method/interview.md) |
| 18 | Iterator | Behavioral | [Watch](https://youtu.be/MzRQLky5HzI) | [Notes](01-basics/03-design-patterns/18-iterator/README.md) | [Practice](01-basics/03-design-patterns/18-iterator/interview.md) |

Not sure which pattern fits? See [the overview](01-basics/03-design-patterns/README.md). Test yourself on all 18: [questions and answers](01-basics/03-design-patterns/qa.md).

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
