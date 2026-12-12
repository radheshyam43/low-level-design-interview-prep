import pytest
from chain_of_responsibility_advanced import (
    CHECKS,
    Request,
    all_problems,
    ask,
    bookings_page,
    build,
    first_problem,
    log_layer,
    login_layer,
    opening_hours,
    prices,
)


def test_the_first_answer_wins() -> None:
    question = "open? price?"
    assert ask(question, [opening_hours, prices]) == "We open at 9"
    assert ask(question, [prices, opening_hours]) == "From 400 per day"


def test_the_chain_has_an_end() -> None:
    assert ask("boats?", []) == "A person will call you back"


def test_a_good_request_has_no_problem() -> None:
    good = Request(age=30, has_licence=True, days=2)
    assert first_problem(good, CHECKS) is None
    assert all_problems(good, CHECKS) == []


def test_first_or_all_problems() -> None:
    bad = Request(age=16, has_licence=False, days=0)
    assert first_problem(bad, CHECKS) == "You must be 18 or older"
    assert len(all_problems(bad, CHECKS)) == 3


def test_later_checks_do_not_run_after_a_problem() -> None:
    def must_not_run(request: Request) -> str | None:
        raise AssertionError("this check should not run")

    bad = Request(age=16, has_licence=True, days=1)
    assert first_problem(bad, [CHECKS[0], must_not_run]) == "You must be 18 or older"


def test_middleware_order(capsys: pytest.CaptureFixture[str]) -> None:
    view = build([log_layer, login_layer], bookings_page)
    assert view("Asha") == "bookings of Asha"
    assert view("") == "please log in"
    assert capsys.readouterr().out.splitlines() == [
        "request from Asha",
        "answer: bookings of Asha",
        "request from nobody",
        "answer: please log in",
    ]


def test_no_layers_is_only_the_page() -> None:
    assert build([], bookings_page)("Asha") == "bookings of Asha"
