class OfficeScreen:
    def __init__(self) -> None:
        self.free: list[str] = []

    def show(self, model: str) -> None:
        self.free.append(model)


class Website:
    def __init__(self) -> None:
        self.free: list[str] = []


class Car:
    def __init__(self, model: str, screen: OfficeScreen) -> None:
        self.model = model
        self._screen = screen

    def give_back(self) -> None:
        self._screen.show(self.model)  # the website was never added here


if __name__ == "__main__":
    screen, website = OfficeScreen(), Website()
    Car("Corolla", screen).give_back()
    print("screen:", screen.free)
    print("website:", website.free)
