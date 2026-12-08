# fuzzy rules and defuzzification to give each recipe a suitability score

# Fuzzy membership for short cooking time 
def short_time(minutes):
    if minutes <= 20:
        return 1
    elif minutes < 40:
        return (40 - minutes) / (40 -20)
    else:
        return 0

# Fuzzy membership for medium cooking time 
def medium_time(minutes):
    if minutes <= 20 or minutes >= 70:
        return 0
    elif minutes < 35:
        return (minutes - 20) / (35 -20)
    elif minutes <= 50:
        return 1
    else:
        return (70 - minutes) / (70 - 50)

# Fuzzy membership for long cooking time
def long_time(minutes):
    if minutes <= 50:
        return 0
    elif minutes < 70:
        return (minutes - 50) / (70 - 50)
    else:
        return 1

# Fuzzy membership for easy recipes
def easy_difficulty(score):
    if score <= 10:
        return 1

    elif score < 16:
        return (16 - score) / (16 -10)

    else:
        return 0

# Fuzzy membership for medium difficulty recipes
def medium_difficulty(score):
    if score <= 10 or score >= 24:
        return 0

    elif score < 16:
        return (score - 10) / (16 - 10)

    elif score <= 18:
        return 1

    else:
        return (24 - score) / (24 - 18)
    
# Fuzzy membership for hard recipes
def hard_difficulty(score):
    if score <= 18:
        return 0

    elif score < 24:
        return (score - 18) / (24 - 18)

    else:
        return 1


# Fuzzy membership for low healthiness (on scale 0-6)
def low_health(score):
    if score <= 1:
        return 1
    elif score < 2:
        return (2 - score) / (2 - 1)
    else:
        return 0

# Fuzzy membership for medium healthiness
def medium_health(score):
    if score <= 1 or score >= 4:
        return 0
    elif score < 2:
        return (score - 1) / (2 - 1)
    elif score <= 3:
        return 1
    else:
        return (4 - score) / (4 - 3)

# Fuzzy membership for high healthiness
def high_health(score):
    if score <= 3:
        return 0
    elif score < 4:
        return (score - 3) / (4 - 3)
    else:
        return 1

# Fuzzy membership for cheap recipes
def cheap_cost(cost):
    if cost <= 8:
        return 1
    elif cost < 12:
        return (12 - cost) / (12 - 8)
    else:
        return 0

# Fuzzy membership for medium cost
def medium_cost(cost):
    if cost <= 8 or cost >= 20:
        return 0
    elif cost < 12:
        return (cost - 8) / (12 - 8)
    elif cost <= 16:
        return 1
    else:
        return (20 - cost) / (20 - 16)

# Fuzzy membership for expensive recipes
def expensive_cost(cost):
    if cost <= 16:
        return 0
    elif cost < 20:
        return (cost - 16) / (20 - 16)
    else:
        return 1

# How much of the recipe the user already has
def ingredient_match(recipe, user):
    recipe_ingredients = recipe["ingredients"].split(";")
    have = 0
    for ingredient in recipe_ingredients:
        for item in user["ingredients"]:
            if item in ingredient.lower():
                have += 1
                break
    return have / len(recipe_ingredients)

# Fuzzy membership for having a lot of the ingredients
def many_ingredients(match):
    if match <= 0.1:
        return 0
    elif match < 0.4:
        return (match - 0.1) / (0.4 - 0.1)
    else:
        return 1

# Fuzzy membership for having none of the ingredients
def no_ingredients(match):
    if match == 0:
        return 1
    elif match < 0.2:
        return (0.2 - match) / 0.2
    else:
        return 0

# Gives each recipe a suitability score from 0-1
def suitability(recipe, user):
    minutes = int(recipe["minutes"])
    difficulty = int(recipe["n_steps"]) + int(recipe["n_ingredients"])
    cost = float(recipe["cost"])
    health = float(recipe["healthiness"])

    # Too long for the user
    if minutes > user["max_time"]:
        return 0

    if user["healthiness"] == "high":
        wants_healthy = 1
    else:
        wants_healthy = 0
    match = ingredient_match(recipe, user)

    # High suitability rules
    rule1 = min(short_time(minutes), easy_difficulty(difficulty))
    rule2 = min(wants_healthy, high_health(health))
    rule3 = cheap_cost(cost)
    rule4 = many_ingredients(match)
    high = max (rule1, rule2, rule3, rule4)

    medium = max(medium_time(minutes), medium_difficulty(difficulty), medium_cost(cost))

    # Rules for low suitability
    rule5 = min(wants_healthy, low_health(health))
    low = max(long_time(minutes), hard_difficulty(difficulty), expensive_cost(cost), rule5, no_ingredients(match))
    # Defuzzification using weighted average
    total = high + medium + low
    if total == 0:
        return 0.5
    return (high * 0.9 + medium * 0.5 + low * 0.1) / total

#Testing with good and bad recipe
if __name__ == "__main__":
    user = {"budget": 50, "max_time": 45, "healthiness": "high", "ingredients": ["eggs", "spinach", "cheese"]}
    quick = {"minutes": "15", "n_steps": "5", "n_ingredients": "4", "cost": "6",
             "healthiness": "5", "ingredients": "eggs;spinach;cheese;salt"}
    slow = {"minutes": "40", "n_steps": "15", "n_ingredients": "10", "cost": "18",
            "healthiness": "0", "ingredients": "beef;pasta;cream"}
    print(round(suitability(quick, user), 2), round(suitability(slow, user), 2))