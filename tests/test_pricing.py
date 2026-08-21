from orderflow.models import Customer
from orderflow.pricing import calculate_discount, calculate_tax


def test_standard_customer_gets_no_discount():
    customer = Customer(id="c1", name="Test", email="t@example.com", loyalty_tier="standard")
    assert calculate_discount(customer, 1000.0) == 0.0


def test_gold_customer_gets_tier_discount():
    customer = Customer(id="c2", name="Test", email="t@example.com", loyalty_tier="gold")
    assert calculate_discount(customer, 1000.0) == 100.0


def test_large_order_gets_extra_discount():
    customer = Customer(id="c3", name="Test", email="t@example.com", loyalty_tier="gold")
    # gold (0.10) + large-order bonus (0.05) = 0.15 of 6000 = 900.0
    assert calculate_discount(customer, 6000.0) == 900.0


def test_tax_uses_region_rate():
    assert calculate_tax(1000.0, "US") == 70.0


def test_tax_falls_back_to_default_for_unknown_region():
    assert calculate_tax(1000.0, "XX") == 150.0
