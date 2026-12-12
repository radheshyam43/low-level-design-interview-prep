from itertools import product

import after_bridge as after
import before_bridge as before
import pytest


def test_before_one_pair_is_missing() -> None:
    assert ("receipt", "email") not in before.SENDERS


@pytest.mark.parametrize(
    ("message", "channel"),
    list(product([after.Reminder, after.Receipt], [after.Sms, after.WhatsApp, after.Email])),
)
def test_after_every_pair_works(
    message: type[after.Message], channel: type[after.Channel]
) -> None:
    text = message(channel()).send("Asha")
    assert text.startswith(f"{channel.__name__}: ".replace("Sms", "SMS"))
    assert "Asha" in text


def test_a_new_message_needs_no_channel_code() -> None:
    class Welcome(after.Message):
        def text(self, name: str) -> str:
            return f"Welcome, {name}"

    assert Welcome(after.Sms()).send("Asha") == "SMS: Welcome, Asha"
