from dataclasses import dataclass


@dataclass
class CartItem:
    name: str
    price: float
    quantity: int = 1


def calculate_subtotal(items):
    """Calculate the total before tax."""
    return sum(item.price * item.quantity for item in items)


def calculate_tax(subtotal):
    """Calculate 8.25% tax."""
    return round(subtotal * 0.0825, 2)


def calculate_total(items):
    """Calculate subtotal plus tax."""
    subtotal = calculate_subtotal(items)
    return subtotal + calculate_tax(subtotal)


def discount_for_members(items, member=True):
    """Apply a $5 member discount to orders over $20."""
    subtotal = calculate_subtotal(items)
    if member and subtotal > 20:
        return subtotal - 5
    return subtotal


def find_item(items, name):
    """Find an item by name, ignoring letter case."""
    for item in items:
        if item.name.casefold() == name.casefold():
            return item
    return None


def format_receipt(items, member=True):
    lines = [f"{item.name}: ${item.price:.2f} x {item.quantity}" for item in items]
    subtotal = calculate_subtotal(items)
    discounted_subtotal = discount_for_members(items, member)
    tax = calculate_tax(discounted_subtotal)
    total = discounted_subtotal + tax
    lines.extend([
        f"Subtotal: ${subtotal:.2f}",
        f"Tax: ${tax:.2f}",
        f"Total: ${total:.2f}",
    ])
    return "\n".join(lines)
