class Plant:
    def __init__(self, name, height, age):
        self.name = name
        self.height = height
        self.age = age


class Flower(Plant):

    def __init__(self, name, height, age, color):
        super().__init__(name, height, age)
        self.color = color

    def bloom(self):
        print(self.name, "is blooming beautifully!")

    def display(self):
        print(
            f"{self.name} (Flower): {self.height}cm, "
            f"{self.age} days, {self.color} color"
            )


class Tree(Plant):

    def __init__(self, name, height, age, trunk_diameter):
        super().__init__(name, height, age)
        self.trunk_diameter = trunk_diameter

    def produce_shade(self):
        shade = int(self.trunk_diameter * 1.56)
        print(self.name, "provides", shade, "square meter of shade")

    def display_info(self):
        print(
            f"{self.name} (Tree): {self.height}cm, "
            f"{self.age} days, {self.trunk_diameter}cm diameter"
        )


class Vegetable(Plant):

    def __init__(self, name, height, age, harvest_season, nutritional_value):
        super().__init__(name, height, age)
        self.harvest_season = harvest_season
        self.nutritional_value = nutritional_value

    def display(self):
        print(
            f"{self.name} (Vegetable): {self.height}cm, "
            f"{self.age} days, {self.harvest_season} harvest"
            )

    def nutrition_info(self):
        print(f"{self.name} is rich in {self.nutritional_value}")


print("=== Garden Plant Types ===\n")

rose = Flower("Rose", 25, 30, "red")
rose.display()
rose.bloom()
print("\n")
oak = Tree("Oak", 500, 1825, 50)
oak.display_info()
oak.produce_shade()
print()

tomato = Vegetable("Tomato", 80, 90, "summer", "vitamin C")
tomato.display()
tomato.nutrition_info()
