# Interview Practice: Singleton

Try each task in `code/` before opening the answer.

## 1. Make a logger that the whole app shares. Every class writes to the same list of messages.

<details><summary>Expected approach</summary>

Start with the simplest way: create one `Logger` in a module, and import it. Use a `__new__` singleton only if the interviewer asks for the class itself to allow one object.

```python
# log.py
logger = Logger()
```

</details>
<details><summary>Follow-up questions</summary>

- **How do you test a class that uses it?** Pass the logger in, and give the test its own logger.
- **Does Python already have this?** Yes. `logging.getLogger("rental")` returns the same logger each time for the same name.

</details>

## 2. Someone moved `self.tax_percent = 5` from `__new__` to `__init__`, and the tax keeps going back to 5. Why?

<details><summary>Expected approach</summary>

`__init__` runs on every `Settings()` call, even when `__new__` returns the old object. So each call resets the value. Set it once, in `__new__`.

</details>
<details><summary>Follow-up questions</summary>

- **Can you keep `__init__`?** Yes, with a flag that says the object is already set up. It is more code, and easy to get wrong.

</details>

## 3. Make the singleton safe for threads.

<details><summary>Expected approach</summary>

Two threads can both see that there is no object yet. Check again inside a lock, and store the object only after it is fully set up. The full answer is in [singleton_advanced.py](code/singleton_advanced.py).

</details>
<details><summary>Follow-up questions</summary>

- **Are the object's methods now safe as well?** No. The lock protects only the creation. Methods that change data need a lock too.
- **What about two servers?** Each process has its own object. Shared data belongs in a database or a cache such as Redis.

</details>

## 4. Your teammate wants a singleton for the database connection. What do you say?

<details><summary>Expected approach</summary>

Create one connection pool where the app starts, and pass it in. A single connection cannot safely serve many threads at once, and a hidden singleton makes tests use the real database.

</details>
<details><summary>Follow-up questions</summary>

- **When is a singleton fine?** For something that is truly one per process and has little state, such as settings that are read once.

</details>

[← Back to the lesson](README.md)
