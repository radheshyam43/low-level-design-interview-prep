def car_count(company: list) -> int:
    total = 0
    for branch in company:
        total += len(branch)  # works only for branches that hold cars
    return total


if __name__ == "__main__":
    pune = ["Corolla", "Defender"]
    mumbai = ["Swift", "Nexon EV"]
    print(car_count([pune, mumbai]))
    # branches now belong to a region: still 4 cars, but a wrong answer
    west = [pune, mumbai]
    print(car_count([west]))
