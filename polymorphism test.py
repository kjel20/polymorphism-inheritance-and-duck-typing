class Person:
    def talk(self):
        return "I am a person."

class Student:
    def talk(self):
        return "I am a student."
    
class Professor:
    def talk(self):
        return "I am a professor."

def make_it_talk(individual):
    print(individual.talk())

p = Person()
s = Student()
pr = Professor()

make_it_talk(p)
make_it_talk(s)
make_it_talk(pr)
