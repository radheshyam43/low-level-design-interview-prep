from abc import ABC, abstractmethod

loaded: list[str] = []


class Photo(ABC):
    @abstractmethod
    def show(self) -> str: ...


class CarPhoto(Photo):
    def __init__(self, path: str) -> None:
        loaded.append(path)  # pretend that this reads a large file
        self._path = path

    def show(self) -> str:
        return f"showing {self._path}"


class LazyPhoto(Photo):
    def __init__(self, path: str) -> None:
        self._path = path
        self._photo: CarPhoto | None = None

    def show(self) -> str:
        if self._photo is None:
            self._photo = CarPhoto(self._path)
        return self._photo.show()


if __name__ == "__main__":
    files = ["corolla.png", "defender.png", "nexon.png"]
    photos = [LazyPhoto(file) for file in files]
    print(photos[0].show())
    print(len(loaded), "files loaded")
