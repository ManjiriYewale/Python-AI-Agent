from forex_python.converter import CurrencyRates
from langchain_core.tools import tool


@tool
def currency_tool(
    amount: float,
    from_currency: str,
    to_currency: str,
) -> str:
    """
    Convert one currency to another.
    """

    c = CurrencyRates()

    result = c.convert(
        from_currency.upper(),
        to_currency.upper(),
        amount
    )

    return f"{amount} {from_currency.upper()} = {result:.2f} {to_currency.upper()}"