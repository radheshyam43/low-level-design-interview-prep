import threading
import time


def take_payment() -> None:
    time.sleep(0.05)  # pretend that this is slow


class Car:
    def __init__(self) -> None:
        self.booked_by: str | None = None
        self._lock = threading.Lock()

    def book(self, customer: str) -> bool:
        with self._lock:
            if self.booked_by is not None:
                return False
            self.booked_by = customer
        take_payment()
        return True


def book_together(car: Car, customers: list[str]) -> dict[str, bool]:
    results: dict[str, bool] = {}

    def attempt(customer: str) -> None:
        results[customer] = car.book(customer)

    threads = [
        threading.Thread(target=attempt, args=(name,))
        for name in customers
    ]
    for thread in threads:
        thread.start()
    for thread in threads:
        thread.join()  # wait until it has finished
    return results


if __name__ == "__main__":
    car = Car()
    results = book_together(car, ["Asha", "Ravi"])
    print(sum(results.values()), "customer booked the car")
    winners = [name for name, booked in results.items() if booked]
    print("told 'booked':", winners)
    print("the car says:", car.booked_by)
