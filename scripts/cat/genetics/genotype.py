from random import choice, choices
from .pigmentation import Pigmentation
from .white_spotting import WhiteSpotting
from .markings import Markings
from .physical_traits import PhysicalTraits
from .allele_weights import ALLELE_WEIGHTS
from .inheritance import Inheritance

class Genetics(Pigmentation, WhiteSpotting, Markings, PhysicalTraits, Inheritance):
    def __init__(self, parent1=None, parent2=None):
        self.base_color = self.assign_alleles(
            "base_color", parent1, parent2
        )
        self.dilution = self.assign_alleles(
            "dilution", parent1, parent2
        )
        self.shade = self.assign_alleles(
            "shade", parent1, parent2
        )

        self.orange_dilution = self.assign_alleles(
            "orange_dilution", parent1, parent2
        )
        self.orange_shade = self.assign_alleles(
            "orange_shade", parent1, parent2
        )
        self.chromosomes = choice(("XX", "XY"))
        if self.chromosomes == "XY":
            self.chromosomes = choices(
                ("XY", "XXY"),
                weights=(999, 1),
                k=1
            )[0]
        self.orange = self.inherit_orange(parent1, parent2)

        self.white = self.assign_alleles("white", parent1, parent2)
        self.white_spotting = self.assign_alleles("white_spotting", parent1, parent2)
        self.silver = self.assign_alleles("silver", parent1, parent2)

        self.mottling = self.assign_alleles("mottling", parent1, parent2)
        self.secondary_base_color = self.assign_alleles("secondary_base_color", parent1, parent2, "base_color")
        self.secondary_dilution = self.assign_alleles("secondary_dilution", parent1, parent2, "dilution")
        self.secondary_shade = self.assign_alleles("secondary_shade", parent1, parent2, "shade")
        self.secondary_orange = self.assign_alleles("secondary_orange", parent1, parent2)

        self.agouti = self.assign_alleles("agouti", parent1, parent2)
        self.spotted = self.assign_alleles("spotted", parent1, parent2)
        self.exotic = self.assign_alleles("exotic", parent1, parent2)
        self.secondary_agouti = self.assign_alleles("secondary_agouti", parent1, parent2, "agouti")
        self.secondary_spotted = self.assign_alleles("secondary_spotted", parent1, parent2, "spotted")
        self.secondary_exotic = self.assign_alleles("secondary_exotic", parent1, parent2, "exotic")

        self.fur_length = self.assign_alleles("fur_length", parent1, parent2)
        self.eye_color = self.assign_alleles("eye_color", parent1, parent2)

    def generate_alleles(self, gene, count=2):
        weights = ALLELE_WEIGHTS[gene]
        return tuple(choices(
            list(weights.keys()),
            weights=list(weights.values()),
            k=count
        ))

    def assign_alleles(self, gene, parent1, parent2, weight_gene=None):
        if weight_gene is None:
            weight_gene = gene

        if parent1 is None and parent2 is None:
            return self.generate_alleles(weight_gene)

        elif parent1 is not None and parent2 is not None:
            return self.inherit_alleles(
                getattr(parent1, gene),
                getattr(parent2, gene)
            )

        elif parent1 is not None:
            return (
                choice(getattr(parent1, gene)),
                self.generate_alleles(weight_gene, count=1)[0]
            )

        else:
            return (
                self.generate_alleles(weight_gene, count=1)[0],
                choice(getattr(parent2, gene))
            )

    