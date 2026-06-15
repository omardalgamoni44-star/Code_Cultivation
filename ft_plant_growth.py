class plants:

    def __init__(self, name: str, height: float, age: int):
        self.name = name
        self.height = height
        self.age = age

    def grow(self):
        self.height += 1

    def age_ofplant(self):
        self.age += 1

    def get_info(self):
        return (f"{self.name}: {self.height}cm, {self.age} days old")


plant1 = plants("Rose ", 25, 30)

list_of_plants = [plant1]

print("=== Day 1 ===")

for plant in list_of_plants:
    print(plant.get_info())

i = 8

for day in range(2, i, 1):
    for plant in list_of_plants:
        plant.grow()
        plant.age_ofplant()

print("=== Day 7 ===")

for plant in list_of_plants:
    print(plant.get_info())

print(f"Growth this week: +{i - 2}cm")
