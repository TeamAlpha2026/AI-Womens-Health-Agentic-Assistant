def calculate_risk(symptoms):
    if "irregular_cycle" in symptoms:
        return "High Risk – Medical consultation advised."
    return "Low to Medium Risk."
