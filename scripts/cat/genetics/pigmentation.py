class Pigmentation:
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

    def get_orange_dilution(self):
        if "Do" in self.orange_dilution:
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

    def get_orange_shade(self):
        if self.orange_shade.count("So") == 2:
            return "Dark"
        elif self.orange_shade.count("So") == 1:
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

    def get_silver(self):
        if self.silver.count("I") == 2:
            return "Chinchilla"
        elif self.silver.count("I") == 1:
            return "Silver"
        else:
            return "Normal"

    def get_non_orange_color(self):
        return self.map_non_orange_color(
            self.get_base_color(),
            self.get_dilution(),
            self.get_shade()
        )

    def map_non_orange_color(self, base_color, dilution, shade):
        if base_color == "Black":
            if dilution:
                if shade == "Dark":
                    return "SOOT"
                elif shade == "Medium":
                    return "GREY"
                else:
                    return "PALEGREY"
            else:
                if shade == "Dark":
                    return "BLACK"
                elif shade == "Medium":
                    return "GHOST"
                else:
                    return "DARKGREY"
        elif base_color == "Chocolate":
            if dilution:
                if shade == "Dark":
                    return "BROWN"
                elif shade == "Medium":
                    return "MALLOW"
                else:
                    return "LIGHTBROWN"
            else:
                if shade == "Dark":
                    return "CHOCOLATE"
                elif shade == "Medium":
                    return "DARKBROWN"
                else:
                    return "GOLDEN-BROWN"
        elif base_color == "Cinnamon":
            if dilution:
                if shade == "Dark":
                    return "LILAC"
                elif shade == "Medium":
                    return "BLOSSOM"
                else:
                    return "DAWN"
            else:
                if shade == "Dark":
                    return "RUST"
                elif shade == "Medium":
                    return "SIENNA"
                else:
                    return "GOLDEN"

    def get_orange_color(self):
        return self.map_orange_color(
            self.get_orange_dilution(),
            self.get_orange_shade()
        )

    def map_orange_color(self, dilution, shade):
        if dilution:
            if shade == "Dark":
                return "HONEY"
            elif shade == "Medium":
                return "PALEGINGER"
            else:
                return "CREAM"
        else:
            if shade == "Dark":
                return "SUNSHINE"
            elif shade == "Medium":
                return "DARKGINGER"
            else:
                return "GINGER"

    def get_tortie_color(self):
        if self.get_white():
            return None
        elif self.get_orange() == "Tortoiseshell":
            return self.get_orange_color()
        else:
            return None

    def get_mottling(self):
        if "Mw" in self.mottling:
            return "Wildcard"
        elif "M" in self.mottling:
            return "Mottled"
        else:
            return "Normal"

    def get_secondary_base_color(self):
        if "B" in self.secondary_base_color:
            return "Black"
        elif "b" in self.secondary_base_color:
            return "Chocolate"
        else:
            return "Cinnamon"

    def get_secondary_dilution(self):
        if "D" in self.secondary_dilution:
            return False
        else:
            return True

    def get_secondary_shade(self):
        if self.secondary_shade.count("S") == 2:
            return "Dark"
        elif self.secondary_shade.count("S") == 1:
            return "Medium"
        else:
            return "Light"

    def get_secondary_orange(self):
        if "O" in self.secondary_orange:
            return "Orange"
        else:
            return "Non-Orange"

    def get_secondary_color(self):
        if self.get_secondary_orange() == "Orange":
            return self.map_orange_color(
                self.get_secondary_dilution(),
                self.get_secondary_shade()
            )
        else:
            return self.map_non_orange_color(
                self.get_secondary_base_color(),
                self.get_secondary_dilution(),
                self.get_secondary_shade()
            )

    def get_primary_pigment_family(self):
        if self.get_orange() == "Orange":
            return "Orange"
        else:
            return self.get_base_color()

    def get_secondary_pigment_family(self):
        if self.get_secondary_orange() == "Orange":
            return "Orange"
        else:
            return self.get_secondary_base_color()

    def get_mottling_compatibility(self):
        return self.get_primary_pigment_family() == self.get_secondary_pigment_family()

    def get_mottled_color(self):
        mottling = self.get_mottling()
        primary_color = self.get_pelt_color()
        secondary_color = self.get_secondary_color()
        if self.get_white():
            return None
        elif mottling == "Normal":
            return None
        elif primary_color == secondary_color:
            return None
        elif mottling == "Wildcard":
            return secondary_color
        elif mottling == "Mottled" and self.get_mottling_compatibility():
            return secondary_color
        else:
            return None

    def get_patch_color(self):
        mottling = self.get_mottling()
        mottled_color = self.get_mottled_color()
        tortie_color = self.get_tortie_color()
        if self.get_white():
            return None
        elif mottling == "Wildcard" and mottled_color is not None:
            return mottled_color
        elif tortie_color is not None:
            return tortie_color
        else:
            return mottled_color

    def get_pelt_color(self):
        if self.get_white():
            return "WHITE"
        if self.get_silver() == "Chinchilla":
            return "CHINCHILLA"
        elif self.get_silver() == "Silver":
            return "SILVER"
        orange = self.get_orange()
        if orange == "Non-Orange":
            return self.get_non_orange_color()
        elif orange == "Orange":
            return self.get_orange_color()
        elif orange == "Tortoiseshell":
            return self.get_non_orange_color()

        

