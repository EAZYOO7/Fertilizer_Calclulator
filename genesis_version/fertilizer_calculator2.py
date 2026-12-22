
# ============================================================
# 1. FUNCTION DEFINITIONS
# ============================================================

def calculate_application_rate(requirement, nutrient_concentration):
    return (requirement * 100) / nutrient_concentration

def calculate_nutrient_supplied(application_rate, nutrient_concentration):
    return application_rate * (nutrient_concentration / 100)

def calculate_nutrient_remaining(requirement, nutrient_supplied):
    return requirement - nutrient_supplied

def calculate_nutrient_concentration(ratio, total_ratio, fertilizer_analysis):
    return (ratio / total_ratio) * fertilizer_analysis

# ============================================================
# 2. INITIAL VARIABLES
# ============================================================

fertilizer = None
nutrient_concentration = None
application_rate = None
nutrient_supplied = None
nutrient_still_required = None

rate_requirement = None
rate_nutrient_concentration = None

has_secondary_nutrient = False

nutrient_name = None
secondary_nutrient_name = None

# ============================================================
# 3. NUTRIENT SELECTION
# ============================================================

print("\nChoose a nutrient:")
print("1. Nitrogen")
print("2. Phosphorus")
print("3. Potassium")

Nutrient_choice = input("Enter option number: ")

if Nutrient_choice == "1":
    nutrient_name = "Nitrogen"
    print("\nChoose from available fertilizers:")
    print("1. Urea (46)")
    print("2. LAN (28)")
    print("3. 2:3:2 (22)")
    print("4. 3:2:1 (25)")

elif Nutrient_choice == "2":
    nutrient_name = "Phosphorus"
    print("\nChoose from available fertilizers:")
    print("1. Superphosphate (50)")
    print("2. 2:3:2 (22)")
    print("3. 3:2:1 (25)")

elif Nutrient_choice == "3":
    nutrient_name = "Potassium"
    secondary_nutrient_name = "Potassium"
    print("\nChoose from available fertilizers:")
    print("1. KCl")
    print("2. 2:3:2 (22)")
    print("3. 3:2:1 (25)")

else:
    print("Invalid selection")
    exit()

choice = input("Enter option number: ")

# ============================================================
# 4. NITROGEN
# ============================================================

if Nutrient_choice == "1":

    if choice == "1":
        fertilizer = "Urea (46)"
        nutrient_concentration = 46

    elif choice == "2":
        fertilizer = "LAN (28)"
        nutrient_concentration = 28

    elif choice == "3":

        fertilizer = "2:3:2 (22)"

        P_required = float(
            input("Enter amount of phosphorus required in kg/ha: ")
        )

        P_nutrient_concentration = calculate_nutrient_concentration(
            3, 7, 22
        )

        rate_requirement = P_required
        rate_nutrient_concentration = P_nutrient_concentration

        application_rate = calculate_application_rate(
            rate_requirement, rate_nutrient_concentration
        )

        nutrient_concentration = calculate_nutrient_concentration(
            2, 7, 22
        )

        nutrient_supplied = calculate_nutrient_supplied(
            application_rate, nutrient_concentration
        )

        has_secondary_nutrient = True

        N_required = float(
            input("Enter nitrogen requirements in kg/ha: ")
        )

        nutrient_still_required = calculate_nutrient_remaining(
            N_required, nutrient_supplied
        )

    elif choice == "4":

        fertilizer = "3:2:1 (25)"

        P_required = float(
            input("Enter amount of phosphorus required in kg/ha: ")
        )

        P_nutrient_concentration = calculate_nutrient_concentration(
            2, 6, 25
        )

        rate_requirement = P_required
        rate_nutrient_concentration = P_nutrient_concentration

        application_rate = calculate_application_rate(
            rate_requirement, rate_nutrient_concentration
        )

        nutrient_concentration = calculate_nutrient_concentration(
            3, 6, 25
        )

        nutrient_supplied = calculate_nutrient_supplied(
            application_rate, nutrient_concentration
        )

        has_secondary_nutrient = True

        N_required = float(
            input("Enter nitrogen requirements in kg/ha: ")
        )

        nutrient_still_required = calculate_nutrient_remaining(
            N_required, nutrient_supplied
        )

    else:
        print("Invalid selection")
        exit()

# ============================================================
# 5. PHOSPHORUS
# ============================================================

elif Nutrient_choice == "2":

    if choice == "1":

        fertilizer = "Superphosphate (50)"
        nutrient_concentration = 50

    elif choice == "2":

        fertilizer = "2:3:2 (22)"

        P_required = float(
            input("Enter amount of phosphorus required in kg/ha: ")
        )

        P_nutrient_concentration = calculate_nutrient_concentration(
            3, 7, 22
        )

        rate_requirement = P_required
        rate_nutrient_concentration = P_nutrient_concentration

        nutrient_concentration = P_nutrient_concentration

        application_rate = calculate_application_rate(
            rate_requirement, rate_nutrient_concentration
        )

    elif choice == "3":

        fertilizer = "3:2:1 (25)"

        P_required = float(
            input("Enter amount of phosphorus required in kg/ha: ")
        )

        P_nutrient_concentration = calculate_nutrient_concentration(
            2, 6, 25
        )

        rate_requirement = P_required
        rate_nutrient_concentration = P_nutrient_concentration

        nutrient_concentration = P_nutrient_concentration

        application_rate = calculate_application_rate(
            rate_requirement, rate_nutrient_concentration
        )

    else:
        print("Invalid selection")
        exit()

