"""Made-up invoice labels."""


def label(number: int) -> str:
    return f"INV-{number:06}"
# Numbers are padded to six digits.
