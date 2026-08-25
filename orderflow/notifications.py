from orderflow.billing import Invoice
from orderflow.models import Order


def send_order_confirmation(order: Order, invoice: Invoice) -> str:
    """Simulate sending a confirmation email. Returns the message body (no real email sent)."""
    message = (
        f"Hi {order.customer.name},\n\n"
        f"Your order {order.id} is confirmed.\n"
        f"Subtotal: {invoice.subtotal}\n"
        f"Discount: -{invoice.discount}\n"
        f"Tax: {invoice.tax}\n"
        f"Total: {invoice.total}\n\n"
        f"Thanks for shopping with us."
    )
    print(message)
    return message


def send_bulk_notifications(orders, sent_log=[]):
    for order in orders:
        sent_log.append(order.id)
        print(f"Notified {order.customer.name} about {order.id}")
    return sent_log
