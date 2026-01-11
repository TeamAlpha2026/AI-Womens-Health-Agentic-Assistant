from agents.cycle_tracking_agent import CycleTrackingAgent
from agents.symptom_analysis_agent import SymptomAnalysisAgent
from agents.mental_health_agent import MentalHealthAgent
from agents.safety_ethics_agent import SafetyEthicsAgent


cycle_agent = CycleTrackingAgent()
symptom_agent = SymptomAnalysisAgent()
mental_agent = MentalHealthAgent()
safety_agent = SafetyEthicsAgent()

cycle_result = cycle_agent.analyze(28)
risk_result = symptom_agent.analyze("irregular_cycle")
mental_result = mental_agent.analyze("stress")

final_output = safety_agent.validate(
    f"{cycle_result} | {risk_result} | {mental_result}"
)

print(final_output)
