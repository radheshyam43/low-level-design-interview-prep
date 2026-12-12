# Concurrency Questions and Answers

30 questions on the three concurrency topics. Answer aloud before opening each one.

[Basic](#basic) · [Medium](#medium) · [Advanced](#advanced)

## Basic

**1. What is a thread?**

<details><summary>Answer</summary>

A separate line of work inside one program. All threads of a program share the same memory, so they see the same objects.

</details>

**2. What is the difference between a thread and a process?**

<details><summary>Answer</summary>

Threads share memory, and are cheap to start. Processes have their own memory. They are safer from each other, but passing data between them costs more.

</details>

**3. What is the difference between concurrency and parallelism?**

<details><summary>Answer</summary>

Concurrency: several jobs are in progress, and may take turns. Parallelism: several jobs run at the same instant, on different processor cores.

</details>

**4. What is a race condition?**

<details><summary>Answer</summary>

The result depends on which thread is faster. It needs shared data that changes, such as a car that two customers book at once.

</details>

**5. What is a critical section?**

<details><summary>Answer</summary>

The part of the code that only one thread may run at a time, because it uses shared data. Keep it short.

</details>

**6. What does a lock do?**

<details><summary>Answer</summary>

It lets one thread in. The others wait until it is open again. In Python, use `with lock:`, which also opens it after an error.

</details>

**7. What is a deadlock?**

<details><summary>Answer</summary>

Two or more threads wait for each other in a circle, and none can go on.

</details>

**8. What is the simplest way to avoid a deadlock?**

<details><summary>Answer</summary>

Hold only one lock at a time. If you need several, always take them in the same order.

</details>

**9. What is the producer-consumer pattern?**

<details><summary>Answer</summary>

Producers put work in a queue, and consumers take it out. The two sides do not know each other, and can work at different speeds.

</details>

**10. What does `join()` do on a thread?**

<details><summary>Answer</summary>

It waits until the thread has finished. Without it, the main code may read results that are not ready.

</details>

## Medium

**11. Python has the GIL. Why do you still need locks?**

<details><summary>Answer</summary>

The GIL lets one thread at a time run Python code, but it may switch between two steps. `total += 1` reads, adds and writes, so an update can be lost. Some newer Python builds have no GIL at all.

</details>

**12. What is the difference between `Lock` and `RLock`?**

<details><summary>Answer</summary>

The thread that holds an `RLock` can take it again. With a `Lock`, it would wait for itself forever. Often a private method that expects the lock is clearer than an `RLock`.

</details>

**13. What is the difference between a lock and a semaphore?**

<details><summary>Answer</summary>

A lock lets one thread in. A semaphore lets in a fixed number, such as two cars in two washing bays. A semaphore with more than one place does not protect shared data.

</details>

**14. Why should slow work stay outside a lock?**

<details><summary>Answer</summary>

Everyone else waits for it. Mark the data inside the lock, do the slow work without it, and then lock again to save the result.

</details>

**15. Why is `if not queue.empty(): item = queue.get()` wrong?**

<details><summary>Answer</summary>

Another thread can take the last item between the two calls. Then `get()` waits forever. Use `get_nowait()` and catch `Empty`, or use `get()` with a timeout.

</details>

**16. How do you stop worker threads?**

<details><summary>Answer</summary>

Put one stop value, such as `None`, in the queue for each worker. Each worker ends when it gets one. Then `join()` the threads. From Python 3.13, `Queue.shutdown()` also does this.

</details>

**17. What is backpressure?**

<details><summary>Answer</summary>

The queue has a limit, so a fast producer notices that the workers are busy. It waits, or it refuses new work. Without a limit, the queue grows until the memory is full.

</details>

**18. When do you use threads, processes or asyncio?**

<details><summary>Answer</summary>

- **Threads:** waiting for networks or files, with normal libraries.
- **asyncio:** thousands of connections that mostly wait, with async libraries.
- **Processes:** heavy calculation, because each process has its own GIL.

</details>

**19. What does `Condition.wait()` do with the lock?**

<details><summary>Answer</summary>

It opens the lock, sleeps, and takes the lock again before it returns. After waking up, test the condition again, because another thread may have been faster.

</details>

**20. What are the four conditions for a deadlock?**

<details><summary>Answer</summary>

1. Only one thread can hold a lock.
2. A thread holds one lock, and waits for another.
3. Nobody can take a lock away.
4. The waiting makes a circle.

A deadlock needs all four, so removing one is enough.

</details>

## Advanced

**21. Your app runs on three servers. Why is `threading.Lock` not enough, and what do you use?**

<details><summary>Answer</summary>

The lock exists only inside one process. Let the database check and change in one step:

```sql
UPDATE car SET booked_by = 'Asha'
WHERE id = 7 AND booked_by IS NULL
```

If no row changed, someone else was first.

</details>

**22. What is the difference between optimistic and pessimistic locking?**

<details><summary>Answer</summary>

- **Pessimistic:** lock first, so that others wait. It is better when conflicts are common.
- **Optimistic:** do not wait. Save only if the version is still the one you read, and try again if not. It is better when conflicts are rare.

</details>

**23. Design a five-minute hold on a movie seat.**

<details><summary>Answer</summary>

Store the customer and the end time for each seat. A short lock, or one database update, protects the change. A hold that is too old does not count. Confirming works only for the holder, and only in time.

Do not keep a real lock for five minutes. If the customer leaves, it stays closed.

</details>

**24. How do you test a race condition so that the test always fails on the bad code?**

<details><summary>Answer</summary>

Control the order. Use a `Barrier` or an `Event` to stop the threads at the dangerous point, so both have finished the check before either one continues. Repeating a test many times only makes a failure likely.

</details>

**25. The app hangs, and the processor is idle. What do you do?**

<details><summary>Answer</summary>

Suspect a deadlock. Print the stack of every thread with `faulthandler` or `py-spy`, and look at which lock each one waits for. Then fix the order of the locks, and add a check that finds a wrong order early.

</details>

**26. What is a livelock, and how do you avoid it?**

<details><summary>Answer</summary>

The threads are busy, but nothing gets done, because they keep giving way to each other. Wait a random time before each new try, and limit the number of tries.

</details>

**27. One lock for the whole fleet, or one lock for each car?**

<details><summary>Answer</summary>

One lock is simple, and cannot deadlock with itself if it is taken once. Start there, if the locked part is short. One lock per car lets different cars be booked at the same time, but any work with two cars then needs a lock order. Measure before you change it.

</details>

**28. A payment request times out. Is it safe to send it again?**

<details><summary>Answer</summary>

Only if the payment company can see that it is the same request. Send a unique key with it. The first request may have worked, and only the answer was lost. An operation that can be repeated without a second effect is called idempotent.

</details>

**29. How can you share data without locks?**

<details><summary>Answer</summary>

- Do not share: give each thread its own data, and join the results at the end.
- Share only data that never changes, such as frozen dataclasses.
- Pass messages through a queue, so one thread at a time owns an item.

</details>

**30. Two users book the last car through your app, which runs on many servers. The payment is slow. Describe the whole flow.**

<details><summary>Answer</summary>

1. One database update holds the car for five minutes, only if it is free. The second user is told at once that it is gone.
2. Take the payment without any lock, and send a unique key.
3. If it worked, confirm the booking, only if the hold is still valid.
4. If it failed, free the car.
5. If the hold ended during the payment, and the car is gone, return the money.

Put the confirmation message in a queue, so that a slow message service does not delay the booking.

</details>

[← All concurrency topics](README.md)
