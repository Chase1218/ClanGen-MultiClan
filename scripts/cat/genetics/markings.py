class Markings:
    def get_agouti(self):
        if "A" in self.agouti:
            return True
        else:
            return False

    def get_spotted(self):
        if "Sp" in self.spotted:
            return True
        else:
            return False

    def get_exotic(self):
        if self.exotic.count("ex") == 2:
            return True
        else:
            return False

    def map_pattern(self, agouti, spotted, exotic):
        if not agouti:
            return "Plain"
        elif exotic:
            return "Exotic"
        elif spotted:
            return "Spotted"
        else:
            return "Tabby"

    def get_pattern(self):
        return self.map_pattern(
            self.get_agouti(),
            self.get_spotted(),
            self.get_exotic()
        )
    
    def get_secondary_agouti(self):
        if "A" in self.secondary_agouti:
            return True
        else:
            return False

    def get_secondary_spotted(self):
        if "Sp" in self.secondary_spotted:
            return True
        else:
            return False

    def get_secondary_exotic(self):
        if self.secondary_exotic.count("ex") == 2:
            return True
        else:
            return False

    def get_secondary_pattern(self):
        return self.map_pattern(
            self.get_secondary_agouti(),
            self.get_secondary_spotted(),
            self.get_secondary_exotic()
        )

    def get_patch_pattern(self):
        mottling = self.get_mottling()
        mottled_color = self.get_mottled_color()
        tortie_color = self.get_tortie_color()
        if self.get_white():
            return None
        elif mottling == "Wildcard" and mottled_color is not None:
            return self.get_secondary_pattern()
        elif tortie_color is not None:
            return self.get_pattern()
        elif mottled_color is not None:
            return self.get_secondary_pattern()
        else:
            return None

