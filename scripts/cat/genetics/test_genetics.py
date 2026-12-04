from . import Genetics
cat = Genetics()

for _ in range(10):
    print(cat.inherit_alleles(("B", "b"), ("b", "bl")))
