import csv
import os

def inr(n):
    s = str(int(n))
    if len(s) <= 3:
        return s
    last3 = s[-3:]
    rest = s[:-3]
    parts = []
    while len(rest) > 2:
        parts.insert(0, rest[-2:])
        rest = rest[:-2]
    if rest:
        parts.insert(0, rest)
    return ",".join(parts) + "," + last3

print("=== Synaty One: New Order ===")
customer = input("Customer name: ")
model = input("Bus model: ")
quantity = int(input("Number of buses: "))
lakh = float(input("Price per bus (in lakh): "))

price = round(lakh * 100000)
total = quantity * price

file = "orders.csv"
new_file = not os.path.exists(file)

with open(file, "a", newline="") as f:
    writer = csv.writer(f)
    if new_file:
        writer.writerow(["Customer", "Model", "Buses", "Price", "Total"])
    writer.writerow([customer, model, quantity, price, total])

print("--- Order Saved ---")
print("Customer:", customer)
print("Model:", model)
print("Buses:", quantity)
print("Price per bus: Rs", inr(price))
print("Total amount: Rs", inr(total))
