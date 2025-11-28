class Teacher:
    def role(self):
        print("Teaching students.")

class Researcher:
    def role(self):
        print("Conducting research.")

class Professor(Teacher, Researcher):
    def role(self):
        super().role()
        print("Also managing academic projects.")

professor = Professor()
professor.role()
print("MRO:", Professor.__mro__)