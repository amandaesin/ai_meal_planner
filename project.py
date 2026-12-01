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

#Give each recipe a difficulty score
def difficulty_score(recipe):
    return recipe["n_steps"] + recipe["n_ingredients"]

#Fuzzy membership for easy recipes
def easy_difficulty(score):
    if score <= 10:
        return 1

    elif score < 16:
        return (16 - score) / (16 -10)

    else:
        return 0

#Fuzzy membership for medium difficulty recipes
def medium_difficulty(score):
    if score <= 10 or score >= 24:
        return 0

    elif score < 16:
        return (score - 10) / (16 - 10)

    elif score <= 18:
        return 1

    else:
        return (24 - score) / (24 - 18)
    
#Fuzzy membership for hard recipes
def hard_difficulty(score):
    if score <= 18:
        return 0

    elif score < 24:
        return (score - 18) / (24 - 18)

    else:
        return 1
