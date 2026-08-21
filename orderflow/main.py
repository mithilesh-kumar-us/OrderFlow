from orderflow.billing import generate_invoice
from orderflow.inventory import Inventory
from orderflow.models import Customer, Order, OrderItem, Product
from orderflow.notifications import send_order_confirmation


def run_demo_order() -> None:
    inventory = Inventory()
    inventory.stock_product("prod-1", 50)
    inventory.stock_product("prod-2", 10)

    customer = Customer(id="cust-1", name="Asha Rao", email="asha@example.com", loyalty_tier="gold", region="IN")

    laptop = Product(id="prod-1", name="Laptop", unit_price=55000.0)
    mouse = Product(id="prod-2", name="Wireless Mouse", unit_price=1200.0)

    order = Order(
        id="order-1001",
        customer=customer,
        items=[
            OrderItem(product=laptop, quantity=1),
            OrderItem(product=mouse, quantity=2),
        ],
    )

    for item in order.items:
        inventory.reserve_stock(item.product.id, item.quantity)

    invoice = generate_invoice(order)
    send_order_confirmation(order, invoice)


if __name__ == "__main__":
    run_demo_order()
