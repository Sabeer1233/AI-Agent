import openai
from openai import OpenAI
import os
from dotenv import load_dotenv
from typing import Dict

load_dotenv()
if not os.getenv('OPENAI_API_KEY'):
    raise ValueError("OPENAI_API_KEY not set in .env")
client = OpenAI(api_key=os.getenv('OPENAI_API_KEY'))

class AIRecommender:
    def __init__(self):
        pass
    
    def recommend_best_project(self, analysis_report: str, top_projects: str) -> Dict:
        """Use OpenAI to recommend the best project."""
        prompt = f"""
        Based on this Aptos DeFi analysis:
        
        {analysis_report}
        
        Top projects data:
        {top_projects}
        
        Recommend the SINGLE BEST DeFi project to invest/use right now. Consider TVL, growth, risks, category diversity.
        Respond in JSON: {{"recommendation": "project_name", "reason": "detailed reason", "risks": "potential risks"}}
        """
        
        response = client.chat.completions.create(
            model="gpt-4o-mini",
            messages=[{"role": "user", "content": prompt}],
            response_format={"type": "json_object"}
        )
        result = response.choices[0].message.content
        import json
        return json.loads(result)

