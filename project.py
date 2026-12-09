import csv
from fuzzy_rules import suitability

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
            row["sugar"] = float(row["sugar"])
            row["sodium"] = float(row["sodium"])
            row["saturated_fat"] = float(row["saturated_fat"])

            row["cost"] = estimate_cost(row)
            row["healthiness"] = health_score(row)


            recipes.append(row)

    return recipes

#Give each recipe a difficulty score
def difficulty_score(recipe):
    return recipe["n_steps"] + recipe["n_ingredients"]

#Give each recipe a healthiness score 
def health_score(recipe):
    score = 0

    if recipe["sugar"] <= 5:
        score += 2
    elif recipe ["sugar"] < 15:
        score += 1

    if recipe["sodium"] <= 5:
            score += 2
    elif recipe ["sodium"] < 15:
            score += 1

    if recipe["saturated_fat"] <= 5:
                score += 2
    elif recipe ["saturated_fat"] < 15:
                score += 1

    return score

INGREDIENT_COSTS = {
    # Meat and seafood
    "chicken": 4.50,
    "ground beef": 5.00,
    "beef": 5.50,
    "steak": 7.00,
    "salmon": 7.00,
    "shrimp": 5.50,
    "pork": 3.50,
    "bacon": 2.25,
    "sausage": 2.75,

    # Dairy
    "cheese": 1.75,
    "mozzarella": 1.75,
    "cheddar": 1.75,
    "parmesan": 1.50,
    "milk": 0.80,
    "cream": 1.25,
    "sour cream": 1.00,
    "butter": 0.80,
    "egg": 0.40,
    "eggs": 0.80,

    # Grains and starches
    "rice": 0.75,
    "pasta": 1.00,
    "bread": 0.75,
    "potato": 1.00,
    "potatoes": 1.50,
    "tortilla": 0.75,
    "noodles": 1.00,

    # Vegetables
    "broccoli": 1.50,
    "tomato": 1.25,
    "tomatoes": 1.75,
    "onion": 0.60,
    "onions": 0.90,
    "carrot": 0.45,
    "carrots": 0.75,
    "zucchini": 1.00,
    "bell pepper": 1.25,
    "mushroom": 1.50,
    "spinach": 1.25,

    # Pantry items
    "garlic": 0.30,
    "salt": 0.05,
    "black pepper": 0.05,
    "sugar": 0.20,
    "flour": 0.35,
    "vegetable oil": 0.35,
    "olive oil": 0.60,
    "soy sauce": 0.35,
    "tomato sauce": 1.00,
    "broth": 0.90,
    "stock": 0.90,
    "water": 0.00
}

# Gives each recipe an estimated cost
def estimate_cost(recipe):
    total_cost = 0

    ingredients = recipe["ingredients"].split(";")

    for ingredient in ingredients:
        ingredient = ingredient.lower().strip()

        found = False

        for item in INGREDIENT_COSTS:
            if item in ingredient:
                total_cost += INGREDIENT_COSTS[item]
                found = True
                break

        if not found:
            total_cost += 1.00

    return round(total_cost, 2)

# Keeps asking until the user types a number
def ask_number(question):
    while True:
        answer = input(question)
        try:
            return float(answer)
        except ValueError:
            print("Please enter a number.")

#Gets the user's preferences
def get_user_preferences():
      budget = ask_number("Enter your budget: ")
      max_time = int(ask_number("Enter your cooking time per meal (minutes): "))
      healthiness = input(
            "Preferred healthiness (low, medium, high): "
      ).lower()

      ingredients = input(
            "Enter ingredients you already have, serparated by commas: "
      )

      ingredients = [
            item.strip().lower()
            for item in ingredients.split(",")
      ]

      number_of_meals = int(ask_number("How many meals would you like in your meal plan? "))
        

      return {
            "budget": budget,
            "max_time": max_time,
            "healthiness": healthiness,
            "ingredients": ingredients,
            "number_of_meals": number_of_meals
      }

