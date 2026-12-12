import threading
import time


def wash(car: str) -> None:
    time.sleep(0.05)


def wash_next(dirty: list[str], washed: list[str]) -> None:
    car = dirty[0]  # the other worker sees the same car
    wash(car)
    washed.append(car)
    dirty.pop(0)  # by now, this may be a different car


def two_workers(dirty: list[str]) -> list[str]:
    washed: list[str] = []
    threads = [
        threading.Thread(target=wash_next, args=(dirty, washed))
        for _ in range(2)
    ]
    for thread in threads:
        thread.start()
    for thread in threads:
        thread.join()
    return washed


if __name__ == "__main__":
    dirty = ["Corolla", "Defender"]
    print("washed:", two_workers(dirty))
    print("still dirty, says the list:", dirty)
