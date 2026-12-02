# fuzzy rules and defuzzification to give each recipe a suitability score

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
