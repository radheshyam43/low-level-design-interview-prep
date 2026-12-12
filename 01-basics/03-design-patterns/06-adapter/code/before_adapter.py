class QuickPay:
    """Pretend this is a library: we cannot change it."""

    def make_payment(self, paise: int) -> dict[str, str]:
        return {"ref": "QP1", "charged": f"{paise / 100:.2f} rupees"}


def checkout(quickpay: QuickPay, rupees: int) -> dict[str, str]:
    # the library wants paise, and we send rupees: no error, wrong amount
    return quickpay.make_payment(rupees)


if __name__ == "__main__":
    print(checkout(QuickPay(), 1500))
