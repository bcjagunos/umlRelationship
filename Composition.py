class Enclosure:
    def __init__(self, name: str):
        self.name = name

class Zoo:
    def __init__(self):
        self.enclosures = [Enclosure("Lion"), Enclosure("Tiger")]

ChiZoo = Zoo()

for enclosure in ChiZoo.enclosures:
    print(f"Enclosure created: {enclosure.name}")