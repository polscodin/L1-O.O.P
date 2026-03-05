class Dog:
    num_of_legs = 4
    num_of_teeth = 40
    have_beak = False
    lay_eggs = False
    can_fly = False

    def bark(self):
        return "woof woof"


print(Dog.num_of_legs)

class Bird:
    num_of_legs = 2
    num_of_teeth = 0
    have_beak = True
    lay_eggs = True
    can_fly = True

print(Bird.num_of_legs)

husky = Dog()
print(husky.bark())
