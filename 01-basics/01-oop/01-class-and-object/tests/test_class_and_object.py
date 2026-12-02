from after_class_and_object import Car


def test_new_car_has_zero_km() -> None:
    assert Car("Toyota", "Corolla").km == 0


def test_drive_adds_km() -> None:
    car = Car("Toyota", "Corolla")
    car.drive(120)
    car.drive(30)
    assert car.km == 150
    assert car.describe() == "Toyota Corolla, 150 km"


def test_each_object_has_its_own_km() -> None:
    asha_car, ravi_car = Car("Toyota", "Corolla"), Car("Land Rover", "Defender")
    asha_car.drive(120)
    assert ravi_car.km == 0
