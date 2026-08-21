from dataclasses import dataclass, field


@dataclass
class Customer:
    id: str
    name: str
    email: str
    loyalty_tier: str = "standard"  # standard, silver, gold
    region: str = "IN"


@dataclass
class Product:
    id: str
    name: str
    unit_price: float


@dataclass
class OrderItem:
    product: Product
    quantity: int


@dataclass
class Order:
    id: str
    customer: Customer
    items: list[OrderItem] = field(default_factory=list)

    @property
    def subtotal(self) -> float:
        return sum(item.product.unit_price * item.quantity for item in self.items)
