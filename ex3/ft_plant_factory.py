class Plant :
    def __init__(self , name :str , height:float, age:int ):
        self.name = name;
        self.height = height;
        self.plantAge = age;
    
    def show (self)-> None:
        print(self.name.capitalize(), end = ": ")
        print(f"{self.height:.1f} cm", end =", ")
        print(self.plantAge, "days old")
    def grow(self) -> None:
        self.height += 0.8
    def age(self) -> None :
        self.plantAge += 1 

if __name__ == "__main__":
    print("=== Plant Factory Output ===")
    rose = Plant("Rose", 25.0, 30)
    oak = Plant("Oak", 200.0, 356)
    cactus = Plant("Cactus", 5.0, 90)
    sunFlower = Plant("SunFlower", 80.0, 45)
    fern = Plant("fern", 15.0, 120)
    
    plants = [rose , oak , cactus, sunFlower, fern]

    for i in range(len(plants)):
        print("Created:", end = " ")
        plants[i].show()
