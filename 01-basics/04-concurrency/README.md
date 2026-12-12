# Concurrency

What happens when two people use the app at the same moment? The story is the same **car rental app** as in [OOP](../01-oop/README.md).

| # | Topic | Question it answers |
|---|---|---|
| 1 | [Race conditions and locks](01-race-conditions-and-locks/README.md) | What if two customers book the same car at once? |
| 2 | [Deadlocks and lock ordering](02-deadlocks-and-lock-ordering/README.md) | Why does the app hang without an error? |
| 3 | [Producer-consumer and resource locking](03-producer-consumer-and-resource-locking/README.md) | How do I share work, and hold a car for five minutes? |

## Before you start

- A **thread** is a separate line of work inside one program. All threads share the same objects.
- **`start()`** begins a thread. **`join()`** waits until it has finished.
- **Concurrency** means that several jobs are in progress. **Parallelism** means that they run at the same instant.
- In normal Python, the **GIL** lets one thread at a time run Python code. It can switch between two threads at almost any point, so you still need locks.

## Which tool?

| You want to | Use |
|---|---|
| Protect shared data | `Lock` |
| Let at most *n* threads in | `BoundedSemaphore` |
| Pass work to other threads | `Queue` |
| Wait until something is true | `Condition` |
| Run many jobs that wait for a network or a file | `ThreadPoolExecutor`, or `asyncio` |
| Run heavy calculations | `ProcessPoolExecutor` |
| Agree between several servers | The database |

Test yourself: [questions and answers](qa.md)

[← Back to basics](../README.md)
