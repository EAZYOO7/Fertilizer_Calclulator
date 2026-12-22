
from flask import Flask, render_template, request

from calculator import calculate_fertilizer

app = Flask(__name__)

def format_number(value):
    """Format numbers to a maximum of two decimal places."""

    return f"{value:.2f}".rstrip("0").rstrip(".")

app.jinja_env.filters["number"] = format_number

@app.route("/", methods=["GET", "POST"])
def home():

    result = None
    error = None

    if request.method == "POST":

        try:

            # 1. Collect information from the webpage.

            nutrient = request.form.get("nutrient")
            fertilizer = request.form.get("fertilizer")

            nutrient_requirement = float(
                request.form.get("nutrient_requirement")
            )

            phosphorus_value = request.form.get(
                "phosphorus_requirement"
            )

            # 2. Convert the optional phosphorus requirement.

            if phosphorus_value:

                phosphorus_requirement = float(phosphorus_value)

            else:

                phosphorus_requirement = None

            # 3. Validate numerical requirements.

            if nutrient_requirement <= 0:
                raise ValueError(
                    "Nutrient requirement must be greater than zero."
                )

            if phosphorus_requirement is not None:
                if phosphorus_requirement <= 0:
                    raise ValueError(
                        "Phosphorus requirement must be greater than zero."
                    )

            # 4. Send information to the calculation engine.

            result = calculate_fertilizer(
                nutrient=nutrient,
                fertilizer=fertilizer,
                nutrient_requirement=nutrient_requirement,
                phosphorus_requirement=phosphorus_requirement
            )

        except (ValueError, TypeError) as e:

            error = str(e)

    return render_template(
        "index.html",
        result=result,
        error=error
    )

if __name__ == "__main__":
    app.run(debug=True)
