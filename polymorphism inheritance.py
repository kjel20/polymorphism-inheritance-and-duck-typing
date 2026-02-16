class Person:
    def talk(self):
        print("I am a person.")

class Student(Person):
    def talk(self):
        print("I am a student.")
    
class Professor(Person):
    def talk(self):
        print("I am a professor.")

p = Person()
s = Student()
pr = Professor()

p.talk()
s.talk()
pr.talk()