class Dog:

    species="dog"
    def __init__(self, color, breed):
        self.color=color
        self.breed=breed

Rufus=Dog("golden", "Labrador")


print("Rufus is a {}.".format(Rufus.species))

print("Rufus's fur is {} color. His breed is {}.".format(Rufus.color, Rufus.breed))

