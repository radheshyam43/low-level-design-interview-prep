import threading
import time


class Branch:
    def __init__(self, id: int, cars: list[str]) -> None:
        self.id = id
        self.cars = cars
        self.lock = threading.Lock()


def prepare_papers() -> None:
    time.sleep(0.05)


def move(car: str, source: Branch, target: Branch) -> None:
    if source.id == target.id:
        raise ValueError("Choose two different branches")
    prepare_papers()  # slow work comes before the locks
    first, second = sorted([source, target], key=lambda branch: branch.id)
    with first.lock, second.lock:
        source.cars.remove(car)
        target.cars.append(car)


def move_both_ways(pune: Branch, mumbai: Branch) -> None:
    threads = [
        threading.Thread(target=move, args=("Corolla", pune, mumbai)),
        threading.Thread(target=move, args=("Swift", mumbai, pune)),
    ]
    for thread in threads:
        thread.start()
    for thread in threads:
        thread.join()


if __name__ == "__main__":
    pune, mumbai = Branch(1, ["Corolla"]), Branch(2, ["Swift"])
    move_both_ways(pune, mumbai)
    print(pune.cars, mumbai.cars)
