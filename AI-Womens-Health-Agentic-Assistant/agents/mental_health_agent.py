class MentalHealthAgent:
    def analyze(self, mood):
        if mood in ["stress", "anxiety", "fatigue"]:
            return "Consider relaxation techniques and emotional support."
        return "Mental health status appears stable."
