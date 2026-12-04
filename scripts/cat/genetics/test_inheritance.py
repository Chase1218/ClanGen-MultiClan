from . import Genetics

mother = Genetics()
father = Genetics()

genes = [
    "base_color",
    "dilution",
    "shade",
    "orange_dilution",
    "orange_shade",
    "white",
    "white_spotting",
    "silver",
    "mottling",
    "secondary_base_color",
    "secondary_dilution",
    "secondary_shade",
    "secondary_orange",
    "agouti",
    "spotted",
    "exotic",
    "secondary_agouti",
    "secondary_spotted",
    "secondary_exotic",
    "fur_length",
    "eye_color"
]

for i in range(1000):
    kit = Genetics(mother, father)

    for gene in genes:
        kit_alleles = getattr(kit, gene)
        mother_alleles = getattr(mother, gene)
        father_alleles = getattr(father, gene)

        assert len(kit_alleles) == 2, (
            f"Invalid allele count: {gene}"
        )

        assert kit_alleles[0] in mother_alleles, (
            f"Maternal inheritance failed: {gene}"
        )

        assert kit_alleles[1] in father_alleles, (
            f"Paternal inheritance failed: {gene}"
        )

print("All 21 autosomal genes passed!")
print("1000 kits tested.")
print("21000 gene pairs verified.")

mother.chromosomes = "XX"
mother.orange = ("o", "o")

father.chromosomes = "XY"
father.orange = ("O", "Y")

for i in range(1000):
    kit = Genetics(father, mother)

    if kit.chromosomes == "XX":
        assert kit.orange == ("o", "O")

    elif kit.chromosomes == "XY":
        assert kit.orange == ("o", "Y")

    elif kit.chromosomes == "XXY":
        assert kit.orange == ("o", "O", "Y")

print("Reversed parental order passed!")

mother.chromosomes = "XX"
mother.orange = ("o", "o")

father.chromosomes = "XXY"
father.orange = ("O", "o", "Y")

for i in range(1000):
    kit = Genetics(mother, father)

    kit.chromosomes = "XXY"
    kit.orange = kit.inherit_orange(mother, father)

    assert kit.orange in [
        ("o", "O", "Y"),
        ("o", "o", "Y")
    ]

    assert kit.get_sex() == "male"

print("XXY inheritance passed!")

parent1 = Genetics()
parent2 = Genetics()

for chromosomes, alleles1, alleles2 in [
    ("XX", ("O", "O"), ("o", "o")),
    ("XY", ("O", "Y"), ("o", "Y"))
]:
    parent1.chromosomes = chromosomes
    parent1.orange = alleles1

    parent2.chromosomes = chromosomes
    parent2.orange = alleles2

    male_alleles = set()

    for i in range(1000):
        kit = Genetics(parent1, parent2)

        if kit.chromosomes == "XX":
            assert kit.orange in [
                ("O", "o"), ("o", "O")
            ]

        elif kit.chromosomes == "XY":
            assert kit.orange in [
                ("O", "Y"), ("o", "Y")
            ]
            male_alleles.add(kit.orange[0])

        elif kit.chromosomes == "XXY":
            assert kit.orange in [
                ("O", "o", "Y"), ("o", "O", "Y")
            ]

    assert male_alleles == {"O", "o"}

print("Same-sex inheritance passed!")

from .allele_weights import ALLELE_WEIGHTS

for parent in (mother, father):
    for parent1, parent2 in [
        (parent, None),
        (None, parent)
    ]:
        for i in range(1000):
            kit = Genetics(parent1, parent2)

            for gene in genes:
                kit_alleles = getattr(kit, gene)
                parent_alleles = getattr(parent, gene)

                inherited_index = 0 if parent1 is not None else 1
                generated_index = 1 - inherited_index

                weight_gene = gene

                if gene.startswith("secondary_") and gene != "secondary_orange":
                    weight_gene = gene.removeprefix("secondary_")

                assert len(kit_alleles) == 2
                assert kit_alleles[inherited_index] in parent_alleles
                assert kit_alleles[generated_index] in ALLELE_WEIGHTS[weight_gene]

            if kit.chromosomes == "XX":
                assert len(kit.orange) == 2
                assert all(a in ("O", "o") for a in kit.orange)

            elif kit.chromosomes == "XY":
                assert len(kit.orange) == 2
                assert kit.orange[0] in ("O", "o")
                assert kit.orange[1] == "Y"

            elif kit.chromosomes == "XXY":
                assert len(kit.orange) == 3
                assert all(a in ("O", "o") for a in kit.orange[:2])
                assert kit.orange[2] == "Y"

print("Missing biological parent inheritance passed!")

from collections import Counter

grandparent1 = Genetics()
grandparent2 = Genetics()

grandparent1.base_color = ("B", "B")
grandparent2.base_color = ("bl", "bl")

parent1 = Genetics(grandparent1, grandparent2)
parent2 = Genetics(grandparent1, grandparent2)

assert parent1.base_color == ("B", "bl")
assert parent2.base_color == ("B", "bl")

base_counts = Counter()

for i in range(10000):
    kit = Genetics(parent1, parent2)

    assert kit.base_color in [
        ("B", "B"),
        ("B", "bl"),
        ("bl", "B"),
        ("bl", "bl")
    ]

    base_counts[kit.get_base_color()] += 1

assert base_counts["Cinnamon"] > 0

print("\nMultigenerational inheritance:")

for color, count in base_counts.items():
    print(f"{color}: {count} ({count / 10000:.2%})")

print("Multigenerational inheritance passed!")