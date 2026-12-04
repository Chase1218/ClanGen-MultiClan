from random import choice

class Inheritance:
    def inherit_alleles(self, parent1_alleles, parent2_alleles):
        return (
            choice(parent1_alleles),
            choice(parent2_alleles)
        )

    def get_x_alleles(self, parent):
        return tuple(
            allele for allele in parent.orange
            if allele != "Y"
        )

    def inherit_x_allele(self, parent):
        if parent is None:
            return self.generate_alleles("orange", count=1)[0]

        return choice(self.get_x_alleles(parent))

    def inherit_orange(self, parent1, parent2):
        if parent1 is not None and parent2 is not None:
            if "Y" in parent1.chromosomes and "Y" not in parent2.chromosomes:
                parent1, parent2 = parent2, parent1

        elif parent1 is None or parent2 is None:
            parent = parent1 if parent1 is not None else parent2

            if parent is not None:
                if "Y" in parent.chromosomes:
                    parent1, parent2 = None, parent
                else:
                    parent1, parent2 = parent, None

        if parent1 is not None and parent2 is not None:
            if ("Y" in parent1.chromosomes) == ("Y" in parent2.chromosomes):
                if choice((True, False)):
                    parent1, parent2 = parent2, parent1

        if self.chromosomes == "XX":
            return (
                self.inherit_x_allele(parent1),
                self.inherit_x_allele(parent2)
            )

        elif self.chromosomes == "XXY":
            return (
                self.inherit_x_allele(parent1),
                self.inherit_x_allele(parent2),
                "Y"
            )

        else:
            return (
                self.inherit_x_allele(parent1),
                "Y"
            )