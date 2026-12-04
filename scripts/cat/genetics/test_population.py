from . import Genetics
from collections import Counter

population_size = 10000
white_counts = Counter()
base_color_counts = Counter()
dilution_counts = Counter()
orange_dilution_counts = Counter()
shade_counts = Counter()
orange_shade_counts = Counter()
orange_counts = Counter()
white_spotting_counts = Counter()
agouti_counts = Counter()
spotted_counts = Counter()
exotic_counts = Counter()
pattern_counts = Counter()
silver_counts = Counter()
mottling_counts = Counter()
secondary_orange_counts = Counter()
visible_mottling_counts = Counter()
fur_length_counts = Counter()
eye_color_counts = Counter()

for _ in range(population_size):
    cat = Genetics()
    white_counts[cat.get_white()] += 1
    base_color_counts[cat.get_base_color()] += 1
    dilution_counts[cat.get_dilution()] += 1
    orange_dilution_counts[cat.get_orange_dilution()] += 1
    shade_counts[cat.get_shade()] += 1
    orange_shade_counts[cat.get_orange_shade()] += 1
    orange_counts[cat.get_orange()] += 1
    white_spotting_counts[cat.get_white_coverage()] += 1
    agouti_counts[cat.get_agouti()] += 1
    spotted_counts[cat.get_spotted()] += 1
    exotic_counts[cat.get_exotic()] += 1
    pattern_counts[cat.get_pattern()] += 1
    silver_counts[cat.get_silver()] += 1
    mottling_counts[cat.get_mottling()] += 1
    secondary_orange_counts[cat.get_secondary_orange()] += 1
    fur_length_counts[cat.get_fur_length()] += 1
    eye_color_counts[cat.get_eye_color_family()] += 1

    if cat.get_mottled_color() is not None and (
        cat.get_mottling() == "Wildcard"
        or cat.get_tortie_color() is None
    ):
        visible_mottling_counts[cat.get_mottling()] += 1
    else:
        visible_mottling_counts["None"] += 1

print("Dominant white distribution:")

for trait, count in white_counts.items():
    percentage = count / population_size * 100
    print(f"{trait}: {count} cats ({percentage:.2f}%)")

print("\nBase colour distribution:")

for trait, count in base_color_counts.items():
    percentage = count / population_size * 100
    print(f"{trait}: {count} cats ({percentage:.2f}%)")

print("\nDilution distribution:")

for trait, count in dilution_counts.items():
    percentage = count / population_size * 100
    print(f"{trait}: {count} cats ({percentage:.2f}%)")

print("\nOrange dilution distribution:")

for trait, count in orange_dilution_counts.items():
    percentage = count / population_size * 100
    print(f"{trait}: {count} cats ({percentage:.2f}%)")

print("\nShade distribution:")

for trait, count in shade_counts.items():
    percentage = count / population_size * 100
    print(f"{trait}: {count} cats ({percentage:.2f}%)")

print("\nOrange shade distribution:")

for trait, count in orange_shade_counts.items():
    percentage = count / population_size * 100
    print(f"{trait}: {count} cats ({percentage:.2f}%)")

print("\nOrange distribution:")

for trait, count in orange_counts.items():
    percentage = count / population_size * 100
    print(f"{trait}: {count} cats ({percentage:.2f}%)")

print("\nWhite spotting distribution:")

for trait, count in white_spotting_counts.items():
    percentage = count / population_size * 100
    print(f"{trait}: {count} cats ({percentage:.2f}%)")

print("\nAgouti distribution:")

for trait, count in agouti_counts.items():
    percentage = count / population_size * 100
    print(f"{trait}: {count} cats ({percentage:.2f}%)")

print("\nSpotted distribution:")

for trait, count in spotted_counts.items():
    percentage = count / population_size * 100
    print(f"{trait}: {count} cats ({percentage:.2f}%)")

print ("\nExotic distribution:")

for trait, count in exotic_counts.items():
    percentage = count / population_size * 100
    print(f"{trait}: {count} cats ({percentage:.2f}%)")

print("\nPattern distribution:")

for trait, count in pattern_counts.items():
    percentage = count / population_size * 100
    print(f"{trait}: {count} cats ({percentage:.2f}%)")

print("\nSilver distribution:")

for trait, count in silver_counts.items():
    percentage = count / population_size * 100
    print(f"{trait}: {count} cats ({percentage:.2f}%)")

print("\nMottling distribution:")

for trait, count in mottling_counts.items():
    percentage = count / population_size * 100
    print(f"{trait}: {count} cats ({percentage:.2f}%)")

print("\nSecondary orange distribution:")

for trait, count in secondary_orange_counts.items():
    percentage = count / population_size * 100
    print(f"{trait}: {count} cats ({percentage:.2f}%)")

print("\nVisible mottling distribution:")

for trait, count in visible_mottling_counts.items():
    percentage = count / population_size * 100
    print(f"{trait}: {count} cats ({percentage:.2f}%)")

print("\nFur length distribution:")

for trait, count in fur_length_counts.items():
    percentage = count / population_size * 100
    print(f"{trait}: {count} cats ({percentage:.2f}%)")

print("\nEye color distribution:")

for trait, count in eye_color_counts.items():
    percentage = count / population_size * 100
    print(f"{trait}: {count} cats ({percentage:.2f}%)")