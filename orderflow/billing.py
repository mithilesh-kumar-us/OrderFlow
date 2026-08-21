from dataclasses import dataclass

from orderflow.models import Order
from orderflow.pricing import calculate_discount, calculate_tax


@dataclass
class Invoice:
    order_id: str
    subtotal: float
    discount: float
    tax: float
    total: float


def generate_invoice(order: Order) -> Invoice:
    """Build the final invoice for an order: subtotal, discount, tax, total.

    Depends on pricing.calculate_discount() returning a currency amount
    (not a fraction) — changing that contract without updating this
    function silently produces a wrong invoice total.
    """
    subtotal = order.subtotal
    discount = calculate_discount(order.customer, subtotal)
    taxable_amount = subtotal - discount
    tax = calculate_tax(taxable_amount, order.customer.region)
    total = round(taxable_amount + tax, 2)

    return Invoice(
        order_id=order.id,
        subtotal=subtotal,
        discount=discount,
        tax=tax,
        total=total,
    )
