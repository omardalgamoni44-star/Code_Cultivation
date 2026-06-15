class plants:
    def __init__(self, name: str, height: float, age: int):
        self.name = name
        self.height = height
        self.age = age


print("=== Garden Plant Registry ===")

plant1 = plants("Rose ", 25, 30)
plant2 = plants("Sunflower", 80, 45)
plant3 = plants("Cactus", 15, 120)

p = [plant1, plant2, plant3]

for i in range(len(p)):
    plant = p[i]
    print(f"{plant.name}: {plant.height}cm, {plant.age} days old")
# self.name >> p1.name
# self.height >> p1.height
