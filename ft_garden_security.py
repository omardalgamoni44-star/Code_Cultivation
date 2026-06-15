# Encapsulation is about protecting data inside a class.
# It means keeping data (properties) and methods together
# in a class, while controlling how the data can be accessed
# from outside the class.
#
# This prevents accidental changes to your data and hides
# the internal details of how your class works.


class SecurePlant:

    def __init__(self, name, height, age):
        self.name = name
        self.__height = height
        self.__age = age

        print("Plant created:", self.name)

        self.set_height(height)
        self.set_age(age)

    def set_height(self, height):
        if height >= 0:
            self.__height = height
            print(f"Height updated: {height}cm [OK]")
        else:
            print(
                f"\nInvalid operation attempted: "
                f"height {height}cm [REJECTED]"
                  )
            print("Security: Negative height rejected")

    def get_height(self):
        return self.__height

    def set_age(self, age):
        if age >= 0:
            self.__age = age
            print("Age updated:", age, "days [OK]")
        else:
            print("\nInvalid operation attempted:", age, "days [REJECTED]")
            print("Security: Negative age rejected")

    def get_age(self):
        return self.__age


print("=== Garden Security System ===")

plant = SecurePlant("Rose", 25, 30)

plant.set_height(-5)

print(
    f"\nCurrent plant: {plant.name} "
    f"({plant.get_height()}cm, {plant.get_age()} days)"
)
