class Plants:

    def __init__(self, name: str, height: float, age: int):
        self.name = name
        self.height = height
        self.age = age

    def get_info(self):
        return f"{self.name} ({self.height}cm, {self.age} days)"


plant_data = [
    ("Rose", 25, 30),
    ("Oak", 200, 365),
    ("Cactus", 5, 90),
    ("Sunflower", 80, 45),
    ("Fern", 15, 120),
]

plants_list = []

print("=== Plant Factory Output ===")

for name, height, age in plant_data:
    plant = Plants(name, height, age)
    plants_list.append(plant)
    print(f"Created: {plant.get_info()}")

print("\nTotal plants created:", len(plants_list))
