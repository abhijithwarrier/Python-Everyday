"""Python Everyday — Sorting with key
Order today's task records by deadline, preserve the order of tied tasks,
and use a second key when names should break a tie.
Programmer: python_scripts (Abhijith Warrier)
"""

tasks = [
    {"name": "Draft", "hour": 15},
    {"name": "Review", "hour": 9},
    {"name": "Backup", "hour": 9},
    {"name": "Send", "hour": 12},
]


def show(label, records):
    print(label)
    for task in records:
        print(f'  {task["hour"]:02d}:00  {task["name"]}')


# sorted() builds a new list. Its key function receives one record at a time.
by_hour = sorted(tasks, key=lambda t: t["hour"])
show("By deadline", by_hour)

# Python compares tuple elements from left to right. Names break hour ties.
by_hour_and_name = sorted(tasks, key=lambda t: (t["hour"], t["name"]))
show("By deadline, then name", by_hour_and_name)

# The dictionaries are shared, but the original list still has its input order.
show("Original order", tasks)

# Use list.sort() when the list itself should take the new order.
result = tasks.sort(key=lambda t: t["hour"])
show("After tasks.sort()", tasks)
print("Return value:", result)
