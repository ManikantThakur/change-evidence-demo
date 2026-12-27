"""Made-up currency names."""


def symbol(code: str) -> str:
    return {"EUR": "€", "USD": "$"}.get(code, code)
