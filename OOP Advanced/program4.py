class Father:
    def gardening(self):
        print("Father teaches gardening.")

    def skills(self):
        print("Father's skill : Driving.")

class Mother:
    def cooking(self):
        print("Mother teaches cooking.")

    def skills(self):
        print("Mother's skill : Singing.")

class Child(Father, Mother):
    def hobby(self):
        print("Child's loves Painting")

child = Child()
child.gardening()
child.cooking()
child.hobby()
child.skills() 