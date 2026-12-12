import pytest
from builder_advanced import Booking, OfferBuilder, TripBuilder, weekend_trip


def test_fields_must_be_named_and_valid() -> None:
    with pytest.raises(TypeError):
        Booking("Corolla", 3)
    with pytest.raises(ValueError):
        Booking(car="Corolla", days=0)


def test_build_reports_every_missing_part() -> None:
    with pytest.raises(ValueError, match="a car and two stops"):
        TripBuilder().build()
    with pytest.raises(ValueError, match="needs two stops"):
        TripBuilder().add_car("Corolla").add_stop("Pune").build()


def test_a_built_trip_does_not_change_later() -> None:
    builder = TripBuilder().add_car("Corolla").add_stop("Pune").add_stop("Goa")
    trip = builder.build()
    builder.add_stop("Mumbai")
    assert trip.stops == ("Pune", "Goa")


def test_weekend_trip_comes_back() -> None:
    assert weekend_trip("Corolla", "Pune", "Goa").stops == ("Pune", "Goa", "Pune")


def test_unchanging_builder_can_be_shared() -> None:
    base = OfferBuilder("Corolla").add("gps")
    family = base.add("child seat")
    assert base.build(2).extras == ("gps",)
    assert family.build(2).extras == ("gps", "child seat")
