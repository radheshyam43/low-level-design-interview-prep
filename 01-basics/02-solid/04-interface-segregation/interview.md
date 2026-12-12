# Interview Practice: Interface Segregation

Try each task in `code/` before opening the answer.

## 1. Split this interface. A petrol car cannot charge, and a basic car has no GPS.

```python
class Vehicle(ABC):
    @abstractmethod
    def drive(self, km: int) -> None: ...
    @abstractmethod
    def charge(self, hours: int) -> None: ...
    @abstractmethod
    def location(self) -> str: ...
```

<details><summary>Expected approach</summary>

Make one interface per ability: `Drivable`, `Chargeable` and `Trackable`. Each car has the methods it can support, and each caller asks for one ability.

```python
def charge_overnight(cars: list[Chargeable]) -> None:
    for car in cars:
        car.charge(8)
```

</details>
<details><summary>Follow-up questions</summary>

- **What does `charge_overnight` gain?** It cannot receive a petrol car without a warning from the type checker.
- **`Protocol` or `ABC`?** `Protocol` if classes should fit without inheriting. `ABC` if you want Python itself to stop a class with missing methods.

</details>

## 2. The website shows the fleet. The admin page also adds cars. Both receive the same `Fleet`. Improve it.

<details><summary>Expected approach</summary>

Keep one `Fleet` class with two interfaces: `FleetReader` for the website, and `FleetWriter` for the admin page. The full answer is in [interface_segregation_advanced.py](code/interface_segregation_advanced.py).

</details>
<details><summary>Follow-up questions</summary>

- **Can the website still call `add()`?** When the code runs, yes, because it holds the same object. A type checker reports it. For real protection, pass a read-only object.
- **What if some code needs both?** Join them: `class FleetStore(FleetReader, FleetWriter, Protocol)`.

</details>

## 3. `trip_cost(maps)` uses one method of a library class with fifty methods. Testing it is hard. What do you do?

<details><summary>Expected approach</summary>

Write a small `Protocol` with that one method, and use it as the parameter type. The library class already fits. In a test, pass a small class with the same method.

```python
class MeasuresDistance(Protocol):
    def distance_km(self, start: str, end: str) -> int: ...
```

</details>
<details><summary>Follow-up questions</summary>

- **What if the library's method has a different name?** Write an adapter: a small class of your own that calls the library's method.
- **Which other principle does this help?** Dependency inversion. Your code now depends on an interface that you own.

</details>

## 4. A teammate splits `Gate` into `Opens` and `Closes`. Do you agree?

<details><summary>Expected approach</summary>

No, if every caller that opens a gate also closes it, and every gate can do both. The split adds names and removes nothing. Split when some caller or some class needs only one of them.

</details>
<details><summary>Follow-up questions</summary>

- **How do you find a good split?** Look at the callers. Methods that are always used together stay together.

</details>

[← Back to the lesson](README.md)
