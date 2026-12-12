import threading
import time
from queue import Queue


def wash(car: str) -> None:
    time.sleep(0.05)


def worker(dirty: Queue[str | None], clean: Queue[str]) -> None:
    while True:
        car = dirty.get()  # waits until there is a car
        if car is None:
            return
        wash(car)
        clean.put(car)


def wash_all(cars: list[str], workers: int = 2) -> list[str]:
    dirty: Queue[str | None] = Queue()
    clean: Queue[str] = Queue()
    threads = [
        threading.Thread(target=worker, args=(dirty, clean))
        for _ in range(workers)
    ]
    for thread in threads:
        thread.start()
    for car in cars:  # this thread is the producer
        dirty.put(car)
    for _ in threads:
        dirty.put(None)  # one for each worker
    for thread in threads:
        thread.join()
    return [clean.get() for _ in cars]


if __name__ == "__main__":
    print(sorted(wash_all(["Corolla", "Defender", "Swift"])))
