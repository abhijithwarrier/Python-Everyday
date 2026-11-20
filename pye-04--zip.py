"""Python Everyday — zip(): Work with Related Collections

Pair café table numbers with drinks by position, print order tickets, and
spot an incomplete batch before printing it. Requires Python 3.10 or later.

Programmer: python_scripts (Abhijith Warrier)
"""


def main():
    tables = [4, 7, 9]
    drinks = ["latte", "tea", "mocha"]

    # Each iteration takes one value from each input, in the order supplied.
    print("Order tickets")
    for table, drink in zip(tables, drinks):
        print(f"Table {table}: {drink}")

    # zip() produces pairs on demand. An exhausted zip iterator stays empty.
    pairs = zip(tables, drinks)
    print("\nFirst pair:", next(pairs))
    print("Remaining pairs:", list(pairs))
    print("Read again:", list(pairs))

    # The default stops as soon as one input runs out.
    short_menu = ["latte", "tea"]
    print("\nComplete pairs:", list(zip(tables, short_menu)))

    # Consume and validate this small batch before printing any tickets.
    # Earlier pairs can be yielded before strict mode detects a mismatch.
    try:
        tickets = list(zip(tables, short_menu, strict=True))
    except ValueError:
        print("Batch on hold: table and drink counts differ.")
    else:
        for table, drink in tickets:
            print(f"Table {table}: {drink}")

    # Equal lengths cannot detect a row-order mistake. Both inputs must refer
    # to the same sequence of orders. Use a shared key if order isn't reliable.


if __name__ == "__main__":
    main()
