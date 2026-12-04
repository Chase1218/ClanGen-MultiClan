class PhysicalTraits:
    def get_fur_length(self):
        if self.fur_length.count("L") == 2:
            return "short"
        elif self.fur_length.count("L") == 1:
            return "medium"
        else:
            return "long"

    def get_eye_color_family(self):
        if "Ey" in self.eye_color:
            return "Yellow"
        elif "Eg" in self.eye_color:
            return "Green"
        else:
            return "Blue"

    def get_sex(self):
        if "Y" in self.chromosomes:
            return "male"
        else:
            return "female"