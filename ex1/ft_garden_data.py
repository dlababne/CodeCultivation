class Plant :
    def __init__(self , name :str , height:int, age:int ):
        self.name = name;
        self.height = height;
        self.age = age;
    
    def show (self)-> None:
        print(self.name.capitalize(), end = ": ")
        print(self.height, "cm", end =", ")
        print(self.age, "days old")

if __name__ == "__main__" :
    rose = Plant("rose", 25, 30)
    oak = Plant("oak", 200, 365)
    cactus = Plant("cactus", 15, 60)

    rose.show()
    oak.show()
    cactus.show()