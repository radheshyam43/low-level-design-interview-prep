# Interview Practice: Single Responsibility

Try each task in `code/` before opening the answer.

## 1. This class signs up a customer. Find its responsibilities and split it.

```python
class Customer:
    def __init__(self, name: str, phone: str, licence: str) -> None: ...
    def licence_is_valid(self) -> bool: ...
    def save_to_database(self) -> None: ...
    def send_welcome_sms(self) -> None: ...
```

<details><summary>Expected approach</summary>

Ask who would request each change. The licence rule, the database and the welcome message change for different reasons.

- `Customer` keeps the data and the licence rule.
- `CustomerRepository` saves and finds customers.
- `WelcomeMessage` writes and sends the greeting.

</details>
<details><summary>Follow-up questions</summary>

- **Why can the licence rule stay in `Customer`?** It is a rule about the customer's own data. Move it out if it grows, for example with different rules per country.
- **What gets easier to test?** The licence rule needs no database and no SMS service.

</details>

## 2. Send the invoice by email as well as SMS. Which classes change?

<details><summary>Expected approach</summary>

Only the sending side. `Rental` and `InvoicePrinter` stay as they are.

```python
class EmailSender:
    def send(self, address: str, text: str) -> str:
        return f"Email to {address}\n{text}"
```

</details>
<details><summary>Follow-up questions</summary>

- **What if the email needs HTML?** That is a layout change, so add an HTML printer. The sender still only sends.
- **How would the caller switch between them?** Give both the same `send` method and pass in the one to use.

</details>

## 3. Save each rental, then send its invoice. Where do these steps go?

<details><summary>Expected approach</summary>

In a small class that only coordinates. It receives the repository, the printer and the sender, and calls them in order. Save first, so that a customer never gets an invoice for a rental that was not stored. The full answer is in [single_responsibility_advanced.py](code/single_responsibility_advanced.py).

</details>
<details><summary>Follow-up questions</summary>

- **It uses three classes. Does it still have one responsibility?** Yes. Its only reason to change is the order of the steps.
- **What if saving works but sending fails?** The rental is stored without a message. Keep a list of unsent messages and retry them.

</details>

## 4. A `Rental` has `cost()`, `days_late()` and `late_fee()`. An interviewer says it breaks single responsibility. Do you agree?

<details><summary>Expected approach</summary>

Not from the number of methods. All three use the rental's dates and prices, and all change when the pricing rules change. That is one reason. Splitting them would spread one change over three classes.

</details>
<details><summary>Follow-up questions</summary>

- **When would you move `late_fee()` out?** When it gets its own rules, such as a different fee per city or per customer type.
- **What is the word for parts that belong together?** Cohesion. Aim for high cohesion inside a class, and few links between classes.

</details>

[← Back to the lesson](README.md)
