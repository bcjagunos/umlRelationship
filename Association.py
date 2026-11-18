class Person:
    def __init__(self, name: str):
        self.name = name
        self.craving = []

class Cravings:
    def __init__(self, food: str, customer: str):
        self.food = food
        self.customer = customer
        customer.craving.append(self)

bryce = Person("Bryce")

craving1 = Cravings("Lechon", bryce)
craving2 = Cravings("Vanilla Ice Cream", bryce)

print(f"Customer Profile: {bryce.name}")
print("Linked orders tracked inside Customer array:")
for o in bryce.craving:
    print(f"     - Food Cravings: {o.food}")
