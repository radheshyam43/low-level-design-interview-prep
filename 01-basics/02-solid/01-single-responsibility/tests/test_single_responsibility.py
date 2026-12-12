import after_single_responsibility as after
import before_single_responsibility as before


def test_before_the_invoice_changes_the_price() -> None:
    rental = before.Rental("Corolla", days=2, rate=500)
    assert rental.cost() == 1100
    rental.invoice()
    assert rental.cost() == 2200


def test_after_the_invoice_leaves_the_price_alone() -> None:
    rental = after.Rental("Corolla", days=2, rate=500)
    first = after.InvoicePrinter().to_text(rental)
    assert after.InvoicePrinter().to_text(rental) == first
    assert rental.cost() == 1100


def test_printer_shows_every_line_and_the_total() -> None:
    text = after.InvoicePrinter().to_text(after.Rental("Corolla", days=2, rate=500))
    assert text == "Corolla\nRent: 1000\nInsurance: 100\nTotal: 1100"


def test_changing_the_returned_lines_does_not_change_the_rental() -> None:
    rental = after.Rental("Corolla", days=2, rate=500)
    rental.lines().append(("Total", 1100))
    assert rental.cost() == 1100


def test_sender_needs_no_rental() -> None:
    assert after.InvoiceSender().send("9000000001", "Hello") == "SMS to 9000000001\nHello"
