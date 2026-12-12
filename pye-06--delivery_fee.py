"""Python Everyday — Dictionary Defaults
Read a missing delivery fee without replacing a valid zero, then compare
a temporary fallback with a default stored in the order.
Programmer: python_scripts (Abhijith Warrier)
"""


def fee_label(order):
    # A missing fee uses the standard price. An explicit None means pending.
    fee = order.get("fee", 50)
    if fee is None:
        return "Pending"
    return str(fee)


if __name__ == "__main__":
    free_order = {"fee": 0}
    print("Using or:", free_order.get("fee") or 50)
    print("Using get:", free_order.get("fee", 50))

    # These amounts are example prices in rupees.
    for order in [{}, {"fee": 0}, {"fee": 20}, {"fee": None}]:
        print(order, "->", fee_label(order))

    # Read once, then deliberately insert a missing default.
    order = {}
    print("get:", order.get("fee", 50), "order:", order)
    print("setdefault:", order.setdefault("fee", 50), "order:", order)
    print("setdefault again:", order.setdefault("fee", 80), "order:", order)
