"""Python Everyday — Mutable Defaults: Why Your Function Remembers
Trace two café orders through a shared default list. Then use None to create
a new list only when the caller hasn't supplied one.

Programmer: python_scripts (Abhijith Warrier)
"""


def add(item, order=[]):  # Deliberate bug for this demonstration.
    # Python created this default list when it executed the def statement.
    order.append(item)
    return order


def add_fresh(item, order=None):
    # Allocate inside the call. Keep even an empty list supplied by the caller.
    if order is None:
        order = []
    order.append(item)
    return order


def add_with_or(item, order=None):
    # Tempting shortcut. It also replaces an intentionally supplied empty list.
    order = order or []
    order.append(item)
    return order


if __name__ == "__main__":
    print("1. Shared default")
    mine = add("tea")
    print("First call:", mine)
    yours = add("cake")
    print("Second call:", yours)
    print("First order now:", mine)
    print("Same list?", mine is yours)
    assert mine is yours and mine == ["tea", "cake"]

    print("\n2. Fresh default")
    mine = add_fresh("tea")
    yours = add_fresh("cake")
    print("First order:", mine)
    print("Second order:", yours)
    print("Same list?", mine is yours)
    assert mine == ["tea"] and yours == ["cake"] and mine is not yours

    print("\n3. An empty list from the caller")
    cart = []
    result = add_fresh("tea", cart)
    print("With is None:", cart, "| Same list?", result is cart)
    assert result is cart and cart == ["tea"]

    cart = []
    result = add_with_or("tea", cart)
    print("With or:", cart, "| Same list?", result is cart)
    print("What or returned:", result)
    assert result == ["tea"] and result is not cart and cart == []
