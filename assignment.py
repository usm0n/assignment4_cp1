def read_amount(text):
    text = text.strip()
    if not text.isdigit():
        raise ValueError("amount must be a whole number")
    amount = int(text)
    if amount < 1 or amount > 10:
        raise ValueError("amount must be from 1 to 10")
    return amount


def sell(stock, title, amount):
    left = stock[title]
    if amount > left:
        raise ValueError(f"only {left} left")
    stock[title] = left - amount


def handle_line(stock, line):
    parts = line.split(":")
    if len(parts) != 2:
        raise ValueError("use the format 'title: amount'")
    title = parts[0].strip().lower()
    amount = read_amount(parts[1])
    sell(stock, title, amount)
    return (title, amount)


assert read_amount(" 3 ") == 3
assert read_amount("10") == 10

test = {"python": 5, "algebra": 3}
sell(test, "python", 2)
assert test == {"python": 3, "algebra": 3}

test = {"python": 5, "algebra": 3}
assert handle_line(test, " Python : 3") == ("python", 3)
assert test == {"python": 2, "algebra": 3}


stock = {"python": 5, "algebra": 3, "physics": 4, "history": 2}
sold = {}
accepted = 0
rejected = 0

line = input("Enter a sale: ")
while line.strip().lower() != "done":
    try:
        title, amount = handle_line(stock, line)
        sold[title] = sold.get(title, 0) + amount
        accepted += 1
        print(f"{line} -> sold")
    except ValueError as error:
        rejected += 1
        print(f"{line} -> {error}")
    except KeyError as error:
        rejected += 1
        print(f"{line} -> unknown book {error}")
    line = input("Enter a sale: ")

print(f"Accepted sales: {accepted}")
print(f"Rejected sales: {rejected}")

if len(sold) == 0:
    print("Sold: none")
else:
    print("Sold:")
    for title, count in sold.items():
        print(f"  {title}: {count}")

    best_title = ""
    best_count = 0
    for title, count in sold.items():
        if count > best_count:
            best_title = title
            best_count = count
    print(f"Best seller: {best_title} ({best_count} copies)")

empty = []
for title, count in stock.items():
    if count == 0:
        empty.append(title)

if len(empty) == 0:
    print("Out of stock: none")
else:
    print(f"Out of stock: {', '.join(empty)}")
