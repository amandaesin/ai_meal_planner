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

recipes = load_recipes()
print(recipes[0]["name"])
print(recipes[0]["minutes"])
print(recipes[0]["n_steps"])
