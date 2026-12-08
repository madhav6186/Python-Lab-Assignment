cart = []

for i in range(5):
    cart.append(input("Enter item: "))

item = input("Enter item to insert: ")
pos = int(input("Enter position: "))
cart.insert(pos, item)
print("After insert:", cart)

extra = input("Enter two extra items: ").split()
cart.extend(extra)
print("After extend:", cart)

cart.remove(input("Enter item to remove: "))
print("After remove:", cart)

del cart[int(input("Enter index to delete: "))]
print("After del:", cart)

print("Popped item:", cart.pop())
print("After pop:", cart)

index = int(input("Enter index to pop: "))
print("Popped item:", cart.pop(index))
print("After pop:", cart)

print("Total items:", len(cart))
print("Maximum item:", max(cart))
print("Minimum item:", min(cart))
print("Sorted list:", sorted(cart))

cart.sort()
print("After sort:", cart)

prices = []
for item in cart:
    prices.append(int(input("Enter price of " + item + ": ")))

print("Total price:", sum(prices))
print("Final cart:", cart)
