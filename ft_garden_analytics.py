class Plant:

    def __init__(self, name, height):
        self.name = name
        self.height = height

    def grow(self):
        self.height += 1
        print(f"{self.name} grew 1cm")


class FloweringPlant(Plant):

    def __init__(self, name, height, flower_color):
        super().__init__(name, height)
        self.flower_color = flower_color

    def bloom(self):
        return f"{self.flower_color} flowers (blooming)"


class PrizeFlower(FloweringPlant):

    def __init__(self, name, height, flower_color, prize_points):
        super().__init__(name, height, flower_color)
        self.prize_points = prize_points


class GardenManager:

    def __init__(self, garden_owner):
        self.plants = []
        self.garden_owner = garden_owner
        self.total_growing = 0

    @staticmethod
    def check_height(plants):
        for plant in plants:
            if plant.height <= 0:
                return False
        return True

    @classmethod
    def create_garden_network(cls, person):
        print("Garden network created")
        return cls(person)

    def count_plants(self):
        return len(self.plants)

    def add_plant(self, plant):
        self.plants.append(plant)
        print(f"Added {plant.name} to {self.garden_owner}'s garden")

    def help_plants_grow(self):
        print(f"\n{self.garden_owner} is helping all plants grow...")
        for plant in self.plants:
            plant.grow()
            self.total_growing += 1

    def garden_information(self):
        regular = 0
        flowering = 0
        prize = 0

        print(f"\n=== {self.garden_owner}'s Garden Report ===")
        print("Plants in garden:")

        for plant in self.plants:
            if isinstance(plant, PrizeFlower):
                print(
                    f"- {plant.name}: {plant.height}cm, "
                    f"{plant.bloom()}, Prize points: {plant.prize_points}"
                )
                prize += 1

            elif isinstance(plant, FloweringPlant):
                print(
                    f"- {plant.name}: {plant.height}cm, {plant.bloom()}"
                )
                flowering += 1

            else:
                print(f"- {plant.name}: {plant.height}cm")
                regular += 1

        print(
            f"\nPlants added:  {len(self.plants)}, "
            f"Total growth:  {self.total_growing}cm"
        )

        print(
            f"Plant types:  {regular} regular, "
            f"{flowering} flowering, {prize} prize flowers"
        )

    def garden_score(self):
        total_score = 0

        for p in self.plants:
            total_score += p.height

            if isinstance(p, PrizeFlower):
                total_score += 30
            elif isinstance(p, FloweringPlant):
                total_score += 10

        return total_score


if __name__ == "__main__":

    print("=== Garden Management System Demo ===")
    print()

    manager1 = GardenManager("Alice")
    manager2 = GardenManager("Bob")

    oak = Plant("Oak Tree", 100)
    rose = FloweringPlant("Rose", 25, "red")
    sunflower = PrizeFlower("Sunflower", 50, "yellow", 10)

    manager1.add_plant(oak)
    manager1.add_plant(rose)
    manager1.add_plant(sunflower)

    manager1.help_plants_grow()
    manager1.garden_information()

    print()

    print(
        "Height validation test: ",
        GardenManager.check_height(manager1.plants)
    )

    tulip = FloweringPlant("Tulip", 41, "pink")
    daisy = FloweringPlant("Daisy", 31, "white")

    manager2.plants.append(tulip)
    manager2.plants.append(daisy)

    print(
        f"Garden scores - Alice:  {manager1.garden_score()}, "
        f"Bob:  {manager2.garden_score()}"
    )
    print("Total gardens managed: ", 2)
