from models.cycle_prediction import predict_next_cycle

class CycleTrackingAgent:
    def analyze(self, cycle_length):
        return predict_next_cycle(cycle_length)
