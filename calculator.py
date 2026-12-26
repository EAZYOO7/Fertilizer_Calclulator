
# ============================================================
# FERTILIZER CALCULATOR
# Reusable calculation engine
# ============================================================

# ============================================================
# 1. FERTILIZER DATA
# ============================================================

# Simple fertilizers have a fixed nutrient concentration.
# Compound fertilizers use a nutrient ratio and fertilizer analysis.

SIMPLE_FERTILIZERS = {
    "N": {
        "Urea (46)": 46,
        "LAN (28)": 28
    },
    "P": {
        "Superphosphate (50)": 50
    },
    "K": {
        "KCl": 10.5
    }
}


COMPOUND_FERTILIZERS = {
    "2:3:2 (22)": {
        "analysis": 22,
        "ratio": {
            "N": 2,
            "P": 3,
            "K": 2
        },
        "total_ratio": 7
    },

    "3:2:1 (25)": {
        "analysis": 25,
        "ratio": {
            "N": 3,
            "P": 2,
            "K": 1
        },
        "total_ratio": 6
    }
}


# ============================================================
# 2. ORIGINAL CALCULATION FUNCTIONS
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
# 3. SUPPORTING FUNCTIONS
# ============================================================

def get_fertilizer_options(nutrient):
    """
    Return the fertilizers available for the selected nutrient.
    """

    nutrient = nutrient.upper()

    if nutrient not in ("N", "P", "K"):
        raise ValueError("Nutrient must be N, P or K.")

    options = list(SIMPLE_FERTILIZERS[nutrient].keys())
    options.extend(COMPOUND_FERTILIZERS.keys())

    return options


def get_compound_concentrations(fertilizer):
    """
    Calculate the N, P and K concentrations of a compound fertilizer.
    """

    data = COMPOUND_FERTILIZERS[fertilizer]

    concentrations = {}

    for nutrient, ratio in data["ratio"].items():

        concentrations[nutrient] = calculate_nutrient_concentration(
            ratio,
            data["total_ratio"],
            data["analysis"]
        )

    return concentrations


# ============================================================
# 4. MAIN FERTILIZER CALCULATION
# ============================================================

def calculate_fertilizer(
    nutrient,
    fertilizer,
    nutrient_requirement,
    phosphorus_requirement=None
):
    """
    Calculate fertilizer application rate and, where applicable,
    secondary nutrient supplied and remaining.

    Parameters
    ----------
    nutrient:
        The nutrient selected by the user: N, P or K.

    fertilizer:
        The selected fertilizer name.

    nutrient_requirement:
        Required amount of the selected nutrient in kg/ha.

    phosphorus_requirement:
        Phosphorus requirement in kg/ha.
        Used as the application-rate basis for compound
        fertilizers selected for N or K.

    Returns
    -------
    dict:
        A dictionary containing the calculation results.
    """

    # --------------------------------------------------------
    # A. VALIDATE THE SELECTION
    # --------------------------------------------------------

    nutrient = nutrient.upper()

    if nutrient not in ("N", "P", "K"):
        raise ValueError("Invalid nutrient selection.")

    available_fertilizers = get_fertilizer_options(nutrient)

    if fertilizer not in available_fertilizers:
        raise ValueError("Invalid fertilizer selection.")

    # --------------------------------------------------------
    # B. SIMPLE FERTILIZER CALCULATION
    # --------------------------------------------------------

    if fertilizer in SIMPLE_FERTILIZERS[nutrient]:

        nutrient_concentration = SIMPLE_FERTILIZERS[nutrient][fertilizer]

        application_rate = calculate_application_rate(
            nutrient_requirement,
            nutrient_concentration
        )

        return {
            "nutrient": nutrient,
            "fertilizer": fertilizer,
            "calculation_type": "simple",

            "application_rate": application_rate,

            "rate_basis_nutrient": nutrient,
            "rate_requirement": nutrient_requirement,
            "rate_nutrient_concentration": nutrient_concentration,

            "nutrient_concentration": nutrient_concentration,
            "nutrient_supplied": None,
            "nutrient_remaining": None,

            "has_secondary_nutrient": False,
            "secondary_nutrient": None
        }

    # --------------------------------------------------------
    # C. COMPOUND FERTILIZER CALCULATION
    # --------------------------------------------------------

    concentrations = get_compound_concentrations(fertilizer)

    phosphorus_concentration = concentrations["P"]

    # --------------------------------------------------------
    # D. PHOSPHORUS SELECTED
    # --------------------------------------------------------

    if nutrient == "P":

        rate_requirement = nutrient_requirement

        application_rate = calculate_application_rate(
            rate_requirement,
            phosphorus_concentration
        )

        return {
            "nutrient": nutrient,
            "fertilizer": fertilizer,
            "calculation_type": "compound",

            "application_rate": application_rate,

            "rate_basis_nutrient": "P",
            "rate_requirement": rate_requirement,
            "rate_nutrient_concentration": phosphorus_concentration,

            "nutrient_concentration": phosphorus_concentration,
            "nutrient_supplied": None,
            "nutrient_remaining": None,

            "has_secondary_nutrient": False,
            "secondary_nutrient": None
        }

    # --------------------------------------------------------
    # E. NITROGEN OR POTASSIUM SELECTED
    # --------------------------------------------------------

    if phosphorus_requirement is None:
        raise ValueError(
            "A phosphorus requirement is needed for this calculation."
        )

    # First calculate the application rate using phosphorus.

    application_rate = calculate_application_rate(
        phosphorus_requirement,
        phosphorus_concentration
    )

    # Determine how much of the selected nutrient is supplied.

    nutrient_concentration = concentrations[nutrient]

    nutrient_supplied = calculate_nutrient_supplied(
        application_rate,
        nutrient_concentration
    )

    # Determine how much of the selected nutrient is still required.

    nutrient_still_required = calculate_nutrient_remaining(
        nutrient_requirement,
        nutrient_supplied
    )

    return {
        "nutrient": nutrient,
        "fertilizer": fertilizer,
        "calculation_type": "compound",

        "application_rate": application_rate,

        "rate_basis_nutrient": "P",
        "rate_requirement": phosphorus_requirement,
        "rate_nutrient_concentration": phosphorus_concentration,

        "nutrient_concentration": nutrient_concentration,
        "nutrient_supplied": nutrient_supplied,
        "nutrient_remaining": nutrient_still_required,

        "has_secondary_nutrient": True,
        "secondary_nutrient": nutrient
    }
