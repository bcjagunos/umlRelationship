class HomoSapien:
    def __init__(self, name: str):
        self.name = name

class Boy(HomoSapien):
    def walk(self):
        return f"{self.name} walks."

bryce = Boy("Bryce")
print(bryce.walk())


