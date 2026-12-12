# Interview Practice: Template Method

Try each task in `code/` before opening the answer.

## 1. Some cars also need a wash before the test drive. Most do not. Add it without changing the existing children.

<details><summary>Expected approach</summary>

Add a hook: a method in the parent with a default answer of `False`.

```python
def needs_wash(self) -> bool:
    return False
```

`run()` adds the wash step if it returns `True`. Only the children that need it override the method. See [template_method_advanced.py](code/template_method_advanced.py).

</details>
<details><summary>Follow-up questions</summary>

- **Why not make it abstract?** Every child would have to write it, although most do not care.

</details>

## 2. Daily and monthly reports both load the data, work out the totals, and print a page. Only the totals differ. Design it.

<details><summary>Expected approach</summary>

Put `run()` in a `Report` parent: load, `totals()`, print. Each child writes only `totals()`.

If that is the only difference, you can also pass a function to one `make_report(totals)`.

</details>
<details><summary>Follow-up questions</summary>

- **Which one do you choose?** The function, if one step differs. The classes, if several steps differ together.

</details>

## 3. What is the difference between template method and strategy?

<details><summary>Expected approach</summary>

Both let one part vary. Template method uses inheritance: the parent has the steps, and a child fills in some. Strategy uses composition: the object receives the varying part, and can swap it later.

</details>
<details><summary>Follow-up questions</summary>

- **Which is easier to test?** Strategy. You can test the varying part alone, without the parent.

</details>

[← Back to the lesson](README.md)
