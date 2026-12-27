"""Made-up tax, in cents."""


def tax(amount: int, percent: int) -> int:
    return amount * percent // 100
