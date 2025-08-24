class Book:
    def __init__(self,title,copy):
        self.title=title
        self.copy=copy
        

class Literature(Book):
    pass
class Textbook(Book):
    pass

class ExerciseBook(Book):
    pass

myBook=Literature("The setting sun", "online")
myTextbook= Textbook("Spotlight Science","physical")
myExerciseBook=ExerciseBook("A4", "physical")

print("In my free time, I read " + myBook.title + " and it is an " +myBook.copy+" copy.")
print("At school, we read "+myTextbook.title+ " and it was a "+myTextbook.copy+ " copy.")
print("Today I wrote my notes in my "+myExerciseBook.title+" and they are available in "+myExerciseBook.copy+" form.")

class Thing:
    def __init__(self,movement):
        self.movement=movement

class Car(Thing):
    def move(self):
        return "The car is driving."
    
class Plane(Thing):
    def move(self):
        return "The plane is flying."
    
class Cow(Thing):
    def move(self):
        return "The cow is walking."
    
class Horse(Thing):
    def move(self):
        return "The horse is running."

class Goose(Thing):
    def move(self):
        return "The goose is flying"
    
class Fish(Thing):
    def move(self):
        return "The fish is swimming."
    
theCar=Car("drive")
print(theCar.move())

theHorse=Horse("run")
print(theHorse.move())

thePlane=Plane("fly")
print(thePlane.move())
