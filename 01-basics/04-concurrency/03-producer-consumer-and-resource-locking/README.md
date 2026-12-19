# Producer-Consumer and Resource Locking

**Video:** [Producer-Consumer in Python](https://youtu.be/dX00O1qX4OQ) ([playlist](https://www.youtube.com/playlist?list=PLU7a3bCCTKDU))

**Story:** cars come back all day, and two workers wash them. The list of dirty cars is on a board. Both workers read the first line, "Corolla", and both wash the Corolla. Then each one crosses out a line. The Defender is crossed out too, but nobody washed it.

```mermaid
flowchart LR
    D["Front desk<br>(producer)"] -->|put| Q[("Queue of<br>dirty cars")]
    Q -->|get| A["Worker 1<br>(consumer)"]
    Q -->|get| B["Worker 2<br>(consumer)"]
```

## The problem

In [before_producer_consumer_and_resource_locking.py](code/before_producer_consumer_and_resource_locking.py), the workers share a plain list. They look at the first car, wash it, and remove a line later. Between these steps, the other worker looks at the same car.

## The idea and code

**Put a queue between those who make work and those who do it.** `queue.Queue` gives each item to exactly one worker, and has the lock inside.

```python
def worker(dirty: Queue[str | None], clean: Queue[str]) -> None:
    while True:
        car = dirty.get()  # waits until there is a car
        if car is None:
            return
        wash(car)
        clean.put(car)
```

- **The producer** calls `put()` and goes on. It does not know the workers.
- **The consumers** call `get()`. It removes the car in one step, so nobody else sees it.
- **An empty queue is fine.** `get()` waits, and uses no processor time.
- **`None` means "go home".** Put one for each worker, because each worker takes one.

Python 3.13 added `Queue.shutdown()`, which can replace the `None` values.

## Run it

From this folder, with Python 3.11 or newer (tests need `pytest`):

```bash
python code/after_producer_consumer_and_resource_locking.py
python -m pytest tests
```

Full code: [after_producer_consumer_and_resource_locking.py](code/after_producer_consumer_and_resource_locking.py) · Practice: [interview practice](interview.md) · [Concurrency questions and answers](../qa.md)

## When not to use it

If the caller needs the result at once, call the function directly. If the work must survive a restart or run on other servers, use a message system such as RabbitMQ.

## Common mistakes

- Asking `queue.empty()` first, and then calling `get()`. Another worker can be faster between the two.
- Putting one `None` for two workers. The second worker waits forever.
- Using a queue without a limit. If the workers are slow, it grows until the memory is full.
- Letting one error end a worker. The other cars then wait for a worker who is gone.

## Summary

1. Producers put, consumers get, and the queue does the locking.
2. Each item goes to one consumer.
3. Plan how the workers stop.

## Go deeper

Not in the basic video. Try the [interview practice](interview.md) first, because this file includes answers to some of its tasks.

[producer_consumer_and_resource_locking_advanced.py](code/producer_consumer_and_resource_locking_advanced.py) covers:

1. **A queue with a limit** (slow down, or say no)
2. **A worker must survive errors** (one bad car must not stop the others)
3. **Inside a queue** (a condition: wait until something is true)
4. **Hold a resource for a while** (the idea behind seat booking)
5. **A pool of resources** (borrow one, and give it back)
6. **The ready-made version** (ThreadPoolExecutor)

## References

- [`queue`](https://docs.python.org/3/library/queue.html)
- [`threading`: condition objects](https://docs.python.org/3/library/threading.html#condition-objects)
- [`concurrent.futures`](https://docs.python.org/3/library/concurrent.futures.html)

---

[← Deadlocks and Lock Ordering](../02-deadlocks-and-lock-ordering/README.md) · [All concurrency topics](../README.md)
