"""Made-up discounts, in cents."""


def discounted(amount: int, percent: int) -> int:
    return amount - amount * percent // 100
