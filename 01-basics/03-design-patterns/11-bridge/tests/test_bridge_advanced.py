from bridge_advanced import (
    Car,
    Content,
    DamageNotice,
    Diesel,
    Electric,
    Email,
    ShortSms,
    Van,
    by_email,
    by_sms,
    reminder,
    send,
)


def test_sms_cuts_long_text_only() -> None:
    long = ShortSms().deliver(Content("t", "x" * 31))
    assert long == "SMS: " + "x" * 27 + "..."
    assert ShortSms().deliver(Content("t", "x" * 30)) == "SMS: " + "x" * 30


def test_email_shows_the_title() -> None:
    assert DamageNotice(Email()).send() == "Email [Damage] We found a scratch on the left door"


def test_functions_can_be_mixed() -> None:
    assert send(reminder, by_sms, "Asha") == "SMS: Asha, return the car today"
    assert send(str.upper, by_email, "hi") == "Email: HI"


def test_both_engines_work_in_both_vehicles() -> None:
    assert Car(Diesel()).trip(people=4) == "diesel pulls 1480 kg"
    assert Van(Electric()).delivery(boxes=10) == "electric pulls 2200 kg"