#Counts how many recipe ingredients the user already has
def ingredient_reuse(recipe, user_ingredients):
      recipe_ingredients = recipe["ingredients"].split(";")

      matches = 0

      for ingredient in recipe_ingredients:
            ingredient =ingredient.strip().lower()

            for user_ingredient in user_ingredients:
                  if user_ingredient in ingredient:
                        matches += 1
                        break

      return matches      

#Finds recipe that fit the user's nudget and cooking time 
def valid_recipes(recipes, user):
      valid =[]

      for recipe in recipes:
            cost = estimate_cost(recipe)

            if (recipe["minutes"] <= user["max_time"] and cost <= user["budget"]):
                  valid.append(recipe)

      return valid          

#A* search for a meal plan
def meal_plan_search(recipes, user):
      recipes = valid_recipes(recipes, user)
      startState = (tuple(), 0, 0)
      def isGoal(state):
            chosen_recipes, total_cost, total_time = state

            return len(chosen_recipes) == user["number_of_meals"]

      def expFun(state):
            chosen_recipes, total_cost, total_time = state
            nextStates = []

            for recipe in recipes:

                  if chosen_recipes and recipe["name"] <= chosen_recipes[-1]:
                        continue

                  new_cost = total_cost + estimate_cost(recipe)
                  new_time = total_time + recipe["minutes"]

                  if new_cost <= user["budget"]:

                        new_recipes = chosen_recipes + (recipe["name"],)

                        nextState = (
                              new_recipes,
                              new_cost,
                              new_time
                        )
                        nextStates.append((nextState, recipe))
            return nextStates

      # Score each recipe once so we don't redo it every time
      scores = {}
      for recipe in recipes:
            scores[recipe["name"]] = suitability(recipe, user)
      best_step = 1 - max(scores.values()) if scores else 0

      # Each meal left costs at least the best possible step cost
      def hValue(state):
            meals_left = user["number_of_meals"] - len(state[0])
            return meals_left * best_step

       ## Start with the empty meal plan
      frontier = {
        startState: {
            "val": 0,
            "hval": hValue(startState)
        }
    }

    # Keep track of states that have already been explored
      explored = {}

      while len(frontier) > 0:

        # Choose the state with the lowest
        # f(n) = g(n) + h(n)
        current = min(
            frontier.keys(),
            key=lambda state:
                frontier[state]["val"] + frontier[state]["hval"]
        )

        # Remove the chosen state from the frontier
        currentData = frontier.pop(current)

        # g(n) = fuzzy search cost so far
        currentCost = currentData["val"]

        explored[current] = currentCost

        if isGoal(current):
            return current, currentCost, len(explored)

        # Generate possible recipes to add next
        for nextState, recipe in expFun(current):

            # Get fuzzy suitability score from 0 to 1
            score = scores[recipe["name"]]

            stepCost = 1 - score

            # Add this recipe's search cost
            newVal = currentCost + stepCost

            if nextState in explored:
                continue

            if (
                nextState not in frontier
                or newVal < frontier[nextState]["val"]
            ):

                frontier[nextState] = {
                    "val": newVal,
                    "hval": hValue(nextState)
                }
      return None, None, len(explored)

#TESTING
if __name__ == "__main__":
    recipes = load_recipes()
    user = get_user_preferences()

    meal_plan, search_cost, states_explored = meal_plan_search(recipes, user)

    if meal_plan is None:
        print("No valid meal plan found.")
    else:
        chosen_recipes, total_cost, total_time = meal_plan

        print("\nMeal Plan:")
        for name in chosen_recipes:
            recipe = [r for r in recipes if r["name"] == name][0]
            print("-", name, "|", recipe["minutes"], "min | $", recipe["cost"],
                  "| score:", round(suitability(recipe, user), 2))

        print("\nTotal Cost: $", round(total_cost, 2))
        print("Total Time (all meals):", total_time, "minutes")
        print("A* Search Cost:", round(search_cost, 2))
        print("States Explored:", states_explored)