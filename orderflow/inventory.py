class InsufficientStockError(Exception):
    pass


class Inventory:
    """In-memory stock tracker. Not thread-safe — fine for a single demo process."""

    def __init__(self):
        self._stock: dict[str, int] = {}

    def stock_product(self, product_id: str, quantity: int) -> None:
        self._stock[product_id] = self._stock.get(product_id, 0) + quantity

    def check_stock(self, product_id: str, quantity: int) -> bool:
        return self._stock.get(product_id, 0) >= quantity

    def reserve_stock(self, product_id: str, quantity: int) -> None:
        if not self.check_stock(product_id, quantity):
            raise InsufficientStockError(
                f"Not enough stock for {product_id}: requested {quantity}, "
                f"available {self._stock.get(product_id, 0)}"
            )
        self._stock[product_id] -= quantity

    def restock_from_return(self, product_id: str, quantity: int) -> None:
        """Add stock back when a customer returns an order. `quantity`
        should always be positive — a returned order always increases
        stock, it never decreases it."""
        if quantity < 0:
            raise ValueError(f"restock_from_return got a negative quantity ({quantity}) for {product_id}")
        self._stock[product_id] = self._stock.get(product_id, 0) + quantity
