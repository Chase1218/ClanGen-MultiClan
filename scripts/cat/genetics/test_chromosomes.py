from . import Genetics
from collections import Counter

population_size = 100000

chromosome_counts = Counter()
sex_counts = Counter()
male_tortie_count = 0

for _ in range(population_size):
    cat = Genetics()

    chromosome_counts[cat.chromosomes] += 1
    sex_counts[cat.get_sex()] += 1

    if cat.get_sex() == "male" and cat.get_orange() == "Tortoiseshell":
        male_tortie_count += 1

print("\nChromosome distribution:")

for trait, count in chromosome_counts.items():
    percentage = count / population_size * 100
    print(f"{trait}: {count} cats ({percentage:.4f}%)")

print("\nSex distribution:")

for trait, count in sex_counts.items():
    percentage = count / population_size * 100
    print(f"{trait}: {count} cats ({percentage:.2f}%)")

print("\nGenetic male tortoiseshells:")
print(male_tortie_count)