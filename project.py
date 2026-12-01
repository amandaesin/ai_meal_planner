import csv

def load_recipes():
    recipes = []

    with open("recipes.csv","r", encoding="utf-8") as file:
        reader = csv.DictReader(file)

        for row in reader:
            row["minutes"] = int(row["minutes"])
            row["n_steps"] = int(row["n_steps"])
            row["n_ingredients"] = int(row["n_ingredients"])
            row["calories"] = float(row["calories"])
            row["protein"] = float(row["protein"])

            recipes.append(row)

    return recipes

def short_time(minutes):
    if minutes <= 20:
        return 1
    elif minutes < 40:
        return (40 - minutes) / (40 -20)
    else:
        return 0

def medium_time(minutes):
    if minutes <= 20 or minutes >= 70:
        return 0
    elif minutes < 35:
        return (minutes - 20) / (35 -20)
    elif minutes <= 50:
        return 1
    else:
        return (70 - minutes) / (70 - 50)

def long_time(minutes):
    if minutes <= 50:
        return 0
    elif minutes < 70:
        return (minutes - 50) / (70 - 50)
    else:
        return 1

