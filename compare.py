from project import load_recipes, meal_plan_search
from fuzzy_rules import suitability, ingredient_match

# Picks the cheapest recipes only
def cheapest_plan(recipes, user, meals):
    options = [r for r in recipes if r["minutes"] <= user["max_time"]]
    options.sort(key=lambda r: r["cost"])
    return options[:meals]

# Picks fastest recipes only
def fastest_plan(recipes, user, meals):
    options = [r for r in recipes if r["minutes"] <= user["max_time"]]
    options.sort(key=lambda r: r["minutes"])
    return options[:meals]

# Prints cost, time and score of a plan
def show_plan(name, plan, user):
    total_cost = sum(r["cost"] for r in plan)
    total_time = sum(r["minutes"] for r in plan)
    avg_score = sum(suitability(r, user) for r in plan) / len(plan)
    print(name, "- cost:", round(total_cost, 2), "- time:", total_time, "- avg suitability:", round(avg_score, 2), "- match:", match_score(plan, user))

# Checks how many of the user's preferences the plan meets (0 to 1)
def match_score(plan, user):
    met = 0
    # Under budget
    if sum(r["cost"] for r in plan) <= user["budget"]:
        met += 1
    # Every meal under time limit
    if all(r["minutes"] <= user["max_time"] for r in plan):
        met += 1
    # Healthy enough if user wants healthy food
    if user["healthiness"] != "high" or all(r["healthiness"] >= 4 for r in plan):
        met += 1
    # Every meal uses at least one ingredient the user has
    if all(ingredient_match(r, user) > 0 for r in plan):
        met += 1
    return met / 4

# Testing with 5 users
if __name__ == "__main__":
    recipes = load_recipes()

    test_users = [
        {"budget": 20, "max_time": 30, "healthiness": "low", "ingredients": ["pasta", "cheese"], "number_of_meals": 3},
        {"budget": 40, "max_time": 60, "healthiness": "high", "ingredients": ["chicken", "spinach", "rice"], "number_of_meals": 3},
        {"budget": 50, "max_time": 120, "healthiness": "medium", "ingredients": ["beef", "potatoes", "onion"], "number_of_meals": 3},
        {"budget": 30, "max_time": 45, "healthiness": "high", "ingredients": ["eggs", "tomato", "zucchini"], "number_of_meals": 3},
        {"budget": 60, "max_time": 90, "healthiness": "low", "ingredients": ["bacon", "cream", "butter"], "number_of_meals": 3},
    ]

    for i, user in enumerate(test_users):
        print("User", i + 1)
        show_plan("Cheapest", cheapest_plan(recipes, user, 3), user)
        show_plan("Fastest", fastest_plan(recipes, user, 3), user)

        # A* plan using fuzzy suitability scores
        result, search_cost, explored = meal_plan_search(recipes, user)
        if result is None:
            print("A* - no plan found")
        else:
            astar = [r for r in recipes if r["name"] in result[0]]
            show_plan("A*", astar, user)