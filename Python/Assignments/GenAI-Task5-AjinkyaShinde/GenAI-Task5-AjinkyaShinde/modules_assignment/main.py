# Task 1: Import math_utils in two different ways and test all functions
import math_utils
from math_utils import square

print("--- Task 1: math_utils ---")
print("add(10, 5):", math_utils.add(10, 5))
print("subtract(10, 5):", math_utils.subtract(10, 5))
print("square(4):", square(4))

# Task 2: Import string_utils and test all functions
import string_utils

print("\n--- Task 2: string_utils ---")
sample_text = "hello python developer"
print("capitalize_words:", string_utils.capitalize_words(sample_text))
print("reverse_string:", string_utils.reverse_string(sample_text))
print("word_count:", string_utils.word_count(sample_text))

# Task 4: Import shop_package modules and call every function inside the package
import shop_package.discount as disc
from shop_package.billing import calculate_total
import shop_package

print("\n--- Task 4: shop_package ---")
print("apply_discount(1000, 10):", disc.apply_discount(1000, 10))
print("flat_discount(500):", disc.flat_discount(500))
total = calculate_total([100, 200, 300])
print("calculate_total([100, 200, 300]):", total)
print("apply_tax(600):", shop_package.apply_tax(total))