# ============================================================
# 6. POTASSIUM
# ============================================================

elif Nutrient_choice == "3":

    if choice == "1":

        fertilizer = "KCl"
        nutrient_concentration = 10.5

    elif choice == "2":

        fertilizer = "2:3:2 (22)"

        P_required = float(
            input("Enter amount of phosphorus required in kg/ha: ")
        )

        P_nutrient_concentration = calculate_nutrient_concentration(
            3, 7, 22
        )

        rate_requirement = P_required
        rate_nutrient_concentration = P_nutrient_concentration

        application_rate = calculate_application_rate(
            rate_requirement, rate_nutrient_concentration
        )

        nutrient_concentration = calculate_nutrient_concentration(
            2, 7, 22
        )

        nutrient_supplied = calculate_nutrient_supplied(
            application_rate, nutrient_concentration
        )

        has_secondary_nutrient = True

        K_required = float(
            input("Enter potassium requirements in kg/ha: ")
        )

        nutrient_still_required = calculate_nutrient_remaining(
            K_required, nutrient_supplied
        )

    elif choice == "3":

        fertilizer = "3:2:1 (25)"

        P_required = float(
            input("Enter amount of phosphorus required in kg/ha: ")
        )

        P_nutrient_concentration = calculate_nutrient_concentration(
            2, 6, 25
        )

        rate_requirement = P_required
        rate_nutrient_concentration = P_nutrient_concentration

        application_rate = calculate_application_rate(
            rate_requirement, rate_nutrient_concentration
        )

        nutrient_concentration = calculate_nutrient_concentration(
            1, 6, 25
        )

        nutrient_supplied = calculate_nutrient_supplied(
            application_rate, nutrient_concentration
        )

        has_secondary_nutrient = True

        K_required = float(
            input("Enter potassium requirements in kg/ha: ")
        )

        nutrient_still_required = calculate_nutrient_remaining(
            K_required, nutrient_supplied
        )

    else:
        print("Invalid selection")
        exit()

# ============================================================
# 7. SIMPLE FERTILIZER CALCULATION
# ============================================================

if application_rate is None:

    print(f"\nFertilizer selected: {fertilizer}")

    requirement = float(
        input(f"Enter {nutrient_name.lower()} requirements in kg/ha: ")
    )

    rate_requirement = requirement
    rate_nutrient_concentration = nutrient_concentration

    application_rate = calculate_application_rate(
        rate_requirement, rate_nutrient_concentration
    )

# ============================================================
# 8. CALCULATION SUMMARY
# ============================================================

print("\n" + "=" * 50)
print("              CALCULATION SUMMARY")
print("=" * 50)

print(f"Fertilizer: {fertilizer}")
print(f"Application rate: {application_rate:.2f} kg/ha")

# ------------------------------------------------------------
# APPLICATION-RATE SUMMARY
# ------------------------------------------------------------

if not has_secondary_nutrient:

    print(f"\nNutrient concentration: {rate_nutrient_concentration:.4f}%")

    print("\nFormula:")
    print(
        "Application Rate = "
        "(Nutrient Required × 100) "
        "÷ Nutrient Concentration"
    )

    print("\nCalculation:")
    print(
        f"Application Rate = "
        f"({rate_requirement:.2f} × 100) "
        f"÷ {rate_nutrient_concentration:.4f}"
    )

    print(
        f"\nResult: {application_rate:.2f} kg/ha"
    )

# ------------------------------------------------------------
# COMPLETE FERTILIZER SUMMARY
# ------------------------------------------------------------

else:

    print("\n--- COMPLETE FERTILIZER CALCULATION ---")

    print("\nSTEP 1: Determine nutrient concentration")

    print("Formula:")
    print(
        "Nutrient Concentration = "
        "(Nutrient ratio ÷ Total ratio) "
        "× Fertilizer analysis"
    )

    print("\nSTEP 2: Determine application rate")

    print("Formula:")
    print(
        "Application Rate = "
        "(Phosphorus Required × 100) "
        "÷ Phosphorus Concentration"
    )

    print(
        f"\nPhosphorus Required: {rate_requirement:.2f} kg/ha"
    )

    print(
        f"Phosphorus Concentration: "
        f"{rate_nutrient_concentration:.4f}%"
    )

    print(
        f"Application Rate: "
        f"{application_rate:.2f} kg/ha"
    )

    print("\nSTEP 3: Determine nutrient supplied")

    print("Formula:")
    print(
        "Nutrient Supplied = "
        "Application Rate × "
        "(Nutrient Concentration ÷ 100)"
    )

    print(
        f"\n{nutrient_name if Nutrient_choice == '1' else secondary_nutrient_name} "
        f"Concentration: {nutrient_concentration:.4f}%"
    )

    print(
        f"Nutrient Supplied: "
        f"{nutrient_supplied:.2f} kg/ha"
    )

    print("\nSTEP 4: Determine nutrient still required")

    print("Formula:")
    print(
        "Nutrient Still Required = "
        "Nutrient Required − Nutrient Supplied"
    )

    print(
        f"\nNutrient Still Required: "
        f"{nutrient_still_required:.2f} kg/ha"
    )

print("=" * 50)
