<<<<<<< HEAD
write_file = open(r"C:\Users\hp\Desktop\homework\inventory.txt","w")
write_file.write("""laptop,10
mouse,25
keyboard,15
monitor,8""")
write_file.close()
read_file = open(r"C:\Users\hp\Desktop\homework\inventory.txt","r")
print(read_file.read())
inventory = {"laptop":10,
             "mouse":25,
             "keyboard":15,
             "monitor":8}
for key, value in inventory.items():
    print(key, value)
product = input("which product do you want to update?").lower()
if product not in inventory:
    print("error:product does not exist.")
else:
    try:c
        new_quantity = int(input("Enter the new quantity: "))
        inventory[product] = new_quantity
        print(inventory)
    except ValueError:
        print("error:please enter a valid number.")
with open("inventory_updated.txt","w")as file:
    for key, value in inventory.items():
        file.write(f"{key},{value}\n")
print("file saved sucessfully")
try:
    read_file = open(r"C:\Users\hp\Desktop\homework\inventory.txt","r")
    print(read_file.read)
except FileNotFoundError:
=======
write_file = open(r"C:\Users\hp\Desktop\homework\inventory.txt","w")
write_file.write("""laptop,10
mouse,25
keyboard,15
monitor,8""")
write_file.close()
read_file = open(r"C:\Users\hp\Desktop\homework\inventory.txt","r")
print(read_file.read())
inventory = {"laptop":10,
             "mouse":25,
             "keyboard":15,
             "monitor":8}
for key, value in inventory.items():
    print(key, value)
product = input("which product do you want to update?").lower()
if product not in inventory:
    print("error:product does not exist.")
else:
    try:
        new_quantity = int(input("Enter the new quantity: "))
        inventory[product] = new_quantity
        print(inventory)
    except ValueError:
        print("error:please enter a valid number.")
with open("inventory_updated.txt","w")as file:
    for key, value in inventory.items():
        file.write(f"{key},{value}\n")
print("file saved sucessfully")
try:
    read_file = open(r"C:\Users\hp\Desktop\homework\inventory.txt","r")
    print(read_file.read)
except FileNotFoundError:
>>>>>>> b774073e3301ccee0dd3ba8d720ebaf81791f5db
    print("Error:inventory.txt was not found.")