# TODO for Aptos DeFi AI Agent

## Plan Overview
**Information Gathered:** New project. Aptos DeFi ecosystem data from sources like DefiLlama API, Aptos Explorer, or indexers like Aptos Labs GraphQL. Metrics: TVL, 24h volume, APY, liquidity, age. AI for natural language recommendation.

**Detailed Plan:**
1. Setup project structure and deps (done partially).
2. Create data fetcher: Query DefiLlama for Aptos protocols or use Aptos SDK for on-chain data.
3. Create analyzer: Score protocols based on metrics.
4. Integrate AI: Use OpenAI to analyze data and recommend.
5. Create CLI/GUI interface.
6. Test and deploy script.

**Dependent Files:** None yet.

**Followup steps:** Create venv, install deps, run tests, add data sources.

## Completed Steps
- [x] Project init (README, reqs, .env)
- [x] Create defi_researcher.py
- [x] Create analyzer.py
- [x] Create recommender.py with AI
- [x] Create main.py to run agent
- [x] Setup venv & install deps
- [x] Add basic on-chain researcher (Aptos SDK)

## Run Instructions (Final):
1. cd aptos-defi-agent
2. venv\\Scripts\\activate
3. copy .env.example .env
4. Edit .env: add your OPENAI_API_KEY
5. python main.py --test-fetch  (test data)
6. python main.py  (full AI rec)

## Completed
- [x] Backend CLI
- [x] Frontend Dashboard (Streamlit + Plotly)
- [x] Live charts/recs

## Run Frontend
streamlit run app.py  # Opens http://localhost:8501

## Future
- [ ] Fix/integrate on-chain
- [ ] Pytest
- [ ] Deploy (Streamlit Cloud)


