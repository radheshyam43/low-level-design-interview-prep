class Approver:
    def __init__(
        self, name: str, limit: int, next_one: "Approver | None" = None
    ) -> None:
        self.name = name
        self.limit = limit
        self._next = next_one

    def handle(self, percent: int) -> str:
        if percent <= self.limit:
            return f"{self.name} approved {percent}%"
        if self._next is None:
            return f"Nobody can approve {percent}%"
        return self._next.handle(percent)


if __name__ == "__main__":
    owner = Approver("owner", 50)
    manager = Approver("manager", 25, owner)
    desk = Approver("desk", 10, manager)
    for percent in [5, 20, 40, 80]:
        print(desk.handle(percent))

    # the manager is on holiday: connect the desk to the owner
    desk = Approver("desk", 10, owner)
    print(desk.handle(20))
