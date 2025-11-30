import numpy as np

def estimate_calorie_requirement(age, weight, height, activity_level, goal):
    # Mifflin St Jeor Equation
    bmr = 10 * weight + 6.25 * height - 5 * age + 5

    if activity_level == "Low":
        bmr *= 1.2
    elif activity_level == "Moderate":
        bmr *= 1.55
    else:
        bmr *= 1.9

    if goal == "Weight Loss":
        return bmr - 300
    elif goal == "Weight Gain":
        return bmr + 300
    else:
        return bmr


def generate_diet_plan(calories, food_pref):
    meals = {
        "Veg": [
            ("Oats + Banana", 350),
            ("Paneer Salad", 400),
            ("Dal Rice + Veggies", 550)
        ],
        "Non-Veg": [
            ("Egg Omelette + Toast", 350),
            ("Chicken Salad", 450),
            ("Rice + Chicken Curry", 600)
        ]
    }

    selected = meals["Veg"] if food_pref == "Veg" else meals["Non-Veg"]

    plan = []
    total = 0

    for meal, cal in selected:
        if total + cal <= calories:
            plan.append({"meal": meal, "calories": cal})
            total += cal

    return plan
