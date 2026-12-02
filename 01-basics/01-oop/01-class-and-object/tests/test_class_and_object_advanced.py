import pytest
from class_and_object_advanced import (
    BookingDesk, Brand, CarModel, GpsPoint, RegisteredCar, RentalBill, RentalReceipt, SharedTripLog,
    SmsSender, TripLog, UsedCar, UsedElectricCar,
)


def test_brand_objects_are_reused() -> None:
    assert Brand("Toyota") is Brand("Toyota")
    assert Brand("Toyota") is not Brand("Land Rover")


def test_shared_list_trap_and_fix() -> None:
    assert SharedTripLog().trips is SharedTripLog().trips
    assert TripLog().trips is not TripLog().trips


def test_class_method_works_for_child() -> None:
    car = UsedElectricCar.from_text("Nexon:15000")
    assert type(car) is UsedElectricCar
    assert car.needs_service()
    assert not UsedCar.is_valid_km(-5)


def test_value_object_and_entity_equality() -> None:
    assert CarModel("Toyota", "Corolla") == CarModel("Toyota", "Corolla")
    assert CarModel("Toyota", "Corolla") != CarModel("Toyota", "Camry")
    assert len({CarModel("Toyota", "Corolla"), CarModel("Toyota", "Corolla")}) == 1
    assert CarModel("Toyota", "Corolla") != "Corolla"


def test_car_with_new_plate_is_still_found_in_a_set() -> None:
    car = RegisteredCar("VIN1", "KA01")
    fleet = {car}
    car.plate = "MH02"
    assert RegisteredCar("VIN1", "KA01") in fleet


def test_text_forms() -> None:
    receipt = RentalReceipt("Asha", 4500)
    assert str(receipt) == "Asha paid Rs 4500"
    assert repr(receipt) == "RentalReceipt(customer='Asha', total=4500)"


def test_slots_reject_new_attributes() -> None:
    with pytest.raises(AttributeError):
        GpsPoint(18.5, 73.8).city = "Pune"


def test_small_classes_can_be_tested_alone() -> None:
    assert RentalBill(4500).final_price() == 4700
    assert SmsSender().send("9000000001", "hi") == "To 9000000001: hi"


def test_booking_desk_runs_the_steps() -> None:
    text = BookingDesk(SmsSender()).book(RentalBill(4500), "9000000001")
    assert text == "To 9000000001: booking confirmed for Rs 4700"
