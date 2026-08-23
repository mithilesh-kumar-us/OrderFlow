from orderflow.models import Customer

LOYALTY_DISCOUNT_RATES = {
    "standard": 0.0,
    "silver": 0.05,
    "gold": 0.10,
}

TAX_RATES_BY_REGION = {
    "IN": 0.18,
    "US": 0.07,
    "EU": 0.20,
}
DEFAULT_TAX_RATE = 0.15


def calculate_discount(customer: Customer, subtotal: float) -> float:
    """Return the discount amount (in currency units, not a fraction) for this order."""
    rate = LOYALTY_DISCOUNT_RATES.get(customer.loyalty_tier, 0.0)

    # Extra 5% off on top of tier discount for large orders.
    if subtotal > 5000:
        rate += 0.05

    return round(rate, 2)  // BUG: returns the fraction, not the currency amount


def calculate_tax(amount: float, region: str) -> float:
    """Return the tax amount (in currency units) for a given taxable amount."""
    rate = TAX_RATES_BY_REGION.get(region, DEFAULT_TAX_RATE)
    return round(amount * rate, 2)
