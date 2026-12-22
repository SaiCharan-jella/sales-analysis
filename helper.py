
def calculate_total(quantity: int | float, price: int | float) -> float:
    """Calculate the total for a single item."""
    return quantity * price


def format_currency(amount: int | float) -> str:
    """Format a number as a currency amount."""
    return f"${amount:,.2f}"