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
            print("Rose: Error, height can’t be negative")
            print("Height update rejected")
        else:
            self._height = height
    
    def set_age(self, age: int)-> None:
        if(age < 0):
            print("Rose: Error, age can’t be negative")
            print("Age update rejected")
        else:
            self._plantAge = age
    
    def get_height(self)-> float:
        return self._height

    def get_age(self)-> int:
        return self._plantAge


if __name__ == "__main__":
    print("=== Plant Factory Output ===")
    rose = Plant("Rose", 15.0, 10)
    print("Plant created:", end = " ")
    rose.show()
    print(" ")

    rose.set_height(rose.get_height() + 10.0)
    rose.set_age(rose.get_age() + 20)
    
    print("Height updated:", end = " ")
    print(rose.get_height(), end = "cm\n")
    print("Age updated:", end = " ")
    print(rose.get_age())
    print(" ")

    rose.set_height(rose.get_height() - 30.0)
    rose.set_age(rose.get_age() - 40)
    rose.get_height()
    rose.get_age()
    print(" ")

    print("Current state: ", end = " ")
    rose.show()
