class Plant :

    class Statistics:
        def __init__(self):
            self._grow_count = 0
            self._age_count = 0
            self._show_count = 0

        def record_grow(self) -> None:
            self._grow_count += 1

        def record_age(self) -> None:
            self._age_count += 1

        def record_show(self) -> None:
            self._show_count += 1

        def display(self) -> None:
            print(
                f"Stats: {self._grow_count} grow, "
                f"{self._age_count} age, "
                f"{self._show_count} show"
            )
    
    def __init__(self , name :str , height:float, age:int ):
        self.name = name;
        self._height = height;
        self._plantAge = age;
        self._stats = self.Statistics()

    @staticmethod
    def check_age(age: int) -> bool:
        return age > 365
    
    @classmethod
    def create_anonymous(cls):
        return cls("Unknown plant", 0.0, 0)
    
    def show (self)-> None:
        print(self.name.capitalize(), end = ": ")
        print(f"{self._height:.1f} cm", end =", ")
        print(self._plantAge, "days old")
        self._stats.record_show()
    
    def grow(self) -> None:
        self._height += 0.8
        self._stats.record_grow()
    
    def age(self) -> None :
        self._plantAge += 1
        self._stats.record_age()
    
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
        self._shade_count = 0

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
        self._shade_count += 1

class Seed (Flower):
    def __init__(self, name: str, height: float, age: int, color: str, seeds: int) :
        super().__init__(name, height, age, color)
        self._seeds = 0
        self._seed_amount = seeds

    def bloom(self) -> None:
        super().bloom()
        self._seeds = self._seed_amount

    def show (self):
        super().show()
        print(f"Seeds: {self._seeds}")

def display_statistics(plant : Plant) -> None :
    plant._stats = plant._stats.display()


if __name__ == "__main__" :
    print("=== Garden statistics ===")
    print("=== Check year-old")
    print(f"Is 30 days more than a year? -> {Plant.check_age(30)}")
    print(f"Is 400 days more than a year? -> {Plant.check_age(400)}")
    print(" ")

    print("=== Flower")
    rose = Flower("Rose", 15.0, 10, "red")
    rose.show()
    print("[statistics for Rose]")
    display_statistics(rose)

    print("[asking the rose to  grow and bloom]")
    rose.show()
    
    rose.bloom()
    rose.is_blooming()
    rose.grow()
    print("[statistics for Rose]")
    display_statistics(rose)
    print(" ")

    print("=== Tree")
    oak = Tree("Oak", 200.0, 365, 5.0)
    oak.show()
    print("[statistics for Oak]")
    display_statistics(oak)
    print("[asking the oak to produce shade]")
    oak.produce_shade()
    print("[statistics for Oak]")
    display_statistics(oak)
    print(" ")

    sunflower = Seed("Sunflower", 80.0, 45, "yellow", 6)
    print("=== Seed")
    sunflower.show()
    sunflower.is_blooming()
    print("[make sunflower grow, age and bloom]")
    sunflower.show()
    display_statistics(sunflower)
    print("\n\n\n\n")
    display_statistics(rose)
    display_statistics(oak)
