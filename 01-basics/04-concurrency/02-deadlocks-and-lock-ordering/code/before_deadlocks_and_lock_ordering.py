import threading
import time


class Branch:
    def __init__(self, cars: list[str]) -> None:
        self.cars = cars
        self.lock = threading.Lock()


def prepare_papers() -> None:
    time.sleep(0.05)


def move(car: str, source: Branch, target: Branch) -> None:
    with source.lock:
        prepare_papers()  # the other thread takes the other lock now
        with target.lock:
            source.cars.remove(car)
            target.cars.append(car)


def move_both_ways(pune: Branch, mumbai: Branch, wait: float) -> int:
    """Return how many moves are still stuck."""
    threads = [
        threading.Thread(target=move, args=("Corolla", pune, mumbai)),
        threading.Thread(target=move, args=("Swift", mumbai, pune)),
    ]
    for thread in threads:
        thread.daemon = True  # a stuck thread must not block the exit
        thread.start()
    for thread in threads:
        thread.join(timeout=wait)
    return sum(thread.is_alive() for thread in threads)


if __name__ == "__main__":
    pune, mumbai = Branch(["Corolla"]), Branch(["Swift"])
    print(move_both_ways(pune, mumbai, wait=0.5), "moves are stuck")
    print(pune.cars, mumbai.cars)
