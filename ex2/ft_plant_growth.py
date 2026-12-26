class Plant :
    def __init__(self , name :str , height:float, age:int ):
        self.name = name;
        self.height = height;
        self.plantAge = age;
    
    def show (self)-> None:
        print(self.name.capitalize(), end = ": ")
        print(f"{self.height:.2f} cm", end =", ")
        print(self.plantAge, "days old")
    def grow(self) -> None:
        self.height += 0.8
    def age(self) -> None :
        self.plantAge += 1 

if __name__ == "__main__" :
    print("=== Garden Plant Growth ===")
    rose = Plant("rose", 25.0, 30)
    for i in range(8):
        rose.show()
        print(f"=== Day {i + 1} ===")
        rose.grow()
        rose.age()
    