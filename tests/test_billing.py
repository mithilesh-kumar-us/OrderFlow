from orderflow.billing import generate_invoice
from orderflow.models import Customer, Order, OrderItem, Product


def _sample_order(loyalty_tier="standard", region="IN"):
    customer = Customer(id="c1", name="Test", email="t@example.com", loyalty_tier=loyalty_tier, region=region)
    product = Product(id="p1", name="Widget", unit_price=100.0)
    return Order(id="o1", customer=customer, items=[OrderItem(product=product, quantity=10)])


def test_invoice_totals_for_standard_customer():
    invoice = generate_invoice(_sample_order())

    assert invoice.subtotal == 1000.0
    assert invoice.discount == 0.0
    assert invoice.tax == 180.0  # IN rate 0.18 on full 1000
    assert invoice.total == 1180.0


def test_invoice_applies_discount_before_tax():
    invoice = generate_invoice(_sample_order(loyalty_tier="gold"))

    assert invoice.discount == 100.0  # 10% of 1000
    assert invoice.tax == round(900.0 * 0.18, 2)  # tax on discounted amount, not subtotal
    assert invoice.total == round(900.0 + invoice.tax, 2)
