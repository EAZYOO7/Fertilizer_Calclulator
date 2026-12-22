
from calculator import calculate_fertilizer, get_fertilizer_options


# TEST 1: Retrieve fertilizer options

print("TEST 1: Available nitrogen fertilizers")

print(get_fertilizer_options("N"))


# TEST 2: Simple fertilizer calculation

print("\nTEST 2: Urea calculation")

result = calculate_fertilizer(
    nutrient="N",
    fertilizer="Urea (46)",
    nutrient_requirement=100
)

print(result)


# TEST 3: Compound fertilizer calculation

print("\nTEST 3: Compound fertilizer calculation")

result = calculate_fertilizer(
    nutrient="N",
    fertilizer="2:3:2 (22)",
    nutrient_requirement=100,
    phosphorus_requirement=50
)

print(result)


# TEST 4: Potassium calculation

print("\nTEST 4: Potassium calculation")

result = calculate_fertilizer(
    nutrient="K",
    fertilizer="3:2:1 (25)",
    nutrient_requirement=80,
    phosphorus_requirement=50
)

print(result)
