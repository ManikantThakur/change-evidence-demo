"""Made-up refunds, in cents."""


def refund(paid: int, returned: int) -> int:
    return min(paid, returned)
