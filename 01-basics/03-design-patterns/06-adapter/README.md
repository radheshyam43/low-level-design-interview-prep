# Adapter

**Video:** [Adapter in Python](https://youtu.be/62T_R2tor0M) ([playlist](https://www.youtube.com/playlist?list=PLU7a3bCCTKDU))

**Story:** Asha's desk works in rupees. The new payment company works in paise: 100 paise make one rupee. The desk sends "1500", the company reads 1500 paise, and the customer pays 15 rupees for a 1500 rupee rental. Nobody sees an error.

```mermaid
classDiagram
    class Payment {
        <<protocol>>
        +pay(rupees) str
    }
    class QuickPayAdapter {
        -_quickpay
        +pay(rupees) str
    }
    class QuickPay {
        +make_payment(paise) dict
    }
    checkout ..> Payment
    Payment <|.. QuickPayAdapter
    QuickPayAdapter --> QuickPay
```

## The problem

In [before_adapter.py](code/before_adapter.py), `checkout()` calls the library directly. The library expects paise and gets rupees, so it charges 100 times too little.

## The idea and code

**Put a small class between two sides that do not fit.** It looks like what your code expects, and calls what the library offers.

```python
class QuickPayAdapter:
    def __init__(self, quickpay: QuickPay) -> None:
        self._quickpay = quickpay

    def pay(self, rupees: int) -> str:
        result = self._quickpay.make_payment(rupees * 100)
        return result["ref"]
```

- **`Payment`** is the interface that your code wants: rupees in, a reference out.
- **`QuickPay`** is the library. You cannot change it.
- **`QuickPayAdapter`** translates the method name, the unit and the result.
- If you change the payment company, you write a new adapter. `checkout()` stays the same.

## Run it

From this folder, with Python 3.11 or newer (tests need `pytest`):

```bash
python code/after_adapter.py
python -m pytest tests
```

Full code: [after_adapter.py](code/after_adapter.py) · Practice: [interview practice](interview.md) · [Design pattern questions and answers](../qa.md)

## When not to use it

If you own both sides, change one of them. An adapter is for code you cannot change, such as a library or an old system.

## Common mistakes

- Adding business rules, such as discounts, to the adapter. It only translates.
- Letting the library's types or errors leak out to the rest of the app.
- Shaping your own interface like the library. Then the next library will not fit.

## Summary

1. Your code asks for the interface it wants.
2. The adapter translates to the library.
3. Only the adapter knows the library.

## Go deeper

Not in the basic video. Try the [interview practice](interview.md) first, because this file includes answers to some of its tasks.

[adapter_advanced.py](code/adapter_advanced.py) covers:

1. **Translate the errors too** (no library errors in the rest of the app)
2. **A function as an adapter** (enough when there is one method)
3. **Old data, new shape** (adapters also work for data)
4. **Adapter and its neighbours** (four patterns that wrap an object)

## References

- [Adapter in Python, on Refactoring.Guru](https://refactoring.guru/design-patterns/adapter/python/example)

---

[← Prototype](../05-prototype/README.md) · [All design patterns](../README.md) · [Decorator →](../07-decorator/README.md)
