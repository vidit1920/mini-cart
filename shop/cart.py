"""A small shopping cart."""

from shop.discounts import apply_coupon


class Cart:
    def __init__(self):
        self.items = []

    def add(self, name, price, quantity=1):
        self.items.append({"name": name, "price": price, "quantity": quantity})

    def subtotal(self):
        return sum(item["price"] * item["quantity"] for item in self.items)

    def checkout(self, coupon=None):
        """Return the final amount the customer pays."""
        total = self.subtotal()
        if coupon:
            total = apply_coupon(total, coupon)
        return total
