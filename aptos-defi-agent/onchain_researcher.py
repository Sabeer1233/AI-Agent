from aptos_sdk.client import RestClient
import os
from dotenv import load_dotenv
import json

load_dotenv()
APTOS_NODE_URL = os.getenv('APTOS_NODE_URL', 'https://fullnode.mainnet.aptoslabs.com/v1')

client = RestClient(APTOS_NODE_URL)

class AptosOnchainResearcher:
    def __init__(self):
        pass
    
    def get_liquidswap_pool_tvl(self, pool_address: str) -> dict:
        """Example: Query Liquidswap pool reserves (TVL proxy)."""
        # View function payload for get_pool_reserves
        payload = {
            "function": "0x3f433d18fe1ec3873150899d6f20fe9c9eecf37907829891bb32928309991783::coin::balance",
            "type_arguments": ["0x447b3b825a04c357b9dfb1b3212a355a385c5f00d9ed5a37fc305a96a9ed796f::staked_aptos::StakedAptosAPT"],  # Example type
            "arguments": [pool_address]
        }
        try:
            result = client.view(payload)
            return {'pool_tvl': float(result[0]['hex'][:10]) / 1e8 if result else 0}  # Approx APT
        except:
            return {'pool_tvl': 0}
    
    def get_top_protocols_onchain(self) -> dict:
        """Get TVL for key protocols: Liquidswap, Thala, Amnis."""
        protocols = {
            'Liquidswap': '0xf22bede237a07e121b56d91a491eb7bcdfd1f5907926a9e58338f964a01b17fa',
            'Thala': '0xa99d0d5a90b42f58b57e3af65828181d9f1bc539928788a2b9da47681f5fd93e',
        }
        data = {}
        for name, addr in protocols.items():
            data[name] = self.get_liquidswap_pool_tvl(addr)
        return data

