import pandas as pd
from typing import Dict, List

class DefiAnalyzer:
    def __init__(self, researcher):
        self.researcher = researcher
    
    def analyze_top_projects(self, top_n: int = 5) -> pd.DataFrame:
        """Analyze and return top projects."""
        protocols = self.researcher.fetch_aptos_protocols()
        df = self.researcher.get_metrics(protocols)
        top = df.nlargest(top_n, 'score')
        return top
    
    def detailed_report(self, df: pd.DataFrame) -> str:
        """Generate text report."""
        report = 'Top Aptos DeFi Projects:\\n'
        for _, row in df.iterrows():
            report += f"- {row['name']} ({row['category']}): TVL ${row['tvl']:,.0f}, 24h change {row['change_1d']:.1f}%, Score: {row['score']}\\n"
        return report

