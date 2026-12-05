from pathlib import Path
from collections import Counter

input = Path("2026/inputs/2026-12-01-input.txt")

input_list = input.read_text().splitlines()
input_list_int = list(map(int, input_list))

multiply_list = []

for item in Counter(input_list_int).most_common(3):
    multiply_list.append(item[0])

a, b, c = multiply_list
print("Most common multiplied: ", a * b * c)

multiply_least = []

for item in Counter(input_list_int).most_common()[-3:]:
    multiply_least.append(item[0])

d, e, f = multiply_least
print("Least common multiplied: ", d * e * f)
