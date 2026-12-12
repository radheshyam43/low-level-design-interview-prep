import threading
import time


def take_payment() -> None:
    time.sleep(0.05)  # pretend that this is slow


class Car:
    def __init__(self) -> None:
        self.booked_by: str | None = None

    def book(self, customer: str) -> bool:
        if self.booked_by is not None:
            return False
        take_payment()  # meanwhile, another thread also sees a free car
        self.booked_by = customer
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
    results = book_together(Car(), ["Asha", "Ravi"])
    print(sum(results.values()), "customers booked the same car")
