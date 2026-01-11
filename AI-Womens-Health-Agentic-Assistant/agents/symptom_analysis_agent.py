from models.risk_scoring import calculate_risk

class SymptomAnalysisAgent:
    def analyze(self, symptoms):
        return calculate_risk(symptoms)
