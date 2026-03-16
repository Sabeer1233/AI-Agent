
import requests
import os
from dotenv import load_dotenv
import pandas as pd
from typing import List, Dict

load_dotenv()

class AptosDefiResearcher:
    def __init__(self):
        self.defillama_api = 'https://api.llama.fi/protocols'
    
    def fetch_aptos_protocols(self) -> List[Dict]:
        """Fetch Aptos DeFi protocols from DefiLlama."""
        params = {'chain': 'aptos'}
        response = requests.get(self.defillama_api, params=params)
        response.raise_for_status()
        protocols = response.json()
        # Filter DeFi relevant (fixed categories)
        defi_protocols = [p for p in protocols if p.get('category') and p.get('category') in ['DEXs', 'Lending', 'Liquid Staking', 'Yield Aggregator', 'RWA', 'CDP', 'Bridge', 'Yield']]
        print(f"Raw protocols: {len(protocols)}, DeFi filtered: {len(defi_protocols)}")  # Debug
        return defi_protocols
    
    def get_metrics(self, protocols: List[Dict]) -> pd.DataFrame:
        """Extract key metrics: TVL, 24h change, volume."""
        data = []
        for p in protocols:
            row = {
                'name': p.get('name', ''),
                'slug': p.get('slug', ''),
                'tvl': p.get('tvl', 0),
                'change_1d': p.get('change_1d', 0),
                'tvl24h_change': p.get('change_1d', 0),  # Approx
                'category': p.get('category', ''),
                'description': p.get('description', ''),
                'url': p.get('url', ''),
            }
            data.append(row)
        df = pd.DataFrame(data)
        df['score'] = self._calculate_base_score(df)
        return df
    
    def _calculate_base_score(self, df: pd.DataFrame) -> pd.Series:
        """Simple score based on TVL normalized + change."""
        tvl_norm = (df['tvl'] / df['tvl'].max()).fillna(0)
        change_norm = (df['change_1d'] + 100) / 100  # Normalize change
        return (tvl_norm * 0.7 + change_norm * 0.3).round(2)

