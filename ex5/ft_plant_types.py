
class Plant :
    def __init__(self , name :str , height:float, age:int ):
        self.name = name;
        self._height = height;
        self._plantAge = age;
    
    def show (self)-> None:
        print(self.name.capitalize(), end = ": ")
        print(f"{self._height:.1f} cm", end =", ")
        print(self._plantAge, "days old")
    
    def grow(self) -> None:
        self._height += 0.8
    
    def age(self) -> None :
        self._plantAge += 1
    
    def set_height(self, height: float)-> None:
        if(height < 0):
            print(f"{self.name}: Error, height can't be negative")
            print("Height update rejected")
        else:
            self._height = height
    
    def set_age(self, age: int)-> None:
        if(age < 0):
            print(f"{self.name}: Error, age can’t be negative")
            print("Age update rejected")
        else:
            self._plantAge = age
    
    def get_height(self)-> float:
        return self._height

    def get_age(self)-> int:
        return self._plantAge

class Flower(Plant):
    def __init__(self, name: str, height: float, age: int, color: str):
        super().__init__(name, height, age)
        self.color = color
        self._bloomed = False

    def bloom(self) -> None:
        self._bloomed = True

    def show(self) -> None:
        super().show()
        print("Color:", self.color)

    def is_blooming(self) -> None:
        if not self._bloomed:
            print(f"{self.name} has not bloomed yet.")
        else:
            print(f"{self.name} is blooming beautifully!")

class Tree(Plant):
    def __init__(self, name: str, height: float, age: int, trunkdiameter: float):
        super().__init__(name, height, age)
        self.trunk_diameter = trunkdiameter

    def show(self) -> None:
        super().show()
        print("Trunk Diameter:", self.trunk_diameter, "cm")
    
    def produce_shade(self) -> None:
        if self.trunk_diameter > 0:
            print(
                f"Tree {self.name} now produces a shade of "
                f"{self.get_height():.1f}cm long and "
                f"{self.trunk_diameter:.1f}cm wide."
            )



class Vegetable(Plant):
    def __init__(self, name: str, height: float, age: int, harvest_season: str):
        super().__init__(name, height, age)
        self.harvest_season = harvest_season
        self.nutritional_value = 0

    def show(self) -> None:
        super().show()
        print("Harvest Season:", self.harvest_season)
        print("Nutritional Value:", self.nutritional_value)

    def grow(self) -> None:
        super().grow()
        self.nutritional_value += 1

    def age(self) -> None:
        super().age()
        self.nutritional_value += 0.5

if __name__ == "__main__":
    print("=== Garden Plant Types ===")
    print("=== Flower")
    rose = Flower("Rose", 15.0, 10, "red")

    rose.show()
    rose.is_blooming()

    print("[asking the rose to bloom]")
    rose.bloom()

    rose.show()
    rose.is_blooming()
    print(" ")

    print("=== Tree")
    oak = Tree("Oak", 200.0, 365, 5.0)
    oak.show()
    oak.produce_shade()
    print(" ")

    print("=== Vegetable")

    tomato = Vegetable("Tomato", 5.0, 10, "April")
    tomato.show()
    print("[make tomato grow and age for 20 days]")
    for _ in range(20):
        tomato.grow()
        tomato.age()
    tomato.show()