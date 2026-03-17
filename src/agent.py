import os 
from groq import Groq
from dotenv import load_dotenv

load_dotenv()

client=Groq(api_key=os.getenv("GROQ_API_KEY"))

class WaterIntakeAgent:
    def __init__(self):
        self.history=[]

    def analyze_intake(self,intake_ml):
        prompt=f"""
        you are hydration assistant. The user has consumed {intake_ml} ml of water today. provide a hydration status and suggest if they need to drink more water. 
        """
        response=client.chat.completions.create(
            model="openai/gpt-oss-20b",
            messages=[{"role":"user","content":prompt}]
        )
        return response.choices[0].message.content

if __name__=="__main__":
    agent=WaterIntakeAgent()
    intake=1500
    feedback=agent.analyze_intake(intake)
    print(f"Hydration Analysis: {feedback}")
