# fuzzy rules and defuzzification to give each recipe a suitability score

#Fuzzy membership for short cooking time 
def short_time(minutes):
    if minutes <= 20:
        return 1
    elif minutes < 40:
        return (40 - minutes) / (40 -20)
    else:
        return 0

#Fuzzy membership for medium cooking time 
def medium_time(minutes):
    if minutes <= 20 or minutes >= 70:
        return 0
    elif minutes < 35:
        return (minutes - 20) / (35 -20)
    elif minutes <= 50:
        return 1
    else:
        return (70 - minutes) / (70 - 50)

#Fuzzy membership for long cooking time 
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


# fuzzy membership for low healthiness (on scale 1-10)
def low_health(score):
    if score <= 3:
        return 1
    elif score < 5:
        return (5 - score) / (5 - 3)
    else:
        return 0

# fuzzy membership for medium healthiness
def medium_health(score):
    if score <= 3 or score >= 8:
        return 0
    elif score < 5:
        return (score - 3) / (5 - 3)
    elif score <= 6:
        return 1
    else:
        return (8 - score) / (8 - 6)

# fuzzy membership for high healthiness
def high_health(score):
    if score <= 6:
        return 0
    elif score < 8:
        return (score - 6) / (8 - 6)
    else:
        return 1

# test with healthiness score of 4
print(low_health(4), medium_health(4), high_health(4))
