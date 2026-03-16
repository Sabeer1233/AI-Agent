import sys
from dotenv import load_dotenv
load_dotenv()

from defi_researcher import AptosDefiResearcher
from analyzer import DefiAnalyzer
from recommender import AIRecommender

def main():
    if len(sys.argv) > 1 and sys.argv[1] == '--test-fetch':
        researcher = AptosDefiResearcher()
        protocols = researcher.fetch_aptos_protocols()
        print(f"Fetched {len(protocols)} DeFi protocols from DefiLlama")
        print("Sample:", [p['name'] for p in protocols[:3]])
        
        from onchain_researcher import AptosOnchainResearcher
        onchain = AptosOnchainResearcher()
        print("On-chain sample:", onchain.get_top_protocols_onchain())
        return
    
    researcher = AptosDefiResearcher()
    analyzer = DefiAnalyzer(researcher)
    recommender = AIRecommender()
    
    print("Researching Aptos DeFi...")
    top_df = analyzer.analyze_top_projects(5)
    report = analyzer.detailed_report(top_df)
    print(report)
    
    print("\\nGetting AI Recommendation...")
    top_str = top_df.to_string(index=False)
    rec = recommender.recommend_best_project(report, top_str)
    print(f"Recommended: {rec['recommendation']}")
    print(f"Reason: {rec['reason']}")
    print(f"Risks: {rec['risks']}")

if __name__ == "__main__":
    main()

