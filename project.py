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

#Give each recipe a difficulty score
def difficulty_score(recipe):
    return recipe["n_steps"] + recipe["n_ingredients"]
