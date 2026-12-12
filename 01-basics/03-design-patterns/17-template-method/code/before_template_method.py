class PetrolService:
    def run(self) -> list[str]:
        return ["inspect", "change the oil", "test drive"]


class ElectricService:
    def run(self) -> list[str]:
        # the copy lost the test drive
        return ["inspect", "check the battery"]


if __name__ == "__main__":
    print(PetrolService().run())
    print(ElectricService().run())
