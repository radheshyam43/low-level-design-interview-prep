loaded: list[str] = []


class CarPhoto:
    def __init__(self, path: str) -> None:
        loaded.append(path)  # pretend that this reads a large file
        self._path = path

    def show(self) -> str:
        return f"showing {self._path}"


if __name__ == "__main__":
    files = ["corolla.png", "defender.png", "nexon.png"]
    photos = [CarPhoto(file) for file in files]
    print(photos[0].show())
    print(len(loaded), "files loaded")  # the customer opened only one
