<<<<<<< HEAD

totals = {}

with open(r"C:\Users\hp\Desktop\homework\transactions.txt", "r") as file:
    for line in file:
        name, amount = line.strip().split(",")
        amount = float(amount)

        if name in totals:
            totals[name] += amount
        else:
            totals[name] = amount

for name, total in totals.items():
    print(name, total)
=======

totals = {}

with open(r"C:\Users\hp\Desktop\homework\transactions.txt", "r") as file:
    for line in file:
        name, amount = line.strip().split(",")
        amount = float(amount)

        if name in totals:
            totals[name] += amount
        else:
            totals[name] = amount

for name, total in totals.items():
    print(name, total)
>>>>>>> b774073e3301ccee0dd3ba8d720ebaf81791f5db
