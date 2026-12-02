# COMP3106 - Project
# Names: Amanda Esin, Karunya Iyampillai
# Picks recipes from the Food.com dataset and saves them to recipes.csv

import ast
import csv
import random

INPUT_FILE = "RAW_recipes.csv"
OUTPUT_FILE = "recipes.csv"
RECIPES_PER_GROUP = 14

# Some descriptions are long so increases field size limit
csv.field_size_limit(10**8)


def time_group(minutes):
    # Sort recipe into short medium or long cooking time
    if minutes <= 30:
        return "short"
    elif minutes <= 60:
        return "medium"
    else:
        return "long"


groups = {"short": [], "medium": [], "long": []}

with open(INPUT_FILE, "r", encoding="utf-8") as file:
    reader = csv.DictReader(file)

    for row in reader:
        minutes = int(row["minutes"])
        n_ingredients = int(row["n_ingredients"])
        calories = ast.literal_eval(row["nutrition"])[0]

        # Only keep main dishes for meal plan
        if "main-dish" not in row["tags"]:
            continue

        # Skip recipes with unrealistic times calories or too many ingredients
        if minutes < 5 or minutes > 120 or n_ingredients > 12:
            continue
        if calories < 150 or calories > 1200:
            continue

        groups[time_group(minutes)].append(row)

# Pick the same number from each group so there is a mix of cooking times
# Fixed seed so we get the same recipes every time
random.seed(3106)
chosen = []
for group in groups.values():
    chosen += random.sample(group, RECIPES_PER_GROUP)

# Save chosen recipes to recipes.csv
with open(OUTPUT_FILE, "w", newline="", encoding="utf-8") as file:
    writer = csv.writer(file)
    writer.writerow(["name", "ingredients", "minutes", "n_steps", "n_ingredients",
                     "calories", "fat", "sugar", "sodium", "protein", "saturated_fat", "carbs"])

    for row in chosen:
        ingredients = ast.literal_eval(row["ingredients"])
        nutrition = ast.literal_eval(row["nutrition"])

        # Ingredients are separated by ; in output file
        writer.writerow([row["name"].strip(), ";".join(ingredients), row["minutes"],
                         row["n_steps"], row["n_ingredients"]] + nutrition)

print("Saved", len(chosen), "recipes to", OUTPUT_FILE)