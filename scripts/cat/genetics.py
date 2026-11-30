from random import choice
class Genetics:
    def __init__(self):
        self.base_color = (choice(("B", "b", "bl")), choice (("B", "b", "bl")))
        self.dilution = (choice(("D", "d")), choice(("D", "d")))
        self.shade = (choice(("S", "s")), choice(("S", "s")))
        self.chromosomes = choice(("XX", "XY"))
        if self.chromosomes == "XX":
            self.orange = (choice(("O", "o")), choice(("O", "o")))
        else:
            self.orange = (choice(("O", "o")), "Y")
        self.white = (choice(("W", "w")), choice(("W", "w")))

    def get_base_color(self):
        if "B" in self.base_color:
            return "Black"
        elif "b" in self.base_color:
            return "Chocolate"
        else:
            return "Cinnamon"

    def get_dilution(self):
        if "D" in self.dilution:
            return False
        else:
            return True

    def get_white(self):
        if "W" in self.white:
            return True
        else:
            return False

    def get_shade(self):
        if self.shade.count("S") == 2:
            return "Dark"
        elif self.shade.count("S") == 1:
            return "Medium"
        else:
            return "Light"

    def get_orange(self):
        if "O" in self.orange and "o" in self.orange:
            return "Tortoiseshell"
        elif "O" in self.orange:
            return "Orange"
        else:
            return "Non-Orange"

    def get_pelt_color(self):
        if self.get_white():
            return "WHITE"
        base_color = self.get_base_color()
        dilution = self.get_dilution()
        shade = self.get_shade()
        orange = self.get_orange()
        if orange == "Non-Orange":
            if base_color == "Black":
                if dilution:
                    if shade == "Dark":
                        return "GREY"
                    elif shade == "Medium":
                        return "PALEGREY"
                    else:
                        return "SILVER"
                else:
                    if shade == "Dark":
                        return "BLACK"
                    elif shade == "Medium":
                        return "GHOST"
                    else:
                        return "DARKGREY"
            elif base_color == "Chocolate":
            

cat=Genetics()

print(cat.base_color)
print(cat.dilution)
print(cat.shade)
print(cat.white)
print(cat.get_base_color())
print (cat.get_dilution())
print(cat.get_shade())
print(cat.get_white())
print(cat.chromosomes)
print(cat.orange)
print(cat.get_orange())
print(cat.get_pelt_color())