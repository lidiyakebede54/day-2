total = 1000
people = 4
def split_bill(total, people, tip_rate=0.10):
    tip = total * tip_rate
    total_with_tip = total + tip
    amount_per_person = total_with_tip / people
    return amount_per_person
names = ["lidiya", "Eleni", "Hlina", "Noel"]
share = split_bill(total, people)
for name in names:
     print(name, share)
