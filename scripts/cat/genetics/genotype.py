from random import choice
from .pigmentation import Pigmentation
class Genetics(Pigmentation ):
    def __init__(self):
        self.base_color = (choice(("B", "b", "bl")), choice (("B", "b", "bl")))
        self.dilution = (choice(("D", "d")), choice(("D", "d")))
        self.orange_dilution = (choice(("Do", "do")), choice(("Do", "do")))
        self.shade = (choice(("S", "s")), choice(("S", "s")))
        self.orange_shade = (choice(("So", "so")), choice(("So", "so")))
        self.chromosomes = choice(("XX", "XY"))
        if self.chromosomes == "XX":
            self.orange = (choice(("O", "o")), choice(("O", "o")))
        else:
            self.orange = (choice(("O", "o")), "Y")
        self.white = (choice(("W", "w")), choice(("W", "w")))
        self.silver = (choice(("I", "i")), choice(("I", "i")))
        self.mottling = (choice(("Mw", "M", "m")), choice(("Mw", "M", "m")))
        self.secondary_base_color = (choice(("B", "b", "bl")), choice(("B", "b", "bl")))
        self.secondary_dilution = (choice(("D", "d")), choice(("D", "d")))
        self.secondary_shade = (choice(("S", "s")), choice(("S", "s")))
        self.secondary_orange = (choice(("O", "o")), choice(("O", "o")))

   