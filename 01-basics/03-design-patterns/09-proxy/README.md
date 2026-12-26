# Proxy

**Video:** [Proxy in Python](https://youtu.be/s2iP4YPXDwM) ([playlist](https://www.youtube.com/playlist?list=PLU7a3bCCTKDU))

**Story:** the website lists 200 cars, and each car has a large photo. The page loads every photo at once, although the customer opens only one. It is slow, and almost all of the work is wasted.

```mermaid
classDiagram
    class Photo {
        <<abstract>>
        +show()*
    }
    class CarPhoto {
        -_path
        +show()
    }
    class LazyPhoto {
        -_path
        -_photo
        +show()
    }
    Photo <|-- CarPhoto
    Photo <|-- LazyPhoto
    LazyPhoto --> CarPhoto : creates when needed
```

## The problem

In [before_proxy.py](code/before_proxy.py), `CarPhoto` loads its file as soon as it is created. A list of three photos loads three files, even if the customer looks at only one.

## The idea and code

**Put a stand-in in front of the real object, with the same interface.** The stand-in decides when, or whether, to use the real one.

```python
class LazyPhoto(Photo):
    def __init__(self, path: str) -> None:
        self._path = path
        self._photo: CarPhoto | None = None

    def show(self) -> str:
        if self._photo is None:
            self._photo = CarPhoto(self._path)
        return self._photo.show()
```

- **`LazyPhoto`** is the proxy. Creating it costs almost nothing.
- **The first `show()`** loads the real photo. Later calls use the same one.
- **The page code does not change**, because both classes are a `Photo`.

This is a **virtual proxy**, which delays slow work. Other kinds check permissions or remember answers. The advanced file shows them.

## Run it

From this folder, with Python 3.11 or newer (tests need `pytest`):

```bash
python code/after_proxy.py
python -m pytest tests
```

Full code: [after_proxy.py](code/after_proxy.py) · Practice: [interview practice](interview.md) · [Design pattern questions and answers](../qa.md)

## When not to use it

If the object is cheap to create and needs no control, a proxy only adds a layer.

## Common mistakes

- Giving the proxy a different interface, so callers must know about it.
- Forgetting that an error, such as a missing file, now appears later, at the first `show()`.
- Creating the real object again on every call.

## Summary

1. The proxy has the same interface as the real object.
2. It controls access: when, who, or how often.
3. The caller does not know the difference.

## Go deeper

Not in the basic video. Try the [interview practice](interview.md) first, because this file includes answers to some of its tasks.

[proxy_advanced.py](code/proxy_advanced.py) covers:

1. **A proxy that checks permission** (who may call the real object)
2. **A proxy that remembers** (fewer calls to a slow service)
3. **Lazy work in Python** (cached_property is often enough)
4. **Passing everything on** (`__getattr__` for classes with many methods)

## References

- [Proxy in Python, on Refactoring.Guru](https://refactoring.guru/design-patterns/proxy/python/example)
- [`functools.cached_property`](https://docs.python.org/3/library/functools.html#functools.cached_property)

---

[← Facade](../08-facade/README.md) · [All design patterns](../README.md) · [Composite →](../10-composite/README.md)
