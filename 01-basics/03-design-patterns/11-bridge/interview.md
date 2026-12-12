# Interview Practice: Bridge

Try each task in `code/` before opening the answer.

## 1. Add a "car is ready" message, and then a push notification channel. How many classes do you write?

<details><summary>Expected approach</summary>

Two: `CarReady(Message)` and `Push(Channel)`. Each works with everything on the other side at once.

</details>
<details><summary>Follow-up questions</summary>

- **How many with one class per pair?** There are two messages and three channels. A third message needs 3 classes, and a fourth channel then needs 3 more. That is 6.

</details>

## 2. An SMS may have only 160 characters. Where does that rule go?

<details><summary>Expected approach</summary>

In the `Sms` channel. The messages should not know how they travel. See [bridge_advanced.py](code/bridge_advanced.py).

</details>
<details><summary>Follow-up questions</summary>

- **A receipt must never be cut. What then?** Let the channel raise an error or split the text into parts. Cutting the amount from a receipt would be wrong.

</details>

## 3. Cars and vans can each have a petrol, diesel or electric engine. Compare inheritance and a bridge.

<details><summary>Expected approach</summary>

With inheritance, you need 6 classes, such as `ElectricVan`. With a bridge, you need 2 vehicles and 3 engines. `Vehicle` holds an `Engine`.

</details>
<details><summary>Follow-up questions</summary>

- **Is this not just composition?** Yes. Bridge is composition used for one purpose: to keep two growing families apart.

</details>

[← Back to the lesson](README.md)
